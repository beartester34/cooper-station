#!/usr/bin/env python3
"""Radar collector: find new public research on AI-tool attacks with Context.dev Web Search.

Writes candidates only (data/candidates.jsonl, one JSON line per new URL, appended as it goes).
Each candidate is then read and summarised in our own words into data/radar.jsonl.
Nothing here copies article text into the repo.

Key: CONTEXT_DEV_API_KEY env var, or ~/.config/contextdev/api-key. Never printed.
Usage: python3 tools/radar_collect.py [--freshness last_week|last_month|last_year] [--per-query 15]
"""
import argparse, json, os, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAND = ROOT / "data" / "candidates.jsonl"
RADAR = ROOT / "data" / "radar.jsonl"
API = "https://api.context.dev/v1/web/search"

QUERIES = {
    "ollama-llmjacking": ["exposed Ollama servers attackers research", "LLMjacking campaign honeypot",
                          "stolen LLM inference access threat research"],
    "mcp": ["MCP server attacks in the wild research", "Model Context Protocol security exposed servers measurement",
            "malicious MCP server tool poisoning research"],
    "flowise-langflow": ["Flowise vulnerability exploitation honeypot", "Langflow CVE exploited in the wild"],
    "docker-api": ["exposed Docker API honeypot attack containers", "Docker API 2375 cryptojacking campaign"],
    "honeypots": ["LLM honeypot study attacks", "honeypot dataset AI services attacks"],
    "ai-infra": ["vLLM LiteLLM Open WebUI vulnerability exploited", "AI infrastructure attacks threat report"],
}
EXCLUDE = ["x.com", "twitter.com", "facebook.com", "linkedin.com", "instagram.com", "youtube.com",
           "pinterest.com", "quora.com"]

def key():
    k = os.environ.get("CONTEXT_DEV_API_KEY")
    if not k:
        p = Path.home() / ".config" / "contextdev" / "api-key"
        k = p.read_text().strip() if p.exists() else ""
    if not k:
        sys.exit("No Context.dev API key (CONTEXT_DEV_API_KEY or ~/.config/contextdev/api-key)")
    return k

def search(k, q, n, fresh):
    body = {"query": q, "numResults": n, "freshness": fresh, "excludeDomains": EXCLUDE}
    req = urllib.request.Request(API, data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + k, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read())

def seen_urls():
    s = set()
    for f in (CAND, RADAR):
        if f.exists():
            for line in f.read_text().splitlines():
                try: s.add(json.loads(line)["url"].rstrip("/"))
                except Exception: pass
    return s

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--freshness", default="last_week")
    ap.add_argument("--per-query", type=int, default=15)
    a = ap.parse_args()
    k, seen, new = key(), seen_urls(), 0
    CAND.parent.mkdir(exist_ok=True)
    for topic, qs in QUERIES.items():
        for q in qs:
            try:
                res = search(k, q, a.per_query, a.freshness)
            except Exception as e:
                print(f"query failed: {q!r}: {e}", file=sys.stderr); time.sleep(3); continue
            for r in res.get("results", []):
                url = (r.get("url") or "").rstrip("/")
                if not url or url in seen: continue
                seen.add(url); new += 1
                rec = {"url": url, "title": r.get("title"), "description": r.get("description"),
                       "published": r.get("publishedDate") or r.get("date"), "topic_guess": topic,
                       "query": q, "found": datetime.now(timezone.utc).strftime("%Y-%m-%d")}
                with CAND.open("a") as f: f.write(json.dumps(rec) + "\n")
            time.sleep(2)
    print(f"new candidates: {new} -> {CAND.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
