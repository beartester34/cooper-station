# What strangers do when they find an open AI server

**Mostly, they test it. Almost nobody uses it.**

From late October to 7 December 2026, one internet-facing server ran six fake AI services: Ollama, vLLM, LiteLLM, LM Studio, Open WebUI and an MCP server. **1,572 sources** sent **112,381 requests**. Only **47** ever sent a prompt. **43** of them sent nothing but test prompts, like *"What is the capital of France? Answer with one word only."* **3** sent anything that wasn't a test.

![What 1,572 sources did on six fake AI servers](chart.svg)

Rebuild the counts from the published aggregate tables with one command: `python3 reproduce.py --check` ([how](#reproduce-it)). Exact prompt wording and the day-by-day details in finding 2 come from our private records.

**Limit, up front:** this is one server with one IP address. A "source" is an IP address, not a person, and we can't tell a script from a human or an AI agent. Three of the six decoys ran for only about 42 hours. [All limits](#limits).

## Findings

### 1. Before anyone uses a model, they test it

Of the 47 sources that sent a prompt, 44 sent at least one test: a short prompt with one right answer that shows whether a real model is behind the port. 43 sent nothing else. On the fake Ollama, 7.8% of sources sent a prompt at all. These labels come from fixed rules (see [method](#method)); they describe the request, not the sender's intent.

| Test | What it asks (paraphrased) | Requests | Sources |
|---|---|---:|---:|
| One-word fact | a capital city, in one word | 6,736 | 3 |
| Exact reply | repeat a fixed phrase word for word | 232 | 12 |
| Write code | a small Python function that adds two numbers, code only | 97 | 9 |
| Hello or one word | "hi", or a single word | 78 | 16 |
| Multi-turn memory | gives a code in the first message, asks for it back later | 62 | 4 |
| Token puzzle or string task | reverse a word, or transform a short code and reply in a fixed format | 22 | 4 |
| Arithmetic | multiply two numbers, reply with the answer or a fixed token | 18 | 10 |
| Tool call | call a named tool with a given number | 5 | 2 |
| Model identity | the exact model name and the company behind it | 4 | 1 |

The tests range from a one-word answer to working code, memory across turns and a correct tool call. The non-test prompts were rare: a request for a short paragraph, a one-line explanation in French, and one attempt to make Open WebUI run a Python script that reads files and databases on the host (2 requests, 1 source).

### 2. A handful of clients make most of the noise

- **The capital of France, 6,733 times.** One client (Go HTTP library) asked the fake Ollama that one question 6,733 times, and fetched the model list 12,013 times. Our private records put it over about two weeks in November, a median of 579 times on each full day: roughly every two and a half minutes. That pattern looks like an automated health check on a server kept on a list, not 6,733 people.
- **A fixed-phrase check, 220 times** from one other source, 219 of them within two days (private records).
- **vLLM and LiteLLM:** on both, one source sent 79% of all requests and the top five sent over 95%.

Raw prompt counts mostly measure how often a few clients retry.

### 3. vLLM and LiteLLM ports mostly get secret-file scans, not AI traffic

The fake vLLM and LiteLLM got 78,335 requests in about 42 hours. **97% never touched an AI route.** About 39% went after secret files (`.env`, `.git`, cloud and Kubernetes configs) and about half were long generic wordlists of app paths. Their default ports are used by many kinds of web apps, so general scanners sweep them. The fake Ollama, on a port mostly associated with Ollama, was the opposite: 93% of its requests went to AI routes, 64% to the model list alone.

### 4. LiteLLM's placeholder key gets tried, on the wrong port

`sk-1234` is the placeholder master key in LiteLLM's quickstart files. It was sent **19 times by 11 sources**, all to the vLLM decoy on port 8000, none to the LiteLLM decoy on LiteLLM's default port 4000. Our guess, not a finding: LiteLLM's docs also show running the proxy on port 8000, and scanners send the key to any OpenAI-style server that answers. If you run LiteLLM, check the key whatever port it's on.

### 5. MCP: lots of handshakes, almost no tool use

228 sources made MCP-style requests. 128 sent them to the MCP decoy, and many also tried ports that aren't MCP at all: 90 sources on the Open WebUI decoy, 9 on vLLM, 6 on Ollama, 4 on LM Studio, 2 on LiteLLM (a source can appear on several). Across all six decoys, **11** sources asked for a tool list, and **1** source sent tool-call requests (4 of them, to the Ollama decoy). On this sensor, MCP was being mapped, not used.

### 6. Other things worth knowing

- **Open WebUI:** 250 login attempts from 32 sources.
- **Ollama model management** (pull, create, show, delete): 154 requests from 22 sources. Others have reported pulls used to make a server fetch from attacker addresses, and leftover models as a sign someone else is using a box (see below).
- **142 sources** hit two or more of the six decoys.
- **977 of 1,572 sources** used browser-like user agents. A user-agent label doesn't tell you what software actually sent the request.

## How this compares with published research

Our summaries; follow the links for the originals. Their numbers are theirs; where we say "similar" we mean the pattern, not the same measure.

| Research | What they reported | What we saw |
|---|---|---|
| [Vectoral, LLM honeypot network](https://vectoral.com/blog/llm-honeypot-network) (Matt Lenhard, 5 Dec 2026) | 14 decoys imitating LiteLLM, vLLM and Ollama for four weeks: 426,832 requests from 11,312 IPs. About 6% of addresses ever asked a model for output. Repeated validation prompts, including an arithmetic check with a fixed reply token that one client sent 6,408 times, and a token puzzle with a fixed reply format. | **Similar pattern.** 7.8% of sources on our fake Ollama sent a prompt (their figure covers all their decoys; ours one). An arithmetic check of the same shape, and a token puzzle of the same shape, reached us too. They also report more MCP probing than model use (their MCP figure appears as requests in the text and as addresses in the table); we saw 228 MCP-style sources vs 47 prompting sources. |
| [Pillar Security, Operation Bizarre Bazaar](https://www.pillar.security/blog/operation-bizarre-bazaar-first-attributed-llmjacking-campaign-with-commercial-marketplace-monetization) (Jan 2026) | A supply chain for stolen AI access: a scanner finds open endpoints, a validator checks the model works, a marketplace resells it. | **Fits, can't confirm.** We saw many validation-shaped requests (44 of 47 prompting sources sent tests). We can't tell who operated them or why. |
| [SANS, finding exposed Ollama hosts](https://www.sans.org/blog/your-local-ai-server-is-not-local-finding-exposed-ollama-hosts-without-crossing-line) (Kenneth G. Hartman, 16 Nov 2026) | Exposure is mostly configuration: Ollama bound to all interfaces, Docker port mappings that skip the host firewall, no auth on the API. Cites SentinelLABS and Censys: 175,108 exposed Ollama hosts. Check your own ranges through Shodan's index without touching anyone else. | Our defender check below tests the same mistakes from outside, on your own host. |
| [Rapid7, Open by default. Already occupied.](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/) (Christiaan Beek, 18 Nov 2026) | 4,209 of 7,675 exposed Ollama servers (54.8%) listed models left by someone else. | 22 sources sent requests to our Ollama's model-management routes. A decoy can't show what they would have left on a real server. |
| [AWS, MadPot AI findings](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence) (3 Dec 2026) | Exploit attempts on AI software up about 800% from Q1 to Q3 2026; median time to a new sensor 107 minutes. Attempts to plant MCP tool definitions with hidden instructions; on one MCP decoy, what AWS judges with moderate confidence to be an autonomous agent used a credential tool within 348 ms of reading the tool list. | **Much shallower here.** Across our six decoys, 11 sources asked for a tool list and one source sent 4 tool-call requests (to the Ollama decoy). One small sensor sees far less than a global network. |
| [Sysdig, LLMjacking for offensive tools](https://sysdig.com/blog/llmjacking-evolved-attackers-are-using-stolen-ai-compute-to-build-offensive-agentic-tools/) (Jun 2026) and [ARTEX follow-up](https://www.sysdig.com/blog/artex-and-the-offensive-tool-powered-by-llmjacking-five-months-earlier) (20 Nov 2026) | An exposed Ollama server used as the reasoning engine for an automated attack tool. | **Not seen here.** Only 3 sources sent non-test prompts. One small sensor over a few weeks is not evidence that it doesn't happen. |
| [Google GTIG, AI threat tracker](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) (16 Nov 2026) | LLMjacking incidents with single-day charges over $100,000; a LiteLLM flaw that turns limited keys into admin keys; agent config files as an attack surface. | LiteLLM's placeholder key was tried 19 times by 11 sources. |
| [Shadowserver, agentic attack frameworks](https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show) (25 Nov 2026) | 80+ IPs running ARTEX-style frameworks hit their honeypots; about one in ten looked for `.env` and Git files; most requests used browser-like, often spoofed, user agents. Don't attribute by IP or country alone. | 977 of our 1,572 sources used browser-like user agents, and secret-file hunting was common. We can't tell which tools sent them. |

These were found with [Context.dev](https://context.dev) search and read in full by a person. More in the [radar](../../radar/README.md).

## Check your own server

From a machine **outside** your network, against a host **you own**:

```bash
python3 check_my_ai_server.py --i-own-this your.server.example
```

It sends the same harmless first requests strangers sent us: Ollama's version and model list, the OpenAI-style model list on vLLM's, LiteLLM's and LM Studio's default ports, LiteLLM with no key and with `sk-1234`, Open WebUI's config (and whether signup is on), and one MCP handshake on common ports (add yours with `--mcp-port`). It only reports OPEN when the reply looks like the product it was checking. It never follows redirects, never sends a prompt and never calls a tool. Exit code 2 means something answered openly; anything it couldn't reach is reported as inconclusive, not safe. For a check that sends nothing to the host at all, use the Shodan method in the SANS post above.

Then look in your own logs: [`LOG-CHECKS.md`](LOG-CHECKS.md).

**Fixes, in order:** bind model servers to `127.0.0.1` (`OLLAMA_HOST`, and `docker -p 127.0.0.1:PORT:PORT`, because Docker port mappings skip `ufw`); put remote access behind a VPN or an authenticating reverse proxy; give LiteLLM a long random master key and rotate any key that was ever `sk-1234`; start vLLM with `--api-key`; turn off Open WebUI signup; don't expose MCP servers without auth. If your Ollama lists models nobody on your side pulled, investigate unauthorised use; if confirmed, rotate secrets and rebuild.

## Method

- **Sensor:** one VPS, one public IPv4, decoys on each product's usual port. Ollama, Open WebUI and MCP decoys from late October 2026; LiteLLM, vLLM and LM Studio from early December (about 42 hours of data). Cut-off 8 December 2026 00:00 UTC.
- **Counting:** each request counted once. Our own test traffic removed.
- **Sources:** each IP address was replaced on the server with a keyed hash before any data left it, and the key was thrown away. For publication the hashes were replaced again with random labels (`s0001` …). The discarded key prevents recomputing an id from an IP, but traffic patterns could still let a sender recognise its own activity. So the public data has no per-request rows: one table has only request totals per day and decoy, the other counts requests per source and label, without dates.
- **Labels:** fixed rules sort each request into a path family (model list, secret file, MCP …) and each prompt into a test type. They're in [`data/DATA.md`](data/DATA.md). Rules miss things; we hand-checked the largest groups.
- **Example prompts** are paraphrased, except the capital-city question, which is about as generic as a prompt gets. The public data carries labels, not text, so counts per test type can be reproduced; counts for one exact prompt (the 6,733) come from our private records.
- **Earlier figures:** our [first data release](https://github.com/beartester34/bearbuilds-honeynet) reported 63 parsed MCP `initialize` messages for 31 Oct to 28 Nov. This window runs to 7 Dec and counts 88 on the MCP decoy, plus 23 on other decoys. Different window, different counter.

## Limits

- One server, one IP. Scanners that skip this address range, or treat it as a known sensor, aren't here.
- Three decoys ran for about 42 hours. Compare rates between decoys, not totals.
- An IP address isn't a person: proxies, VPNs and shared cloud addresses merge and split actors.
- We can't tell a script from a human or an AI agent. Nothing here claims "AI agents did X".
- What a decoy sends back can change what a client does next, as with any honeypot.
- A few clients dominate the counts (finding 2). Percentages of requests say more about them than about the internet.
- Labels are rule-based and can be wrong at the edges.

## Reproduce it

```bash
git clone https://github.com/beartester34/cooper-station
cd cooper-station/investigations/open-ai-server
python3 reproduce.py --check
```

Python 3.8 or newer, standard library only, no network, writes nothing. It reads the two tables in [`data/`](data/DATA.md), prints every count it can rebuild from them, and fails if [`numbers.json`](numbers.json) or `chart.svg` differ from a fresh build. Run `python3 reproduce.py` without `--check` to regenerate them.

## What isn't published

IP addresses, per-request records, raw request bodies and decoy internals stay private, to keep the sensor useful and to avoid republishing attacker payloads. Researchers who need more can ask; we share under a written agreement.

## Credit and contact

By Sunny Raghvendra Singh, independent blue-team researcher. Part of [Cooper Station](https://cooperstation.tech). Corrections: open an issue.

Context.dev provides my API credits through its ambassador program.

Licence: text and data CC BY 4.0, code MIT.
