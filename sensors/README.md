# Sensors

Short posts from our own honeypot: a single internet-facing server running fake services, including AI and developer tools (Ollama, Flowise, MCP, Docker API, n8n, Open WebUI, LiteLLM) since late October 2026.

## What a post contains

- The most interesting thing that happened, in plain words.
- Counts: requests per fake service, the most-hit paths, anything seen for the first time.
- Links to related work in the [Radar](../radar/README.md).

## What a post never contains

- Source IP addresses, or anything that identifies the honeypot itself.
- Raw requests that would let someone fingerprint the traps.

Posts go out at most weekly, plus a short note when something new shows up, always some days after the events they describe. Every post passes [`tools/redact_check.py`](../tools/redact_check.py) before it's published.

## Full data

The raw, research-grade data is released in batches on Zenodo: [Bear Builds Honeynet](https://doi.org/10.5281/zenodo.24705488) (CC BY 4.0).
