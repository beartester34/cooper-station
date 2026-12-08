# Cooper Station

**What attackers actually do to AI tools, measured and explained.**

## Flagship: what strangers do when they find an open AI server

We ran six fake AI services on one internet-facing server (Ollama, vLLM, LiteLLM, LM Studio, Open WebUI, MCP). **1,572 sources** sent **112,381 requests**. Only **47** ever sent a prompt, and **43** of those sent nothing but tests, like *"What is the capital of France? Answer with one word only."* One client asked that question 6,733 times in about two weeks.

![What 1,572 sources did on six fake AI servers](investigations/open-ai-server/chart.svg)

```bash
cd investigations/open-ai-server && python3 reproduce.py --check   # rebuild the counts from the published tables
python3 check_my_ai_server.py --i-own-this your.server.example     # is YOUR server open?
```

One server and one IP, so read it as one view of the internet, not a census. **[Read the investigation →](investigations/open-ai-server/README.md)**

## Also here

- **[Radar](radar/README.md)**: published research on attacks against AI tools (exposed Ollama and LLMjacking, MCP servers, Flowise and Langflow, the Docker API), each summarised in a few lines with its key number and a link to the original.
- **[Sensors](sensors/README.md)**: notes from our own honeypot when it sees something new.

| Topic | What's in it |
|---|---|
| [Exposed Ollama and LLMjacking](radar/topics/ollama-llmjacking.md) | Who finds open model servers and what they use them for |
| [MCP security](radar/topics/mcp.md) | Internet-facing MCP servers, malicious servers, scanning |
| [Flowise and Langflow](radar/topics/flowise-langflow.md) | Attacks on low-code AI app builders |
| [Docker API](radar/topics/docker-api.md) | What gets deployed through open Docker APIs |
| [Honeypots and datasets](radar/topics/honeypots.md) | Honeypot studies and open datasets |
| [AI infrastructure](radar/topics/ai-infra.md) | vLLM, LiteLLM, Open WebUI and friends |

## Our own data

- **This investigation:** [`investigations/open-ai-server/data`](investigations/open-ai-server/data/DATA.md), aggregate request counts (per day, and per source without dates), no IP addresses. CC BY 4.0.
- **Earlier dataset:** [Bear Builds Honeynet on Zenodo](https://doi.org/10.5281/zenodo.24705488): 372 days of traffic to one internet-facing server, 9.8M events. CC BY 4.0.
- **Earlier write-up:** [Flowise x-request-from header sprayed without a session](https://github.com/beartester34/bearbuilds-honeynet/blob/main/docs/articles/flowise-x-request-from.md).

## How it's made

- Research for the Radar is found with [Context.dev](https://context.dev) web search, then read and summarised by a person. We link the original and credit the authors; we don't copy their text. Data: [`data/radar.jsonl`](data/radar.jsonl).
- Honeypot data is published as counts, without IP addresses or host details. An automated check ([`tools/redact_check.py`](tools/redact_check.py)) catches common IP and secret formats; every release also gets a manual privacy review.
- Plain Markdown everywhere, plus an [`llms.txt`](llms.txt).

## Corrections and missing research

Open an issue. Authors: if we got your work wrong, tell us and we'll fix it the same day.

## About

Built by Sunny Raghvendra Singh, an independent blue-team researcher in Dehradun, India. Part of [Cooper Station](https://cooperstation.tech).

Context.dev provides my API credits through its ambassador program.

Licence: text and data CC BY 4.0; code MIT.
