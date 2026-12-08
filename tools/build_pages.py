#!/usr/bin/env python3
"""Build the Markdown pages and llms.txt from data/radar.jsonl and sensors/daily/*.md.
Plain Markdown so people and AI agents can read it. Run after any data change, then redact_check.py."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/beartester34/cooper-station/blob/main"
TOPICS = {
    "ollama-llmjacking": ("Exposed Ollama and LLMjacking", "Stolen or open model servers: who finds them and what they do with them."),
    "mcp": ("MCP security", "Model Context Protocol servers exposed on the internet, malicious servers, scanning."),
    "flowise-langflow": ("Flowise and Langflow", "Attacks on low-code AI app builders."),
    "docker-api": ("Docker API", "Open Docker Engine APIs and what attackers deploy through them."),
    "honeypots": ("Honeypots and datasets", "Honeypot studies and open datasets on attacks against AI services."),
    "ai-infra": ("AI infrastructure", "vLLM, LiteLLM, Open WebUI and other AI serving stacks."),
}
DISCLOSURE = "Context.dev provides my API credits through its ambassador program."

def load():
    rows = [json.loads(l) for l in (ROOT / "data" / "radar.jsonl").read_text().splitlines() if l.strip()]
    return sorted(rows, key=lambda r: r.get("published", ""), reverse=True)

def entry(r):
    return (f"### [{r['title']}]({r['url']})\n"
            f"**{r['source']}** · {r['authors']} · {r['published']}\n\n"
            f"**Key number:** {r['key_number']}\n\n{r['summary']}\n")

def main():
    rows = load()
    by = defaultdict(list)
    for r in rows: by[r["topic"]].append(r)
    tdir = ROOT / "radar" / "topics"; tdir.mkdir(parents=True, exist_ok=True)
    for slug, (name, blurb) in TOPICS.items():
        items = by.get(slug, [])
        body = [f"# {name}\n", f"{blurb}\n", f"{len(items)} item(s), newest first. Summaries are ours; follow the link for the original work.\n"]
        body += [entry(r) for r in items] or ["_Nothing yet._\n"]
        (tdir / f"{slug}.md").write_text("\n".join(body))
    idx = ["# Radar\n", "Public research on attacks against AI tools, collected with Context.dev and summarised in our own words. Every item links to the original and credits its authors.\n", "## Topics\n"]
    idx += [f"- [{n}](topics/{s}.md): {len(by.get(s, []))} item(s)" for s, (n, _) in TOPICS.items()]
    idx += ["\n## Latest\n"] + [f"- {r['published']} · [{r['title']}]({r['url']}) ({r['source']}) · {r['key_number']}" for r in rows[:20]]
    (ROOT / "radar" / "README.md").write_text("\n".join(idx) + "\n")
    days = sorted((ROOT / "sensors" / "daily").glob("*.md"), reverse=True)
    llms = ["# Cooper Station", "",
            "> Original investigations, a public research radar and honeypot sensor notes on attacks against AI tools (exposed Ollama/LLMjacking, MCP servers, Flowise/Langflow, Docker API). By Sunny Raghvendra Singh, independent blue-team researcher, Dehradun, India.", "",
            "## Investigations",
            f"- [What strangers do when they find an open AI server]({REPO}/investigations/open-ai-server/README.md): 112,381 requests to six fake AI services (Ollama, vLLM, LiteLLM, LM Studio, Open WebUI, MCP), 31 Oct to 7 Dec 2026; data, method, limits, a defender check and a one-command reproduction",
            "",
            "## Radar", f"- [Radar index]({REPO}/radar/README.md): all items, newest first"]
    llms += [f"- [{n}]({REPO}/radar/topics/{s}.md): {b}" for s, (n, b) in TOPICS.items()]
    llms += ["", "## Sensors", f"- [About the sensors]({REPO}/sensors/README.md): what the honeypot runs and how posts are made"]
    llms += [f"- [{d.stem}]({REPO}/sensors/daily/{d.name})" for d in days[:30]]
    llms += ["", "## Data", "- [Bear Builds Honeynet dataset on Zenodo](https://doi.org/10.5281/zenodo.24705488): 372 days, CC BY 4.0",
             "- [Honeypot repo](https://github.com/beartester34/bearbuilds-honeynet)", "", "## Optional",
             f"- [Radar data as JSON lines]({REPO}/data/radar.jsonl)", "", DISCLOSURE]
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n")
    print(f"built: {len(rows)} radar items, {len(days)} sensor posts")

if __name__ == "__main__":
    main()
