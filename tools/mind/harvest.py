#!/usr/bin/env python3
"""每天去这台 Mac 的会话记录里，把 Luke 的真实行为取回来（Luke 2026-12-22 选了进化方案 A）。

别的 agent 问过 lukeeMind 的题，靠它们自己记回 Luke 的答案，两个月只记回一成多。Luke 的答案其实就在会话记录里：
- asks：找到每道没回填的题在哪个会话里问的，读后面几轮对话，让本地模型判 Luke 选了哪个、补了什么话，自动记回；
        提问方没拿去问 Luke、自己照做了的，记成"没问他"，不当作他的答案
- links：他贴给各个 agent 的链接（工作系统、代码仓库、本机地址除外），记成"他在意这个"
- daily：以上两样，加上抽选择题（l3_extract）和抽纠正（l3_corrections，改写要用 Opus）

只读会话，不改会话。结果只放 private/（会话里有客户和工作内容）；判断只用本地模型，数据不出这台机器。
本地模型不能用时这一轮不判，留到下一轮。方案见 docs/2026-12-21-evolution-next-plan.md。

用法：
  harvest.py asks [--limit N]     自动回填
  harvest.py check [--n 40]       拿各会话自己记回过的题验一遍：自动判的和记回的对不对得上
  harvest.py links                收他贴的链接
  harvest.py daily [--no-opus]    每天跑一次的全套
  harvest.py status               报数
"""
import argparse, collections, datetime as dt, json, random, re, subprocess, sys
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ask as A  # noqa: E402
import scrub as S  # noqa: E402

E, OJ = A.E, A.OJ
HOME = Path.home()
LOG = A.DIR / "harvest.jsonl"            # 每道题判过一次的结果（含"没问他""还没等到回答"）
PASTES = E.PRIVATE / "explore" / "pastes.jsonl"
WAIT_DAYS = 3        # 提问后 3 天还没等到 Luke 说话的，不再等
SKIP_USER = ("<", "[SYSTEM", "Another Claude session", "# AGENTS.md", "Base directory for this skill", "Caveat:",
             "[Request interrupted", "This session is being continued")


def now():
    return dt.datetime.now()


def session_files():
    fs = list((HOME / ".claude" / "projects").glob("*/*.jsonl"))
    for d in ("sessions", "archived_sessions"):
        fs += list((HOME / ".codex" / d).rglob("*.jsonl"))
    return fs


def user_text(t):
    t = (t or "").strip()
    if not t or t.startswith(SKIP_USER) or "<environment_context>" in t or "<task-notification>" in t \
            or "<cross-session-message" in t or "<system-reminder>" in t[:200]:
        return ""
    return t


def flat(c):
    if isinstance(c, list):
        return " ".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in c)
    return str(c or "")


def events(f):
    """把一个会话读成 (角色, 文字) 的列表。角色：user（Luke 亲手打的）、assistant、call（agent 跑的命令）、result（命令的输出）、
    ask_tool（弹给 Luke 的选择框）、ask_answer（他在选择框里点的）。Claude Code 和 Codex 两种格式都认。"""
    out = []
    with open(f, errors="ignore") as fh:
        for line in fh:
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("isSidechain") or d.get("isMeta"):
                continue
            ts = d.get("timestamp", "")
            p = d.get("payload")
            if isinstance(p, dict) and d.get("type") == "response_item":          # Codex
                if p.get("type") == "message":
                    txt = "\n".join(c.get("text", "") for c in p.get("content", []) if isinstance(c, dict))
                    if p.get("role") == "user":
                        if user_text(txt):
                            out.append(("user", user_text(txt), ts))
                    elif txt.strip():
                        out.append(("assistant", txt, ts))
                elif p.get("type") in ("function_call", "local_shell_call", "custom_tool_call"):
                    out.append(("call", str(p.get("arguments") or p.get("action") or p.get("input") or ""), ts))
                elif p.get("type") in ("function_call_output", "custom_tool_call_output"):
                    out.append(("result", flat(p.get("output")), ts))
                continue
            m = d.get("message") if isinstance(d.get("message"), dict) else {}
            c = m.get("content")
            if d.get("type") == "user":
                if isinstance(c, str):
                    if user_text(c):
                        out.append(("user", user_text(c), ts))
                elif isinstance(c, list):
                    for b in c:
                        if not isinstance(b, dict):
                            continue
                        if b.get("type") == "text" and user_text(b.get("text")):
                            out.append(("user", user_text(b["text"]), ts))
                        elif b.get("type") == "tool_result":
                            r = flat(b.get("content"))
                            out.append(("ask_answer" if ("have been answered" in r or "User has answered" in r) else "result", r, ts))
            elif d.get("type") == "assistant" and isinstance(c, list):
                for b in c:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "text" and b.get("text", "").strip():
                        out.append(("assistant", b["text"], ts))
                    elif b.get("type") == "tool_use":
                        inp = b.get("input") or {}
                        if b.get("name") == "AskUserQuestion":
                            out.append(("ask_tool", json.dumps(inp, ensure_ascii=False), ts))
                        else:
                            out.append(("call", str(inp.get("command") or inp.get("prompt") or ""), ts))
    return out


ASK_ID = re.compile(r"20\d{6}-\d{6}-[0-9a-f]{6}")
ASK_ID_B = re.compile(rb"20\d{6}-\d{6}-[0-9a-f]{6}")
ASK_CALL = re.compile(r"ask\.py[\"']?\s+ask\b")
INDEX = A.DIR / "harvest-index.json"     # 哪些会话文件里出现过提问编号（按文件大小和改动时间记，没变的下次不重读；会话有 20 多 G）


def files_with_asks():
    idx = json.loads(INDEX.read_text()) if INDEX.exists() else {}
    out, fresh = [], {}
    for f in session_files():
        try:
            st = f.stat()
        except Exception:
            continue
        key, sig = str(f), [st.st_size, int(st.st_mtime)]
        old = idx.get(key)
        if old and old[:2] == sig:
            has = old[2]
        else:
            try:
                data = f.read_bytes()
            except Exception:
                continue
            has = b"ask.py" in data and b"--question" in data
        fresh[key] = sig + [has]
        if has:
            out.append(f)
    INDEX.write_text(json.dumps(fresh))
    return out


def norm(t):
    return re.sub(r"\s+", "", t or "")


def gap_seconds(at, ts):
    """题的记录时间（本机时间）和会话里那一步的时间（世界时）差多少秒。"""
    try:
        t = dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().replace(tzinfo=None)
        return abs((t - dt.datetime.fromisoformat(at)).total_seconds())
    except Exception:
        return 10 ** 9


def find_origins(rows):
    """每道题是在哪个会话、第几步问的：agent 跑了 ask.py ask，命令里带着这道题的问法，时间也对得上（10 分钟内）。
    别处把很多题一起打印出来的（报数、补记、读文件）不算。"""
    rows = list(rows)
    keys = {r["id"]: norm(r["question"])[:24] for r in rows}
    at = {r["id"]: r["at"] for r in rows}
    best, cache = {}, {}
    if not rows:
        return {}, cache
    for f in files_with_asks():
        ev = events(f)
        for k, (role, text, ts) in enumerate(ev):
            if role != "call" or not ASK_CALL.search(text):
                continue
            try:
                flat_text = norm(text.encode().decode("unicode_escape").encode("latin1").decode("utf-8")) if "\\u" in text else norm(text)
            except Exception:
                flat_text = norm(text)
            for i, key in keys.items():
                if len(key) < 6 or key not in flat_text:
                    continue
                gap = gap_seconds(at[i], ts)
                if gap > 600 or (i in best and best[i][2] <= gap):
                    continue
                end = next((j for j in range(k + 1, min(k + 12, len(ev))) if ev[j][0] == "result"), k)
                best[i] = (f, end, gap)
                cache[f] = ev
    return {i: (f, k) for i, (f, k, _) in best.items()}, cache


def window(ev, k, max_users=3, max_chars=7000):
    """提问之后的几轮对话：到 Luke 说了 3 次话、或下一道题问出来为止。"""
    lines, users, size = [], 0, 0
    for role, text, ts in ev[k + 1:k + 400]:
        if role == "result":
            continue
        if role == "call":
            if ASK_CALL.search(text) and users:      # 下一道题问出来了，而且 Luke 已经说过话
                break
            continue
        tag = {"user": "【Luke】", "assistant": "【agent】", "ask_tool": "【agent 弹出选择框】", "ask_answer": "【Luke 在选择框里选的】"}[role]
        t = text.strip()
        t = t if len(t) <= 1600 else t[:900] + "\n……（中间略）……\n" + t[-600:]
        lines.append(f"{tag}{t}")
        size += len(t)
        users += role in ("user", "ask_answer")
        if users >= max_users or size > max_chars:
            break
    return "\n\n".join(lines), users


PROMPT = """一个 agent 干活时碰到要替 Luke 拿主意的事，先问了参谋（lukeeMind）。下面是这道题、参谋的建议，和之后的对话记录。
请判断：Luke 本人有没有对这道题表态，他选了哪个。

【题】{q}
【选项】
{opts}
【参谋的建议】{choice}

【之后的对话】
{log}

判断规则：
- status 填 answered：Luke 本人（标着【Luke】或【Luke 在选择框里选的】的话）明确对这道题表了态。agent 给他看的选项字母可能和上面不一样，按意思对回上面的字母
- status 填 not_asked：agent 没拿这道题去问 Luke，自己按参谋的建议（或自己的想法）做了；Luke 后面的话说的是别的事
- status 填 unclear：看不出来，或者 Luke 的话对不上任何一个选项
- luke：answered 时填上面选项里的一个字母；他要的做法不在选项里就填"其他"
- words：Luke 针对这道题说的原话，照抄，不改字（200 字内）；not_asked 和 unclear 填空字符串
- corrected：Luke 有没有否掉 agent 已经做了的事（比如"不对""谁让你这么做的""应该先问我"），true 或 false
只有【Luke】的话才算他的表态，agent 说"Luke 同意了"不算。

只输出 JSON：{{"status": "", "luke": "", "words": "", "corrected": false, "reason": "一句话"}}"""


def judge(r, log):
    opts = r["options"] if isinstance(r["options"], dict) else {}
    out = S.local_json(PROMPT.format(q=r["question"], opts="\n".join(f"{k}. {v}" for k, v in opts.items()) or "（没给选项，开放题）",
                                     choice=f"{r.get('choice', '')}（{r.get('note', '')[:200]}）", log=log), max_tokens=600)
    st = out.get("status")
    luke = str(out.get("luke") or "").strip().upper()[:1] if st == "answered" else ""
    if st == "answered" and luke not in opts:
        luke = "其他" if "其他" in str(out.get("luke")) else ""
    if st == "answered" and not luke:
        st = "unclear"
    return dict(status=st if st in ("answered", "not_asked", "unclear") else "unclear", luke=luke,
                words=str(out.get("words") or "")[:400], corrected=bool(out.get("corrected")), reason=str(out.get("reason") or "")[:200])


def said_by_luke(words, log):
    """模型给的原话要真在 Luke 的话里出现过，免得把 agent 的话当成他的。"""
    w = re.sub(r"\s+", "", words)[:12]
    mine = re.sub(r"\s+", "", "".join(re.findall(r"【Luke[^】]*】(.*?)(?=\n\n【|\Z)", log, re.S)))
    return bool(w) and w in mine


def run_judge(rows, where, cache, allow_wait=True):
    done = []
    for r in rows:
        if r["id"] not in where:
            continue
        f, k = where[r["id"]]
        log, users = window(cache[f], k)
        age = (now() - dt.datetime.fromisoformat(r["at"])).days
        if not users:
            if allow_wait and age < WAIT_DAYS:
                continue   # 还没等到 Luke 说话，下次再看
            done.append(dict(id=r["id"], status="not_asked", luke="", words="", corrected=False, reason="问完之后 Luke 没再说话", file=str(f)))
            continue
        try:
            j = judge(r, log)
        except Exception:
            try:      # 多半是原话里带引号把 JSON 弄坏了，不要原话再判一次
                j = judge(r, log + "\n\n（这一次 words 和 reason 都填空字符串）")
            except Exception as e:
                print(f"  {r['id']} 判不了：{e}", file=sys.stderr)
                continue
        if j["status"] == "answered" and j["words"] and not said_by_luke(j["words"], log):
            j.update(status="unclear", luke="", reason="给的原话不在 Luke 的话里")
        done.append(dict(id=r["id"], **j, file=str(f)))
    return done


def cmd_asks(a):
    E.load_env()
    if not OJ.local_ok():
        print(json.dumps({"skipped": "本地模型不能用，这一轮不判，留到下一轮"}, ensure_ascii=False))
        return
    seen = {x["id"] for x in A.read_jsonl(LOG)}
    todo = [r for r in A.read_jsonl(A.ASKS) if not r.get("luke") and r.get("from") != "smoke-test" and r["id"] not in seen]
    if a.limit:
        todo = todo[-a.limit:]
    where, cache = find_origins(todo)
    done = run_judge(todo, where, cache)
    by = {d["id"]: d for d in done}
    stamp = now().isoformat(timespec="seconds")
    with A.asks_lock():
        rows = A.read_jsonl(A.ASKS)
        for r in rows:
            d = by.get(r["id"])
            if not d or r.get("luke"):      # 这期间别的会话记回了，以它为准
                continue
            if d["status"] == "answered":
                r.update(luke=d["luke"], luke_note=d["words"], recorded=stamp, agree=d["luke"] == r["choice"], recorded_by="harvest")
                if not r.get("must_ask_luke") and d["corrected"]:
                    r.update(should_ask=True, miss=True)     # 判成不用问，结果他否了：漏报
            elif d["status"] == "not_asked":
                r["not_asked"] = True
                if d["corrected"]:
                    r["corrected_after"] = True
        A.write_jsonl(A.ASKS, rows)
    with open(LOG, "a") as fh:
        for d in done:
            fh.write(json.dumps({**d, "at": stamp, "by": OJ.local_name()}, ensure_ascii=False) + "\n")
    c = collections.Counter(d["status"] for d in done)
    print(json.dumps({"todo": len(todo), "found_in_sessions": len(where), "judged": len(done), **c,
                      "not_found": len(todo) - len(where)}, ensure_ascii=False))


def cmd_check(a):
    """验收：各会话自己记回过的题，让自动判再判一遍，看对不对得上。"""
    E.load_env()
    rows = [r for r in A.read_jsonl(A.ASKS) if r.get("luke") and r.get("recorded_by") != "harvest" and r.get("from") != "smoke-test"]
    random.Random(7).shuffle(rows)
    where, cache = find_origins(rows)
    rows = [r for r in rows if r["id"] in where][:a.n]
    done = run_judge(rows, where, cache, allow_wait=False)
    truth = {r["id"]: r["luke"] for r in rows}
    ans = [d for d in done if d["status"] == "answered"]
    ok = sum(d["luke"] == truth[d["id"]] for d in ans)
    c = collections.Counter(d["status"] for d in done)
    for d in done:
        if d["status"] != "answered" or d["luke"] != truth[d["id"]]:
            print(f"  {d['id']} 记回的是 {truth[d['id']]}，自动判 {d['status']} {d['luke']}：{d['reason']}")
    print(json.dumps({"checked": len(done), **c, "answered_match": f"{ok}/{len(ans)}"}, ensure_ascii=False))


URL = re.compile(r"https?://[^\s<>\"'）)\]】，。、]+")
WORK_FILE = A.DIR / "work-domains.txt"    # 工作系统的域名，一行一个，只放 private/（公开仓库里不写公司的域名）
WORK_BASE = ["larksuite.com", "feishu.cn", "zoho.jp", "vercel.app", "vercel.com", "claude.ai", "claude.com", "anthropic.com",
             "google.com", "example.com", "localhost"]


def work_re():
    extra = [x for x in (WORK_FILE.read_text().split() if WORK_FILE.exists() else []) if "." in x]
    return re.compile(r"(^|\.)(" + "|".join(re.escape(d) for d in WORK_BASE + extra) + r")$")


def keep_link(u):
    h = urlparse(u).netloc.lower().split("@")[-1]
    host = h.split(":")[0]
    if not host or re.match(r"^[\d.]+$", host) or work_re().search(host) or host.startswith("api.") or "api" in host.split(".")[0]:
        return False
    path = urlparse(u).path.lower()
    if host.endswith(".local") or host in ("docs.github.com", "raw.githubusercontent.com", "pbs.twimg.com", "mmbiz.qpic.cn") \
            or re.search(r"/v\d+(/|$)|/api/|\.(jpg|jpeg|png|gif|webp|mp4)$", path):
        return False
    if host in ("x.com", "twitter.com") and "/status/" not in path and "/article/" not in path:
        return False      # 账号主页不算内容
    if host in ("github.com", "raw.githubusercontent.com"):
        owner = urlparse(u).path.strip("/").split("/")[0].lower()
        mine = {x.lower() for x in (WORK_FILE.read_text().split() if WORK_FILE.exists() else []) if "." not in x}   # 没有点的行是自己的 GitHub 账号或组织
        return bool(owner) and owner not in mine
    return True


def cmd_links(_=None):
    have = {r["url"] for r in A.read_jsonl(PASTES)}
    new = []
    for f in session_files():
        try:
            ev = events(f)
        except Exception:
            continue
        for role, t, ts in ev:
            if role != "user" or len(t) > 4000 or t.startswith("The following is the Codex agent history"):
                continue
            for u in URL.findall(t):
                u = u.rstrip(".,;:")
                if u in have or not keep_link(u):
                    continue
                have.add(u)
                new.append(dict(url=u, ts=ts, said=URL.sub("", t).strip()[:300], project=f.parent.name[-40:], label=1, source="paste"))
    new.sort(key=lambda r: r["ts"])
    PASTES.parent.mkdir(parents=True, exist_ok=True)
    with open(PASTES, "a") as fh:
        for r in new:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps({"new_links": len(new), "links": len(have)}, ensure_ascii=False))


def cmd_status(_=None):
    rows = [r for r in A.read_jsonl(A.ASKS) if r.get("from") != "smoke-test"]
    ans = [r for r in rows if r.get("luke")]
    auto = [r for r in ans if r.get("recorded_by") == "harvest"]
    na = [r for r in rows if r.get("not_asked") and not r.get("luke")]
    own = [r for r in ans if not r.get("agree", True)]
    l3 = E.PRIVATE / "l3"
    dec = A.read_jsonl(l3 / "decisions.jsonl")
    cor = [r for r in A.read_jsonl(l3 / "corrections.jsonl") if not r.get("skip")]
    against = [r for r in dec if r.get("recommended") and not r.get("follows_rec")]
    print(json.dumps({
        "提问": len(rows), "有他真实答案的": len(ans), "比例": f"{len(ans) / max(1, len(rows)):.0%}", "其中自动取回的": len(auto),
        "提问方没问他就做了的": len(na), "其中本该问他的": sum(bool(r.get("must_ask_luke")) for r in na),
        "他自己拿主意的题": {"没按推荐选": len(against), "纠正 agent": len(cor), "没按 lukeeMind 的建议": len(own),
                      "合计": len(against) + len(cor) + len(own)},
        "他贴的链接": len(A.read_jsonl(PASTES))}, ensure_ascii=False, indent=1))


def cmd_daily(a):
    ev = HERE.parent / "evolve"
    subprocess.run([sys.executable, str(ev / "l3_extract.py")])
    if not a.no_opus:
        subprocess.run([sys.executable, str(ev / "l3_corrections.py")])
    cmd_asks(argparse.Namespace(limit=0))
    cmd_links()
    cmd_status()


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("asks"); p.add_argument("--limit", type=int, default=0)
    p = sub.add_parser("check"); p.add_argument("--n", type=int, default=40)
    sub.add_parser("links")
    sub.add_parser("status")
    p = sub.add_parser("daily"); p.add_argument("--no-opus", action="store_true")
    a = ap.parse_args()
    {"asks": cmd_asks, "check": cmd_check, "links": cmd_links, "status": cmd_status, "daily": cmd_daily}[a.cmd](a)


if __name__ == "__main__":
    main()
