#!/usr/bin/env python3
"""Reproduce every count and the chart in this investigation from the published, redacted data.

Python 3.8+, standard library only. No network.
    python3 reproduce.py            # print the numbers, rewrite chart.svg and numbers.json
    python3 reproduce.py --check    # write nothing; fail if numbers.json or chart.svg differ from a fresh build
Data (fields in data/DATA.md):
    data/requests_by_day.csv.gz   request totals per day and decoy, no labels, no sources
    data/sources.csv.gz           request counts per source and label, no dates
Counts for one exact prompt text, and anything that needs both a date and a label, come from
private records and are not reproduced here.
"""
import csv, gzip, json, sys, collections
from pathlib import Path

HERE = Path(__file__).resolve().parent
NONTEST = {"other_short", "other_long", "code_execution_request"}
SECRETS = {"env_file", "secret_config_file", "git_repo"}
AI_ROUTES = {"model_list", "chat_or_generate", "ollama_model_admin", "mcp_endpoint", "version_health"}


def load(name):
    with gzip.open(HERE / "data" / name, "rt", newline="") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        r["requests"] = int(r["requests"])
    return rows


def compute(days, srcs):
    n = {}
    req = sum(r["requests"] for r in days)
    assert req == sum(r["requests"] for r in srcs), "the two tables disagree"
    n["requests"] = req
    n["days"] = [min(r["day"] for r in days), max(r["day"] for r in days)]
    by_decoy = collections.Counter()
    for r in days:
        by_decoy[r["decoy"]] += r["requests"]
    n["first_day_by_decoy"] = {d: min(r["day"] for r in days if r["decoy"] == d) for d in sorted(by_decoy)}
    fam = collections.defaultdict(collections.Counter)
    pc_req = collections.Counter()
    for r in srcs:
        fam[r["decoy"]][r["path_family"]] += r["requests"]
        if r["prompt_class"]:
            pc_req[r["prompt_class"]] += r["requests"]

    tags = collections.defaultdict(set)
    decoys_of = collections.defaultdict(set)
    per_decoy_src = collections.defaultdict(collections.Counter)
    pc_src = collections.defaultdict(set)
    per_src_class = collections.defaultdict(collections.Counter)
    per_src_fam = collections.defaultdict(collections.Counter)
    client = collections.defaultdict(set)
    keys = collections.Counter(); key_src = collections.defaultdict(set)
    mcpm = collections.Counter()
    mcp_src_by_decoy = collections.defaultdict(set)
    logins = 0; login_src = set()
    for r in srcs:
        s, d, pf, pc, k = r["source"], r["decoy"], r["path_family"], r["prompt_class"], r["requests"]
        decoys_of[s].add(d)
        per_decoy_src[d][s] += k
        per_src_fam[s][pf] += k
        client[r["client_family"]].add(s)
        t = tags[s]
        if pf in ("model_list", "version_health"): t.add("recon")
        if pf in SECRETS: t.add("secrets")
        if pf == "admin_or_login": t.add("admin")
        if pf == "ollama_model_admin": t.add("ollama_admin")
        if r["mcp_method"] or pf == "mcp_endpoint":
            t.add("mcp"); mcp_src_by_decoy[d].add(s)
        if r["mcp_method"]:
            mcpm[d + ":" + r["mcp_method"]] += k
        if r["mcp_method"] == "tools/list": t.add("mcp_tools_list")
        if r["mcp_method"] == "tools/call": t.add("mcp_tools_call")
        if r["key_sent"]:
            t.add("key"); keys[d + ":" + r["key_sent"]] += k; key_src[r["key_sent"]].add(s)
        if r["key_sent"] == "litellm_placeholder_key": t.add("litellm_key")
        if r["openwebui_login"] == "1":
            t.add("webui_login"); logins += k; login_src.add(s)
        if pc:
            t.add("prompt"); pc_src[pc].add(s); per_src_class[s][pc] += k
            if pc in NONTEST: t.add("nontest")
            elif pc == "no_text": t.add("no_text")
            else: t.add("test")

    n["sources"] = len(decoys_of)
    n["by_decoy"] = {d: {"requests": by_decoy[d], "sources": len(per_decoy_src[d])} for d in sorted(by_decoy)}
    n["sources_on_2plus_decoys"] = sum(1 for v in decoys_of.values() if len(v) >= 2)
    count = collections.Counter(x for t in tags.values() for x in t)
    n["sources_by_behaviour"] = dict(sorted(count.items(), key=lambda x: (-x[1], x[0])))
    n["sources_only_tests"] = sum(1 for t in tags.values() if "test" in t and not t & {"nontest", "no_text"})
    n["prompt_classes"] = {c: {"requests": pc_req[c], "sources": len(pc_src[c])}
                           for c in sorted(pc_req, key=lambda c: (-pc_req[c], c))}
    psrc = collections.defaultdict(set)
    for r in srcs:
        if r["prompt_class"]: psrc[r["decoy"]].add(r["source"])
    n["prompt_share_by_decoy_pct"] = {d: round(100 * len(psrc[d]) / len(per_decoy_src[d]), 1) for d in sorted(per_decoy_src)}
    n["route_share_pct"] = {}
    for d in sorted(fam):
        tot = sum(fam[d].values())
        n["route_share_pct"][d] = {
            "ai_routes": round(100 * sum(fam[d][f] for f in AI_ROUTES) / tot, 1),
            "secret_files": round(100 * sum(fam[d][f] for f in SECRETS) / tot, 1),
            "other_paths": round(100 * fam[d]["other"] / tot, 1),
            "model_list": round(100 * fam[d]["model_list"] / tot, 1)}
    n["vllm_litellm"] = {"requests": by_decoy["vllm"] + by_decoy["litellm"]}
    for d in ("vllm", "litellm"):
        c = per_decoy_src[d]; tot = sum(c.values())
        n["vllm_litellm"][d] = {"top1_pct": round(100 * c.most_common(1)[0][1] / tot, 1),
                                "top5_pct": round(100 * sum(x for _, x in c.most_common(5)) / tot, 1)}
    # the repeated one-word fact check
    top, top_n = max(((s, c["fact_check"]) for s, c in per_src_class.items()), key=lambda x: x[1])
    n["fact_check_top_source"] = {
        "fact_check_requests": top_n,
        "model_list_requests": per_src_fam[top]["model_list"],
        "client_family": next(cf for cf, ss in client.items() if top in ss)}
    n["echo_check_top_source"] = max(c["echo_check"] for c in per_src_class.values())
    n["keys_sent"] = dict(sorted(keys.items()))
    n["key_sources"] = {k: len(v) for k, v in sorted(key_src.items())}
    n["mcp_methods"] = dict(sorted(mcpm.items(), key=lambda x: (-x[1], x[0])))
    n["mcp_sources_by_decoy"] = {d: len(v) for d, v in sorted(mcp_src_by_decoy.items())}
    n["sources_by_client_family"] = dict(sorted(((k, len(v)) for k, v in client.items()), key=lambda x: (-x[1], x[0])))
    n["openwebui_logins"] = {"requests": logins, "sources": len(login_src)}
    return n


BARS = [
    ("Made MCP-style requests", "mcp"),
    ("Listed models or checked version/health", "recon"),
    ("Hunted secret files (.env, .git, cloud keys)", "secrets"),
    ("Sent a prompt", "prompt"),
    ("Sent a test prompt", "test"),
    ("Sent LiteLLM's placeholder key", "litellm_key"),
    ("Asked for an MCP tool list", "mcp_tools_list"),
    ("Sent a prompt that was not a test", "nontest"),
    ("Tried to call an MCP tool", "mcp_tools_call"),
]


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chart(n):
    vals = [(lab, n["sources_by_behaviour"].get(k, 0)) for lab, k in BARS]
    W, left, right, top, row, bar = 760, 300, 70, 78, 34, 18
    H = top + row * len(vals) + 46
    scale = (W - left - right) / max(v for _, v in vals)
    title = f'What {n["sources"]:,} sources did on six fake AI servers'
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">',
         '<style>.bg{fill:#ffffff}.t1{fill:#191919}.t2{fill:#666666}.bar{fill:#257de0}.ax{stroke:#d9d9d9}'
         '@media (prefers-color-scheme:dark){.bg{fill:#191919}.t1{fill:#efefef}.t2{fill:#9c9c9c}.bar{fill:#338ced}.ax{stroke:#3a3a3a}}</style>',
         f'<title id="t">{title}</title>',
         f'<desc id="d">Unique sources per behaviour, {n["days"][0]} to {n["days"][1]}. A source can appear in several bars.</desc>',
         f'<rect class="bg" width="{W}" height="{H}"/>',
         f'<text class="t1" x="20" y="30" font-size="18" font-weight="600">{title}</text>',
         f'<text class="t2" x="20" y="52" font-size="13">Unique sources per behaviour. A source can count in several rows. One server, one IP, {n["days"][0]} to {n["days"][1]}.</text>',
         f'<line class="ax" x1="{left}" y1="{top - 8}" x2="{left}" y2="{top + row * len(vals) - 8}" stroke-width="1"/>']
    for i, (lab, v) in enumerate(vals):
        y = top + i * row
        w = max(v * scale, 8)
        o.append(f'<g><title>{esc(lab)}: {v:,} sources</title>'
                 f'<text class="t1" x="{left - 10}" y="{y + 13}" font-size="13" text-anchor="end">{esc(lab)}</text>'
                 f'<path class="bar" d="M{left},{y} h{w - 4:.1f} a4,4 0 0 1 4,4 v{bar - 8} a4,4 0 0 1 -4,4 h-{w - 4:.1f} z"/>'
                 f'<text class="t1" x="{left + w + 8:.1f}" y="{y + 13}" font-size="13" font-weight="600">{v:,}</text></g>')
    o.append(f'<text class="t2" x="20" y="{H - 16}" font-size="12">Data and code: investigations/open-ai-server (python3 reproduce.py). Cooper Station.</text>')
    o.append('</svg>')
    return "\n".join(o) + "\n"


def main():
    n = compute(load("requests_by_day.csv.gz"), load("sources.csv.gz"))
    nums, svg = json.dumps(n, indent=2, sort_keys=True) + "\n", chart(n)
    print(nums)
    if "--check" in sys.argv:
        bad = [f for f, new in (("numbers.json", nums), ("chart.svg", svg))
               if not (HERE / f).exists() or (HERE / f).read_text() != new]
        if bad:
            sys.exit("CHECK FAILED: differs from a fresh build: " + ", ".join(bad))
        print("CHECK OK: numbers.json and chart.svg match the data", file=sys.stderr)
        return
    (HERE / "numbers.json").write_text(nums)
    (HERE / "chart.svg").write_text(svg)


if __name__ == "__main__":
    main()
