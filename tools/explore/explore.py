#!/usr/bin/env python3
"""探索循环：选方向、收候选、打分、出日报、记回答。方案见 docs/2026-10-19-explore-loop-spec.md。

确定的事在这里用代码做；去网上找内容交给侦察兵 subagent（tools/explore/SCOUT.md），判断新方向交给主会话。
数据都在 private/explore/：兴趣地图和打分是对 Luke 的画像，不进公开仓库。

用法：
  explore.py init                      读 interests.md，建或更新 arms.json（保留已有计数）
  explore.py status                    状态 JSON：候选池、好候选几条、没答的日报、下一份日报、这一轮派不派侦察兵（throttle）
  explore.py pick [--n 3]              抽签选这一轮的方向和侦察兵，给每个侦察兵写一份任务段落
  explore.py ingest <round>            收 inbox/<round>-*.json：去重、进候选池、记线索
  explore.py score [--engine auto]     给没打分的候选打分：Jev 分类（只发公开内容）、本地模型（LOCAL_MODEL，现在是 Inkling）打"想不想看"；
                                       本地模型不能用时留到下一轮（要用 Opus 得明写 --engine opus），每条记 scorer；本地模型能用时，别的模型打过的新候选重打
  explore.py digest [--size 10]        出一份日报：6 条最可能想看 + 2 条最拿不准 + 2 条新方向，顺序打乱；没答的日报再多也照出
  explore.py enrich <digest> <briefs>  把简介 subagent（tools/explore/BRIEF.md）交回的 JSON 并进日报，重写网页数据
  explore.py learn <digest> <letters>  记 Luke 的回答：letters 是想看的字母，如 ACF；都不想看写 -
  explore.py aihot [--all]             从 AIHOT 拉最近 24 小时的精选进候选池（免费，不派 subagent）
  explore.py due                       这一轮要不要出日报、做每天和每周的活。日报每周一份：周六 8 点起，好内容（p≥0.6）攒够 10 条才出
  explore.py mark daily|weekly|likes   做完每天、每周的活或点赞对账后记一笔
  explore.py close [--before STAMP]    把没答的旧日报收起来：不再算没答，网页上不再显示
  explore.py report                    命中率：按槽位、方向、侦察兵；预测器在这些回答上的成绩
"""
import argparse, collections, datetime as dt, json, random, re, sys, urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DIR = REPO / "private" / "explore"
sys.path.insert(0, str(REPO / "tools" / "evolve"))
import l1_eval as E  # noqa: E402

ARMS, POOL, LEADS, ROUNDS, LABELS = (DIR / n for n in ("arms.json", "pool.jsonl", "leads.jsonl", "rounds.jsonl", "labels.jsonl"))
SCOUTS = ("x", "paper", "community", "ja", "aihot")
FRESH_HOURS = 48          # 候选只留 48 小时，没展示就作废（Luke 2026-10-21 定的）
# 日报每周一份（Luke 2026-11-08 选了 A：每天两份答不过来，三周没答，侦察兵停了，日报只剩 AIHOT）
DIGEST_WEEKDAY = 5        # 周六出（周一是 0）
DIGEST_HOUR = 8           # 早上 8 点起
DIGEST_LAST_HOUR = 21     # 晚上 10 点以后不出，不在夜里推送；没出成就等第二天 8 点
GOOD_P = 0.6              # "好内容"：预测想看的概率到 0.6（本地模型换成 Inkling 后，分数在出口换算回 Qwen 的刻度，见 l1_eval.RESCALE）
GOOD_MIN = 10             # 攒够 10 条好内容才出
SCOUT_LEAD_HOURS = 24     # 出日报前 24 小时开始派侦察兵，到这周日报出来为止；其余时间只拉 AIHOT（一天能收 60 条左右好候选，够用）


def now():
    return dt.datetime.now()


def read_jsonl(p):
    # 推文里有 U+2028 这类字符，按 \n 切，不用 splitlines
    return [json.loads(l) for l in p.read_text().split("\n") if l.strip()] if p.exists() else []


def write_jsonl(p, rows):
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def append_jsonl(p, row):
    with open(p, "a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def expire(pool):
    """超过 48 小时还没展示的候选改成 expired，不再进日报。去重时仍算"见过"，不会被重新收进来。"""
    cut = now() - dt.timedelta(hours=FRESH_HOURS)
    n = 0
    for r in pool:
        if r["status"] == "new" and dt.datetime.fromisoformat(r["found"]) < cut:
            r["status"] = "expired"
            n += 1
    return n


def fresh_good(pool):
    """还没过期、打过分、预测想看到 GOOD_P 的新候选。只读不改。"""
    cut = now() - dt.timedelta(hours=FRESH_HOURS)
    return [r for r in pool if r["status"] == "new" and r.get("p", 0) >= GOOD_P and dt.datetime.fromisoformat(r["found"]) >= cut]


# ---------- 每周的日报时刻 ----------
def digest_slot(t):
    """这一周的出日报时刻：最近一个周六的 8 点（t 在周六 8 点以前时，就是今天 8 点）。"""
    d = t.date() - dt.timedelta(days=(t.weekday() - DIGEST_WEEKDAY) % 7)
    return dt.datetime.combine(d, dt.time(DIGEST_HOUR))


def week_done(t, ds=None):
    """这一周（从周六 0 点算）已经出过日报了吗。"再来一批"出的也算。"""
    start = digest_slot(t).replace(hour=0)
    return any(dt.datetime.fromisoformat(x["created"]) >= start for x in (digests() if ds is None else ds))


def scouting(t, ds=None):
    """该不该派侦察兵：日报前 SCOUT_LEAD_HOURS 小时起，到这周日报出来为止。"""
    slot = digest_slot(t)
    if t >= slot and not week_done(t, ds):   # 到点了还没出（好内容没攒够）：接着找
        return True
    upcoming = slot if t < slot else slot + dt.timedelta(days=7)
    return upcoming - t <= dt.timedelta(hours=SCOUT_LEAD_HOURS)


# ---------- 去重用的键 ----------
def key_of(url):
    url = (url or "").strip()
    m = re.search(r"(?:x|twitter)\.com/[^/]+/(?:status|article)/(\d+)", url)
    if m:
        return "x:" + m.group(1)
    m = re.search(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", url)
    if m:
        return "arxiv:" + m.group(1)
    u = urllib.parse.urlsplit(url)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(u.query) if not k.lower().startswith("utm_") and k.lower() not in ("ref", "ref_src", "source", "s", "t")]
    host = u.netloc.lower().removeprefix("www.")
    return "url:" + host + u.path.rstrip("/") + ("?" + urllib.parse.urlencode(q) if q else "")


def known_keys():
    keys = set()
    for f in (REPO / "clips").glob("*.md"):
        m = re.search(r"^url:\s*(\S+)", f.read_text().split("\n---", 1)[0], re.M)
        if m:
            keys.add(key_of(m.group(1)))
    keys |= {r["key"] for r in read_jsonl(POOL)}
    skip = REPO / ".skip_ids"
    if skip.exists():
        keys |= {"x:" + l.strip() for l in skip.read_text().split("\n") if l.strip()}
    return keys


# ---------- 兴趣地图 ----------
def parse_interests():
    rows = []
    for line in (DIR / "interests.md").read_text().split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 6 and cells[1] in ("core", "adjacent"):
            rows.append(dict(id=cells[0], group=cells[1], name=cells[2], desc=cells[3],
                             keywords=[k.strip() for k in cells[4].split(";") if k.strip()],
                             scouts=[s.strip() for s in cells[5].split(",") if s.strip() in SCOUTS]))
    return rows


def load_arms():
    return json.loads(ARMS.read_text())


def save_arms(a):
    ARMS.write_text(json.dumps(a, ensure_ascii=False, indent=1))


def cmd_init(_):
    old = load_arms() if ARMS.exists() else {"directions": {}, "scouts": {}}
    arms = {"directions": {}, "scouts": {s: old["scouts"].get(s, {"shown": 0, "hit": 0}) for s in SCOUTS}}
    for d in parse_interests():
        c = old["directions"].get(d["id"], {})
        arms["directions"][d["id"]] = {**d, "shown": c.get("shown", 0), "hit": c.get("hit", 0),
                                       "added": c.get("added", now().strftime("%Y-%m-%d"))}
    gone = set(old["directions"]) - set(arms["directions"])
    for g in gone:   # 从地图上删掉的方向，计数留着备查
        arms.setdefault("retired", {})[g] = old["directions"][g]
    save_arms(arms)
    print(f"兴趣地图：{len(arms['directions'])} 个方向" + (f"，退役 {len(gone)} 个" if gone else ""))


def draw(arm, rng):
    return rng.betavariate(arm["hit"] + 1, arm["shown"] - arm["hit"] + 1)


def top_authors(n=15):
    c = collections.Counter()
    for f in (REPO / "clips").glob("*.md"):
        m = re.search(r'^author:.*\(@([A-Za-z0-9_]+)\)', f.read_text().split("\n---", 1)[0], re.M)
        if m:
            c[m.group(1)] += 1
    return [a for a, _ in c.most_common(n)]


def variant_next():
    # 只数试验开始以后（plan 里带 variant 的）；以前的几百次不算，不然会一直派省钱版
    n = collections.Counter(c["variant"] for r in read_jsonl(ROUNDS) if "plan" in r for c in r["plan"] if "variant" in c)
    return "lite" if n["lite"] < n["full"] else "full"


def cmd_pick(a):
    arms, rng = load_arms(), random.Random()
    # 每 20 分钟一轮时，X 每小时最多派 1 次（X 搜索接口容易 429）
    recent = [r for r in read_jsonl(ROUNDS) if "plan" in r and now() - dt.datetime.fromisoformat(r["at"]) < dt.timedelta(minutes=50)]
    x_recent = any(c.get("scout") == "x" for r in recent for c in r["plan"])
    rid = now().strftime("%Y%m%d-%H%M")
    groups = ["core"] * (a.n - 1) + ["adjacent"]
    chosen, used_x = [], x_recent
    for g in groups:
        # 只能靠脚本拉的方向（AIHOT）不派侦察兵
        pool = [(draw(d, rng), k) for k, d in arms["directions"].items()
                if d["group"] == g and k not in {c["direction"] for c in chosen} and set(d["scouts"]) - {"aihot"}]
        if not pool:
            continue
        _, did = max(pool)
        d = arms["directions"][did]
        options = [s for s in d["scouts"] if s != "aihot" and not (s == "x" and used_x)] or [s for s in d["scouts"] if s != "x"] or ["community"]
        scout = max(options, key=lambda s: draw(arms["scouts"][s], rng))
        used_x |= scout == "x"
        chosen.append(dict(slot=g, direction=did, scout=scout))
    since = (now() - dt.timedelta(days=30)).strftime("%Y-%m-%d")
    for i, c in enumerate(chosen, 1):
        d = arms["directions"][c["direction"]]
        # 对照试验（2026-10-24）：按累计次数轮流给标准版和省钱版，保证两边数量接近
        c["variant"] = variant_next()
        c["out"] = str(DIR / "inbox" / f"{rid}-{i}.json")
        c["brief"] = str(DIR / "inbox" / f"{rid}-{i}.brief.md")
        lines = [f"# 这一轮的任务（{rid} 第 {i} 个侦察兵）", "",
                 f"- 轮次 round：{rid}", f"- 方向 direction：{c['direction']}（{d['name']}）", f"- 方向说明：{d['desc']}",
                 f"- 可以用的关键词（自己再扩展）：{'; '.join(d['keywords'])}",
                 f"- 侦察兵 scout：{c['scout']}", f"- 优先这个日期之后的内容：{since}",
                 f"- 输出文件 out：{c['out']}",
                 f"- 版本：{c['variant']}（lite 就照 SCOUT.md 的「省钱版」做）"]
        reader = DIR / "reader.md"
        if reader.exists():
            lines.append(f"- 读者：{reader.read_text().strip()}")
        if c["scout"] == "x":
            lines.append(f"- 他常看的作者（可以 from: 搜，也可以看他们最近在聊什么）：{', '.join('@' + x for x in top_authors())}")
        if c["slot"] == "adjacent":
            lines.append("- 这是一个新方向：他以前很少看。找这个领域里最容易让一个 AI 产品人眼前一亮的入门级好东西，不要太偏门")
        Path(c["brief"]).write_text("\n".join(lines) + "\n")
    append_jsonl(ROUNDS, {"round": rid, "at": now().isoformat(timespec="seconds"), "plan": chosen})
    print(json.dumps({"round": rid, "scouts": chosen}, ensure_ascii=False, indent=1))


# ---------- 收候选 ----------
def cmd_ingest(a):
    keys = known_keys()
    pool = read_jsonl(POOL)
    expire(pool)
    added = dup = bad = nleads = 0
    notes = []
    plan = next((r["plan"] for r in read_jsonl(ROUNDS) if r.get("round") == a.round and "plan" in r), [])
    for f in sorted((DIR / "inbox").glob(f"{a.round}-*.json")):
        idx = int(f.stem.rsplit("-", 1)[-1]) - 1 if f.stem.rsplit("-", 1)[-1].isdigit() else -1
        variant = plan[idx].get("variant", "full") if 0 <= idx < len(plan) else "full"
        try:
            d = json.loads(f.read_text())
        except Exception as e:
            bad += 1
            notes.append(f"{f.name} 读不了：{e}")
            continue
        for it in d.get("items", []):
            if not it.get("url"):
                bad += 1
                continue
            k = key_of(it["url"])
            if k in keys:
                dup += 1
                continue
            keys.add(k)
            pool.append(dict(key=k, url=it["url"], title=it.get("title", ""), author=it.get("author", ""),
                             published=it.get("published", ""), source=it.get("source", ""), snippet=it.get("snippet", "")[:1200],
                             what=it.get("what", ""), why=it.get("why", ""), direction=d.get("direction", ""),
                             scout=d.get("scout", ""), variant=variant, round=a.round,
                             found=now().isoformat(timespec="seconds"), status="new"))
            added += 1
        for l in d.get("leads", []):
            append_jsonl(LEADS, {**l, "round": a.round, "direction": d.get("direction", "")})
            nleads += 1
        if d.get("notes"):
            notes.append(f"{d.get('scout')}: {d['notes']}")
    write_jsonl(POOL, pool)
    rec = {"round": a.round, "ingested": added, "dup": dup, "bad": bad, "leads": nleads, "notes": notes}
    append_jsonl(ROUNDS, {"round": a.round, "at": now().isoformat(timespec="seconds"), "ingest": rec})
    print(json.dumps(rec, ensure_ascii=False))


# ---------- AIHOT：不用派 subagent 的现成来源 ----------
def cmd_aihot(a):
    """从 AIHOT（aihot.news，匿名只读、免费）拉最近 24 小时的精选，进候选池，方向记为 ai-news。
    不装它的 skill（安装脚本带去重统计 ID），直接调公开接口；User-Agent 用通用写法。"""
    import urllib.request
    url = "https://aihot.news/api/v1/items?window=24h&limit=100" + ("&mode=all" if a.all else "")
    # 2026-11-29 起 AIHOT 只发压缩内容，不带 Accept-Encoding 会回 406
    req = urllib.request.Request(url, headers={"User-Agent": "weird-knowledge-research-bot",
                                               "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            import gzip
            raw = gzip.decompress(raw)
        items = json.loads(raw)["items"]
    keys, pool = known_keys(), read_jsonl(POOL)
    expire(pool)
    rid, added = now().strftime("%Y%m%d-%H%M") + "-aihot", 0
    for it in items:
        orig = it["links"].get("original") or it["links"]["aihot"]
        k = key_of(orig)
        if k in keys:
            continue
        keys.add(k)
        pool.append(dict(key=k, url=orig, aihot=it["links"]["aihot"], title=it["title"], author=it["source"]["name"],
                         published=(it.get("publishedAt") or "")[:10], source="AIHOT · " + it["source"]["name"],
                         snippet=(it.get("summary") or "")[:1200], what=it.get("summary", "")[:120], why=it.get("reason", ""),
                         direction="ai-news", scout="aihot", round=rid, found=now().isoformat(timespec="seconds"), status="new"))
        added += 1
    write_jsonl(POOL, pool)
    append_jsonl(ROUNDS, {"round": rid, "at": now().isoformat(timespec="seconds"), "aihot": {"fetched": len(items), "ingested": added}})
    print(json.dumps({"round": rid, "fetched": len(items), "ingested": added}, ensure_ascii=False))


# ---------- 打分 ----------
SYS = "你在模拟一个具体的人：Luke。判断他看到这条内容时，会不会想点开看、会不会点赞或收藏。只回答一个字母：A 表示想看，B 表示不想看。"


def positives():
    """点赞过的、在探索日报里说想看的：都当"他喜欢的例子"。"""
    docs = E.liked_docs(set())
    docs += [{"id": r["key"], "text": (r.get("title", "") + "\n" + r.get("text", ""))[:600]} for r in read_jsonl(LABELS) if r["label"] == 1]
    return docs


def explore_prompt(r, profile, examples):
    return "\n\n".join([
        "【Luke 的档案】\n" + profile,
        "【他以前点赞过、说想看的相似内容】\n" + "\n\n".join(f"- {e['text'][:400]}" for e in examples),
        f"【要判断的内容】来源：{r['source']}　作者：{r['author']}\n标题：{r['title']}\n{r['snippet'][:1200]}\n（一句话说明：{r['what']}）",
        "Luke 会想看这条吗？A 想看，B 不想看。只回答一个字母。"])


def local_p(text):
    return round(E.local_ab(SYS, text, task="explore"), 4)   # 模型不对或回不出 A/B 时报错，score 把它留到下一轮


def jev_quality(author, text):
    """客观题交给 Jev 打（只看公开内容，和 Luke 的口味无关）：是不是一手材料、有没有具体数据或实测、是不是标题党。"""
    import urllib.request
    q = {"primary": {"type": "choice", "instructions": "这条内容的来源性质",
                     "criteria": {"first": "一手：作者本人的研究、实测、官方发布或原始数据",
                                  "relay": "转述：转发、总结或评论别人的东西",
                                  "promo": "推广：卖课、引流、广告"}},
         "concrete": {"type": "score", "instructions": "有没有能核对的具体东西（数字、实验、代码、链接到原始资料）",
                      "criteria": ["1：几乎没有", "2：有一些", "3：有清楚的数据或实测"]},
         "clickbait": {"type": "choice", "instructions": "标题或开头是不是标题党、营销腔（夸张、制造焦虑、求你一定要看）",
                       "criteria": {"yes": "是", "no": "不是"}}}
    req = urllib.request.Request("https://api.typesafe.ai/v1/systemone",
                                 json.dumps({"model": "jev-latest", "state": f"作者：{author}\n\n{text[:2500]}", "questions": q}).encode(),
                                 {"Content-Type": "application/json", "Authorization": f"Bearer {E.os.environ['TYPESAFE_API_KEY']}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        d = json.load(r)
    a = d["answers"]
    return dict(q_primary={"first": "一手", "relay": "转述", "promo": "推广"}[a["primary"]["choice"]],
                q_concrete=a["concrete"]["score"] + 1, q_clickbait=a["clickbait"]["choice"] == "yes",
                tokens=d.get("usage", {}).get("input_tokens", 0))


OPUS_SYS = ("你在模拟一个具体的人：Luke。给你他的档案、他喜欢过的内容，和一批新内容。"
            "对每条新内容估计他会想点开看、点赞或收藏的概率（0 到 1）。只输出 JSON 对象：{\"编号\": 概率}。")


def opus_batch(rows, profile, index, k=12):
    """明写 --engine opus 时用：一批交给 Opus，回每条的概率。"""
    import opus_judge as OJ
    seen, ex = set(), []
    for r in rows:   # 例子取这批内容各自最像的几条，合起来去重
        for e in index.top(f"{r['title']}\n{r['snippet']}", 3):
            if e["id"] not in seen:
                seen.add(e["id"])
                ex.append(e)
    parts = ["【Luke 的档案】\n" + profile,
             "【他以前点赞过、说想看的相似内容】\n" + "\n\n".join(f"- {e['text'][:300]}" for e in ex[:k * 2]),
             "【要判断的内容】\n" + "\n\n".join(
                 f"[{i}] 来源：{r['source']}　作者：{r['author']}\n标题：{r['title']}\n{r['snippet'][:800]}\n（一句话说明：{r['what']}）"
                 for i, r in enumerate(rows)),
             f"按编号 0～{len(rows) - 1} 输出 JSON。"]
    out = OJ.ask_json(OPUS_SYS, "\n\n".join(parts))
    return {int(k): max(0.0, min(1.0, float(v))) for k, v in out.items() if str(k).isdigit()}


def cmd_score(a):
    E.load_env()
    import jev_classify as JC
    import opus_judge as OJ
    pool = read_jsonl(POOL)
    expire(pool)
    cur = OJ.local_name()
    # 2026-12-20 起不再自动改用 Opus（Luke：订阅的 Opus 是开发用的）。本地模型不能用就不打分，留到下一轮；要用 Opus 得明写 --engine opus
    engine = "opus" if a.engine == "opus" else "local"
    # 本地模型能用时，别的模型（换模型前的 Qwen、兜底的 Opus）打过分的新候选也重打，一份日报里的分尽量出自同一个模型
    stale = lambda r: engine == "local" and "p" in r and r.get("scorer", "qwen") != cur  # noqa: E731
    todo = [r for r in pool if r["status"] == "new" and ("p" not in r or stale(r) or (a.quality and "q_primary" not in r))][: a.limit]
    if not todo:
        print("没有要打分的候选")
        return
    champ = json.loads((E.PRIVATE / "l1" / "champion.json").read_text())
    profile = (E.PRIVATE / "luke" / champ["profile"]).read_text()
    index = E.Index(positives())
    jev_tokens = fails = 0
    for i, r in enumerate(todo, 1):
        text = f"{r['title']}\n{r['snippet']}"
        if "kind" not in r:
            try:   # 只发公开内容：作者和原文片段
                j = JC.ask(r["author"], text)
                r.update(kind=j["kind"], kind_conf=j["kind_conf"], topic=j["topic"], topic_conf=j["topic_conf"])
                jev_tokens += j["tokens"]
            except Exception:
                pass
        if "q_primary" not in r:
            try:
                qq = jev_quality(r["author"], text)
                jev_tokens += qq.pop("tokens")
                r.update(qq)
            except Exception:
                pass
        if engine != "local" or ("p" in r and not stale(r)):
            continue
        if fails >= 3:   # 本地模型连续出错，这一轮不再试，Jev 分类照做
            continue
        try:
            p_new = local_p(explore_prompt(r, profile, index.top(text, champ.get("k", 8))))
            if "p" in r:   # 换模型前的分留着
                r["p_" + r.get("scorer", "qwen")] = r["p"]
            r["p"], r["scorer"], r["scored"] = p_new, cur, now().isoformat(timespec="seconds")
        except Exception as e:
            fails += 1
            if fails >= 3:
                print(f"本地模型连续出错，剩下的留到下一轮：{e}", file=sys.stderr)
        if i % 25 == 0:
            print(f"  {i}/{len(todo)}", file=sys.stderr, flush=True)
            write_jsonl(POOL, pool)
    if engine == "opus":   # 只有明写 --engine opus 才走这里，按 15 条一批
        rest = [r for r in todo if "p" not in r]
        for b in range(0, len(rest), 15):
            batch = rest[b:b + 15]
            try:
                ps = opus_batch(batch, profile, index)
            except Exception as e:
                print(f"Opus 打分出错，先停：{e}", file=sys.stderr)
                break
            for j, r in enumerate(batch):
                if j in ps:
                    r["p"], r["scorer"], r["scored"] = round(ps[j], 4), "opus", now().isoformat(timespec="seconds")
            write_jsonl(POOL, pool)
    write_jsonl(POOL, pool)
    n = sum("p" in r for r in todo)
    by = collections.Counter(r.get("scorer") for r in todo if "p" in r)
    print(f"打分 {n}/{len(todo)} 条（{dict(by)}）；Jev 输入 {jev_tokens} token，约 {jev_tokens / 1e6 * 0.042:.4f} 美元")


# ---------- 日报 ----------
def digests():
    # 只认 <stamp>.json；同目录还有 .page.json（网页数据）和 .briefs.json（简介）
    return [json.loads(f.read_text()) for f in sorted((DIR / "digests").glob("*.json")) if re.fullmatch(r"\d{8}-\d{4}\.json", f.name)]


def cmd_digest(a):
    # 到点就出，不因为有没答的日报而停（Luke 2026-10-25 选了 B：原来没答满 3 份就停出，侦察兵却照跑，两天白跑）
    arms = load_arms()
    pool = read_jsonl(POOL)
    expire(pool)
    cand = [r for r in pool if r["status"] == "new" and "p" in r]
    picked = []

    def take(rows, n, slot, cap=2):
        # cap：同一个方向在这个槽位里最多几条；整份日报里同一方向最多 4 条
        for r in rows:
            if sum(1 for p in picked if p["slot"] == slot) >= n:
                break
            same = [p for p in picked if p["row"]["direction"] == r["direction"]]
            if any(p["row"] is r for p in picked) or sum(p["slot"] == slot for p in same) >= cap or len(same) >= 4:
                continue
            picked.append({"row": r, "slot": slot})

    n_top = a.size - 4
    take(sorted(cand, key=lambda r: -r["p"]), n_top, "top")
    take(sorted(cand, key=lambda r: abs(r["p"] - 0.5)), 2, "uncertain", cap=1)
    adj = [r for r in cand if arms["directions"].get(r["direction"], {}).get("group") == "adjacent"]
    take(sorted(adj, key=lambda r: -r["p"]), 2, "new", cap=1)
    if len(picked) < a.size:   # 某一类不够，就用预测分最高的补齐
        take(sorted(cand, key=lambda r: -r["p"]), sum(p["slot"] == "top" for p in picked) + a.size - len(picked), "top", cap=3)
    if not picked:
        print(json.dumps({"skipped": True, "reason": "候选池里没有打过分的新候选"}, ensure_ascii=False))
        return
    random.shuffle(picked)
    stamp = now().strftime("%Y%m%d-%H%M")
    items = []
    for letter, p in zip("ABCDEFGHIJKLMNOPQRST", picked):
        r = p["row"]
        r["status"], r["digest"] = "shown", stamp
        items.append(dict(letter=letter, key=r["key"], slot=p["slot"], direction=r["direction"],
                          direction_name=arms["directions"].get(r["direction"], {}).get("name", r["direction"]),
                          scout=r["scout"], p=r["p"], url=r["url"], title=r["title"], author=r["author"],
                          source=r["source"], published=r["published"], what=r["what"], why=r["why"],
                          kind=r.get("kind", ""), topic=r.get("topic", "")))
    d = {"stamp": stamp, "created": now().isoformat(timespec="seconds"), "answered": False, "format": 2, "items": items}
    write_jsonl(POOL, pool)
    write_digest(d)
    print(f"\n下一步：按 tools/explore/BRIEF.md 派简介 subagent，交回后跑 explore.py enrich {stamp} <briefs.json>")


PAGE_KEYS = ("letter", "slot", "url", "title", "author", "source", "published", "what", "title_zh", "intro", "for_you", "length", "read")


def write_digest(d):
    """写日报的三份文件：完整记录 .json、给对话看的 .md、给网页数据库的 .page.json。"""
    stamp, items = d["stamp"], d["items"]
    (DIR / "digests" / f"{stamp}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
    md = [f"# lukeeMind 日报 {stamp}", "", "想看哪几条？回字母就行（例：ACF；都不想看回 -）。", ""]
    for it in items:
        md.append(f"**{it['letter']}. {it.get('title_zh') or it['title']}**")
        md += [f"- {x}" for x in it["intro"]] if it.get("intro") else [it["what"]]   # 有要点就不放侦察兵那句话
        if it.get("for_you"):
            md.append(f"和你的关系：{it['for_you']}")
        md += [" · ".join(x for x in (it["source"], it["author"], it["published"] or "日期未知", it.get("length"), it["url"]) if x), ""]
    (DIR / "digests" / f"{stamp}.md").write_text("\n".join(md))
    # 给日报网页的数据库文档：不放预测分和方向，免得影响 Luke 的判断
    page = {"stamp": stamp, "created": d["created"], "items": [{k: it[k] for k in PAGE_KEYS if it.get(k) not in (None, "", [])} for it in items]}
    (DIR / "digests" / f"{stamp}.page.json").write_text(json.dumps(page, ensure_ascii=False))
    print("\n".join(md))
    print(f"\n网页数据：{DIR / 'digests' / f'{stamp}.page.json'}（ArtifactData set，collection digests，doc_id {stamp}）")


def cmd_enrich(a):
    """简介 subagent 读完原文交回 {字母: {title_zh, intro, for_you, length, read}}，并进日报。缺的字母照旧只有一句话。"""
    f = DIR / "digests" / f"{a.digest}.json"
    d = json.loads(f.read_text())
    briefs = json.loads(Path(a.briefs).read_text())
    got = []
    for it in d["items"]:
        b = briefs.get(it["letter"]) or {}
        intro = [str(x).strip() for x in (b.get("intro") or []) if str(x).strip()][:5]
        if not intro:
            continue
        it.update(intro=intro, title_zh=str(b.get("title_zh") or "").strip(), for_you=str(b.get("for_you") or "").strip(),
                  length=str(b.get("length") or "").strip(), read=bool(b.get("read", True)))
        got.append(it["letter"])
    d["format"] = 2
    write_digest(d)
    print(json.dumps({"enriched": "".join(got), "missing": "".join(it["letter"] for it in d["items"] if it["letter"] not in got)}))


# ---------- 记回答 ----------
def cmd_learn(a):
    f = DIR / "digests" / f"{a.digest}.json"
    d = json.loads(f.read_text())
    if d.get("answered"):
        sys.exit(f"日报 {a.digest} 已经记过回答了")
    want = set() if a.letters.strip() == "-" else set(a.letters.strip().upper())
    letters = {it["letter"] for it in d["items"]}
    if want - letters:
        sys.exit(f"日报里没有这些字母：{''.join(sorted(want - letters))}")
    arms = load_arms()
    pool = {r["key"]: r for r in read_jsonl(POOL)}
    opened = opened_set()
    at = now().isoformat(timespec="seconds")
    wanted = []
    for it in d["items"]:
        y = int(it["letter"] in want)
        it["label"] = y
        for grp, k in (("directions", it["direction"]), ("scouts", it["scout"])):
            if k in arms[grp]:
                arms[grp][k]["shown"] += 1
                arms[grp][k]["hit"] += y
        r = pool.get(it["key"], {})
        r.update(status="answered", label=y)
        append_jsonl(LABELS, dict(key=it["key"], url=it["url"], label=y, source="digest", opened=(a.digest, it["letter"]) in opened,
                                  slot=it["slot"], direction=it["direction"],
                                  scout=it["scout"], p=it["p"], scorer=r.get("scorer", "qwen"), digest=a.digest, at=at, title=it["title"],
                                  text=r.get("snippet", "")[:600]))
        if it["key"].startswith("x:"):   # 推文的回答也是点赞预测（L1）最强的标签
            append_jsonl(E.PRIVATE / "l1" / "labels.jsonl", {"id": it["key"][2:], "author": it["author"].lstrip("@"),
                                                              "text": r.get("snippet", ""), "label": y,
                                                              "source": f"explore-{a.digest}", "asked_p": it["p"]})
        if y:
            wanted.append({k: it[k] for k in ("letter", "url", "title", "author", "source", "published", "what", "direction")})
    d.update(answered=True, answered_at=at, answer=a.letters)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    write_jsonl(POOL, list(pool.values()))
    save_arms(arms)
    promote = [k for k, v in arms["directions"].items() if v["group"] == "adjacent" and v["hit"] >= 3]
    print(json.dumps({"wanted": wanted, "hit": f"{len(want)}/{len(d['items'])}",
                      "promote_to_core": promote}, ensure_ascii=False, indent=1))


def cmd_close(a):
    """把没答的旧日报收起来：不再算"没答"，网页上也不再显示。Luke 之后真答了照样能用 learn 记。
    2026-11-08 改成每周一份时，把之前没答的 28 份一次收掉，免得网页上堆一长串。"""
    closed = []
    at = now().isoformat(timespec="seconds")
    for d in digests():
        if d.get("answered") or d.get("closed") or (a.before and d["stamp"] > a.before):
            continue
        d.update(closed=True, closed_at=at, closed_why=a.why)
        (DIR / "digests" / f"{d['stamp']}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
        pf = DIR / "digests" / f"{d['stamp']}.page.json"
        if pf.exists():   # 网页数据也带上记号，以后重写这份网页数据时不会又冒出来
            page = json.loads(pf.read_text())
            page["closed"] = True
            pf.write_text(json.dumps(page, ensure_ascii=False))
        closed.append(d["stamp"])
    print(json.dumps({"closed": closed, "n": len(closed),
                      "next": "用 ArtifactData batch 把这些 digests/<stamp> 都 update 成 {closed: true}"}, ensure_ascii=False))


# ---------- 定时的活：这一轮该不该做 ----------
def cmd_due(_):
    """这一轮要做哪些定时的活。日报每周一份：周六 8 点起，这周还没出、好内容攒够 GOOD_MIN 条才出；
    没攒够就每小时再看一次（只在 8～21 点出）。每天、每周、点赞对账各有自己的记号，不重复做。"""
    t = now()
    marks = DIR / "marks"
    marks.mkdir(exist_ok=True)
    good = len(fresh_good(read_jsonl(POOL)))
    window = t >= digest_slot(t) and DIGEST_HOUR <= t.hour <= DIGEST_LAST_HOUR and not week_done(t)
    digest = window and good >= GOOD_MIN
    daily = t.hour >= 8 and not (marks / f"daily-{t:%Y%m%d}").exists()
    weekly = t.weekday() == 6 and t.hour >= 20 and not (marks / f"weekly-{t:%Y%m%d}").exists()
    likes = not (marks / f"likes-{t:%Y%m%d}-{t.hour // 3}").exists()   # 点赞对账每 3 小时一次
    print(json.dumps({"digest": digest, "daily": daily, "weekly": weekly, "likes": likes,
                      "good": f"{good}/{GOOD_MIN}", "digest_wait": window and not digest}))


def cmd_mark(a):
    """做完每天或每周的活以后记一笔，同一天不再做第二次。"""
    (DIR / "marks").mkdir(exist_ok=True)
    tag = f"{now():%Y%m%d}-{now().hour // 3}" if a.job == "likes" else f"{now():%Y%m%d}"
    (DIR / "marks" / f"{a.job}-{tag}").write_text(now().isoformat(timespec="seconds"))
    print(f"记下：{a.job} {now():%Y-%m-%d}")


# ---------- 从 Luke 的真实行为里自动取标签（Luke 2026-10-21 选的 A） ----------
def cmd_likes(a):
    """点赞自动对账：拉 @LukeLiu95 最近的点赞。候选池里的推文被他点了赞，记成"想看"（source=like）；
    库里还没有的新点赞写进 likes/pending.jsonl，交给主会话按流程三存。只读 X，不点赞。"""
    import subprocess
    r = subprocess.run(["opencli", "twitter", "likes", "LukeLiu95", "--limit", str(a.limit), "--window", "background", "-f", "json"],
                       capture_output=True, text=True, timeout=600)
    likes = json.loads(r.stdout).get("data", []) if r.returncode == 0 and r.stdout.strip() else []
    if not likes:
        print(json.dumps({"error": "没拉到点赞", "detail": (r.stderr or "")[-200:]}, ensure_ascii=False))
        return
    d = DIR / "likes"
    d.mkdir(exist_ok=True)
    write_jsonl(d / f"{now():%Y%m%d-%H%M}.jsonl", likes)
    pool = read_jsonl(POOL)
    bykey = {r["key"]: r for r in pool}
    have = {(l["key"], l.get("source", "digest")) for l in read_jsonl(LABELS)}
    matched = 0
    for lk in likes:
        r = bykey.get("x:" + str(lk["id"]))
        if not r or (r["key"], "like") in have:
            continue
        r["liked"] = True
        append_jsonl(LABELS, dict(key=r["key"], url=r["url"], label=1, source="like", slot="like", direction=r["direction"],
                                  scout=r["scout"], p=r.get("p"), scorer=r.get("scorer", "qwen"), digest=r.get("digest", ""),
                                  at=now().isoformat(timespec="seconds"), title=r["title"], text=r.get("snippet", "")[:600]))
        matched += 1
    write_jsonl(POOL, pool)
    in_clips = known_keys()
    skip_file = REPO / ".skip_ids"   # Luke 不要的推文编号（本地、不进 git），不再当新点赞拿回来
    skip = set(skip_file.read_text().split()) if skip_file.exists() else set()
    pending = [lk for lk in likes if "x:" + str(lk["id"]) not in in_clips and str(lk["id"]) not in skip]
    write_jsonl(d / "pending.jsonl", pending)
    print(json.dumps({"likes": len(likes), "matched_pool": matched, "pending_import": len(pending),
                      "pending_file": str(d / "pending.jsonl")}, ensure_ascii=False))


def opened_set():
    return {(o["stamp"], o["letter"]) for o in read_jsonl(DIR / "opens.jsonl")}


def cmd_opens(a):
    """日报网页记下的"点开原文"：读 ArtifactData list 存下的 opens 文档，写进 opens.jsonl，并补到已记的回答上。"""
    seen = opened_set()
    new = []
    for f in Path(a.dir).glob("*.json"):
        d = json.loads(f.read_text())
        d = d.get("data", d)
        if d.get("stamp") and d.get("letter") and (d["stamp"], d["letter"]) not in seen:
            new.append({"stamp": d["stamp"], "letter": d["letter"], "at": d.get("at", "")})
            seen.add((d["stamp"], d["letter"]))
    for o in new:
        append_jsonl(DIR / "opens.jsonl", o)
    keys = {}
    for dg in digests():
        for it in dg["items"]:
            keys[(dg["stamp"], it["letter"])] = it["key"]
    opened_keys = {(keys.get(k), k[0]) for k in seen if k in keys}
    rows = read_jsonl(LABELS)
    for r in rows:
        if r.get("source", "digest") == "digest":
            r["opened"] = (r["key"], r["digest"]) in opened_keys
    write_jsonl(LABELS, rows)
    print(json.dumps({"new_opens": len(new), "total_opens": len(seen)}, ensure_ascii=False))


def cmd_cost(a):
    """记下一个侦察兵这次花了多少 token（看 subagent 完成通知里的 subagent_tokens），对照试验要算花费。"""
    append_jsonl(ROUNDS, {"round": a.round, "at": now().isoformat(timespec="seconds"),
                          "cost": {"scout": a.i, "tokens": a.tokens, "tool_uses": a.tool_uses}})
    print("记下了")


def variant_report():
    """标准版 vs 省钱版：每次花多少、交多少条、日报里命中多少。"""
    rounds = read_jsonl(ROUNDS)
    var = {(r["round"], i + 1): c["variant"] for r in rounds if "plan" in r for i, c in enumerate(r["plan"]) if "variant" in c}
    cost = collections.defaultdict(list)
    for r in rounds:
        if "cost" in r:
            v = var.get((r["round"], int(r["cost"]["scout"])))
            if v:
                cost[v].append(r["cost"]["tokens"])
    pool = read_jsonl(POOL)
    cand = collections.Counter(r.get("variant") for r in pool if r.get("variant"))
    byk = {r["key"]: r.get("variant") for r in pool}
    labs = collections.defaultdict(list)
    for l in read_jsonl(LABELS):
        if l.get("source", "digest") == "digest" and byk.get(l["key"]):
            labs[byk[l["key"]]].append(l["label"])
    scouts = collections.Counter(var.values())
    out = {}
    for v in ("full", "lite"):
        t = cost.get(v, [])
        out[v] = {"scouts": scouts.get(v, 0), "cost_recorded": len(t), "avg_tokens": round(sum(t) / len(t)) if t else None,
                  "candidates": cand.get(v, 0), "answered": len(labs.get(v, [])), "hits": sum(labs.get(v, []))}
        if t and scouts.get(v):
            out[v]["tokens_per_candidate"] = round(sum(t) / len(t) / max(cand.get(v, 0) / scouts[v], 1))
    f, l = labs.get("full", []), labs.get("lite", [])
    if len(f) >= 30 and len(l) >= 30:
        rng = random.Random(5)
        worse = sum((sum(rng.choice(l) for _ in l) / len(l)) < (sum(rng.choice(f) for _ in f) / len(f)) - 0.05 for _ in range(2000)) / 2000
        cheaper = (out["lite"].get("avg_tokens") or 1e9) <= 0.7 * (out["full"].get("avg_tokens") or 0)
        out["verdict"] = {"p_lite_worse_by_5pt": round(worse, 3), "lite_30pct_cheaper": cheaper,
                          "adopt_lite": worse < 0.2 and cheaper}
    else:
        out["verdict"] = "两边日报回答各满 30 条再判"
    return out


# ---------- 状态和报告 ----------
def cmd_status(_):
    pool = read_jsonl(POOL)
    ds = digests()
    open_ = [x["stamp"] for x in ds if not x.get("answered") and not x.get("closed")]
    last = max((x.get("answered_at", "") for x in ds), default="")
    new = [r for r in pool if r["status"] == "new"]
    cut = now() - dt.timedelta(hours=FRESH_HOURS)
    new = [r for r in new if dt.datetime.fromisoformat(r["found"]) >= cut]   # 只读不改：过期的不算
    throttle = not scouting(now(), ds)   # 不在侦察时段就不派侦察兵，只拉 AIHOT
    slot = digest_slot(now())
    nxt = slot if now() < slot or not week_done(now(), ds) else slot + dt.timedelta(days=7)
    rounds = read_jsonl(ROUNDS)
    picks = [r for r in rounds if "plan" in r]
    done = {r["round"] for r in rounds if "ingest" in r}
    busy = bool(picks) and picks[-1]["round"] not in done and \
        now() - dt.datetime.fromisoformat(picks[-1]["at"]) < dt.timedelta(minutes=50)
    print(json.dumps({"busy": busy, "pool_new": len(new), "pool_unscored": sum("p" not in r for r in new), "pool_total": len(pool),
                      "digests": len(ds), "unanswered": open_, "last_answer": last, "labels": len(read_jsonl(LABELS)),
                      "good": len(fresh_good(pool)), "next_digest": nxt.isoformat(timespec="minutes"),
                      "throttle": throttle,
                      "why": (f"不在侦察时段（出日报前 {SCOUT_LEAD_HOURS} 小时起，到这周日报出来为止）" if throttle else "")},
                     ensure_ascii=False))


def rate(rows):
    return f"{sum(r['label'] for r in rows)}/{len(rows)}（{sum(r['label'] for r in rows) / len(rows):.0%}）" if rows else "无"


def cmd_report(_):
    print("标准版 vs 省钱版侦察兵：", json.dumps(variant_report(), ensure_ascii=False))
    allrows = read_jsonl(LABELS)
    likes = [r for r in allrows if r.get("source") == "like"]
    rows = [r for r in allrows if r.get("source", "digest") == "digest"]
    if likes:
        print(f"点赞对账：候选池里有 {len(likes)} 条后来被 Luke 点了赞（自动记成想看）")
    pool = {r["key"]: r for r in read_jsonl(POOL)}
    for field, name in (("q_primary", "来源性质"), ("q_concrete", "具体程度"), ("q_clickbait", "标题党")):
        g = collections.defaultdict(list)
        for r in allrows:
            v = pool.get(r["key"], {}).get(field)
            if v is not None:
                g[v].append(r)
        if g:
            print(f"按{name}（含点赞对账）：" + "，".join(f"{k} {rate(v)}" for k, v in sorted(g.items(), key=lambda kv: str(kv[0]))))
    op = [r for r in rows if r.get("opened")]
    if op:
        print(f"日报里点开过原文的 {len(op)} 条，其中选了想看 {sum(r['label'] for r in op)} 条")
    print(f"回答 {len(rows)} 条，想看 {rate(rows)}")
    for field in ("slot", "direction", "scout"):
        g = collections.defaultdict(list)
        for r in rows:
            g[r[field]].append(r)
        print(f"\n按 {field}：")
        for k, v in sorted(g.items(), key=lambda kv: -len(kv[1])):
            print(f"  {k}: {rate(v)}")
    for sc in sorted({r.get("scorer", "qwen") for r in rows}):   # 各打分模型的概率口径不同，分开算
        sub = [r for r in rows if r.get("scorer", "qwen") == sc and r.get("p") is not None]
        if sub and 0 < sum(r["label"] for r in sub) < len(sub):
            m = E.metrics([{"p": r["p"], "label": r["label"]} for r in sub])
            print(f"\n{sc} 在这些回答上（{len(sub)} 条）：AUC {m['auc']}，准确率 {m['acc']}，校准误差 {m['ece']}")
            # 按结果分开看（借自 Chen 2026《模拟客户从不走开》）：只看平均会掩盖"把不想看的也打高分"
            y1 = [r["p"] for r in sub if r["label"] == 1]
            y0 = [r["p"] for r in sub if r["label"] == 0]
            print(f"  想看的平均分 {sum(y1) / len(y1):.2f}，不想看的平均分 {sum(y0) / len(y0):.2f}，"
                  f"差 {sum(y1) / len(y1) - sum(y0) / len(y0):+.2f}（越大越好；不想看的平均分越接近 0 越好）")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("status")
    p = sub.add_parser("pick"); p.add_argument("--n", type=int, default=3)
    p = sub.add_parser("ingest"); p.add_argument("round")
    p = sub.add_parser("score"); p.add_argument("--limit", type=int, default=300)
    p.add_argument("--engine", default="auto", choices=["auto", "local", "opus"])
    p.add_argument("--quality", action="store_true", help="给已经打过分、但还没有客观题标签的候选补打")
    p = sub.add_parser("digest"); p.add_argument("--size", type=int, default=10)
    p = sub.add_parser("learn"); p.add_argument("digest"); p.add_argument("letters")
    p = sub.add_parser("enrich"); p.add_argument("digest"); p.add_argument("briefs")
    sub.add_parser("report")
    sub.add_parser("due")
    p = sub.add_parser("mark"); p.add_argument("job", choices=["daily", "weekly", "likes"])
    p = sub.add_parser("close"); p.add_argument("--before", help="只收这个编号及以前的，如 20261108-2008；不写就收全部没答的")
    p.add_argument("--why", default="改成每周一份以前没答的日报")
    p = sub.add_parser("likes"); p.add_argument("--limit", type=int, default=100)
    p = sub.add_parser("cost"); p.add_argument("round"); p.add_argument("i", type=int); p.add_argument("tokens", type=int)
    p.add_argument("--tool-uses", type=int, default=0)
    p = sub.add_parser("opens"); p.add_argument("--dir", required=True)
    p = sub.add_parser("aihot"); p.add_argument("--all", action="store_true")
    a = ap.parse_args()
    DIR.mkdir(parents=True, exist_ok=True)
    (DIR / "inbox").mkdir(exist_ok=True)
    (DIR / "digests").mkdir(exist_ok=True)
    if a.cmd in ("status", "report", "due"):
        globals()["cmd_" + a.cmd](a)
        return
    # 会改文件的命令排队执行：两个会话同时读改写候选池，会把对方刚写的冲掉（2026-10-20 丢过 46 条）
    import fcntl
    with open(DIR / ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
