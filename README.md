# Cooper Station

**What attackers actually do to AI tools, in one place.**

One client sent the same question to our fake Ollama server **6,733 times** between 6 and 18 November 2026: *"What is the capital of France? Answer with one word only."* It wasn't chatting. It was checking whether the server was a real model or a trap.

That's the kind of thing this repo tracks:

- **[Radar](radar/README.md)**: every useful public paper, company report and dataset on attacks against AI tools (exposed Ollama and LLMjacking, MCP servers, Flowise and Langflow, the Docker API), summarised in a few lines with the key number and a link to the original.
- **[Sensors](sensors/README.md)**: short posts from our own honeypot, which runs fake AI services on the open internet and records what comes in.

## Topics

| Topic | What's in it |
|---|---|
| [Exposed Ollama and LLMjacking](radar/topics/ollama-llmjacking.md) | Who finds open model servers and what they use them for |
| [MCP security](radar/topics/mcp.md) | Internet-facing MCP servers, malicious servers, scanning |
| [Flowise and Langflow](radar/topics/flowise-langflow.md) | Attacks on low-code AI app builders |
| [Docker API](radar/topics/docker-api.md) | What gets deployed through open Docker APIs |
| [Honeypots and datasets](radar/topics/honeypots.md) | Honeypot studies and open datasets |
| [AI infrastructure](radar/topics/ai-infra.md) | vLLM, LiteLLM, Open WebUI and friends |

## Our own data

- **Dataset:** [Bear Builds Honeynet on Zenodo](https://doi.org/10.5281/zenodo.24705488): 372 days of traffic to one internet-facing server, 9.8M events, 58k source IPs, with AI and developer-tool traps since late October 2026. CC BY 4.0.
- **Write-up:** [Flowise x-request-from header sprayed without a session](https://github.com/beartester34/bearbuilds-honeynet/blob/main/docs/articles/flowise-x-request-from.md).

## How it's made

- Radar items are found with [Context.dev](https://context.dev) web search, then read and summarised by a person. We never copy the original text: we link it and credit the authors. Data: [`data/radar.jsonl`](data/radar.jsonl).
- Sensor posts are built from our honeypot data with no IP addresses or host details, published 24-48 hours after the fact, as counts only. A check ([`tools/redact_check.py`](tools/redact_check.py)) blocks anything that looks like an IP, a private hostname or a secret.
- Everything is plain Markdown, and there's an [`llms.txt`](llms.txt) so AI assistants can read the whole thing.

## Missing something?

Open an issue with a link to the research. Authors: if we got your work wrong, tell us and we'll fix it the same day.

## About

Built by Sunny Raghvendra Singh, an independent blue-team researcher in Dehradun, India. Part of [Cooper Station](https://cooperstation.tech).

Context.dev provides my API credits through its ambassador program.

Licence: summaries and posts CC BY 4.0; code MIT.
