# Radar

Public research on attacks against AI tools, collected with Context.dev and summarised in our own words. Every item links to the original and credits its authors.

## Topics

- [Exposed Ollama and LLMjacking](topics/ollama-llmjacking.md): 8 item(s)
- [MCP security](topics/mcp.md): 2 item(s)
- [Flowise and Langflow](topics/flowise-langflow.md): 1 item(s)
- [Docker API](topics/docker-api.md): 2 item(s)
- [Honeypots and datasets](topics/honeypots.md): 6 item(s)
- [AI infrastructure](topics/ai-infra.md): 1 item(s)

## Latest

- 2026-12-07 · [Flowise x-request-from header sprayed without a session](https://github.com/beartester34/bearbuilds-honeynet/blob/main/docs/articles/flowise-x-request-from.md) (Bear Builds Honeynet (ours)) · 387 requests from 146 IPs, none with the session cookie the bypass needs
- 2026-12-05 · [What we learned running an LLM honeypot network](https://vectoral.com/blog/llm-honeypot-network) (Vectoral) · 426,832 requests from 11,312 IPs in four weeks; about 6% of addresses asked a model for output
- 2026-12-03 · [AWS MadPot: AI systems are the fastest-growing attack target](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence) (AWS) · exploit attempts on AI software up about 800% from Q1 to Q3 2026; median 107 minutes to a new sensor
- 2026-11-30 · [Open by Default, Already Occupied: exposed self-hosted model servers](https://labs.cloudsecurityalliance.org/research/csa-research-note-exposed-ollama-third-party-occupation-2026/) (Cloud Security Alliance AI Safety Initiative) · research note built on Rapid7's 54.8% figure
- 2026-11-25 · [Agentic AI attack frameworks in the wild: what our scans and honeypots show](https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show) (Shadowserver) · about 4,200 exposed ARTEX-style framework instances on 23 Nov; 10,000+ honeypot events from 80+ IPs
- 2026-11-19 · [Tales of an Ollama Honeypot (Part 7): LLMjacking to fuel autonomous offensive operations with Xalgorix](https://posts.inthecyber.com/tales-of-an-ollama-honeypot-part-7-llmjacking-to-fuel-autonomous-offensive-operations-with-190dee95379d) (InTheCyber) · seventh part of a running Ollama honeypot series (since March 2026)
- 2026-11-18 · [Open by default. Already occupied.](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/) (Rapid7) · 4,209 of 7,675 exposed Ollama servers (54.8%) showed models left by someone else
- 2026-11-16 · [MAVHoney-D46: a 46-day multi-sensor dataset of internet traffic to a low-interaction MAVLink honeypot](https://zenodo.org/records/24287584) (Zenodo (PES University)) · 33,207 sessions on TCP 5760 from three sensors (two in India)
- 2026-11-16 · [Your local AI server is not local: finding exposed Ollama hosts without crossing the line](https://www.sans.org/blog/your-local-ai-server-is-not-local-finding-exposed-ollama-hosts-without-crossing-line) (SANS Institute) · 175,108 exposed Ollama hosts in the SentinelLABS and Censys study it cites
- 2026-11-16 · [GTIG AI threat tracker: agentic threat activity crosses a significant threshold](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) (Google Threat Intelligence Group) · LLMjacking incidents with over $100,000 charged in a single day
- 2026-11-12 · [The Parasite That Ate Itself: tracking an OpenClaw AI agent in the wild](https://www.countercraftsec.com/blog/openclaw-malware-ai-agent-attack/) (CounterCraft) · one exposed Docker API to root on the host
- 2026-09 · [OllamaDrama: designing and deploying a honeypot to measure attacks on exposed LLM infrastructure](https://arxiv.org/abs/2609.29757) (arXiv (Technical University of Denmark)) · 290,887 interactions from 2,793 IPs over 84 days
- 2026-07-31 · [Exposed by Design: a dynamic security assessment of internet-facing MCP servers at scale](https://arxiv.org/abs/2608.00150) (arXiv) · about 640 confirmed active MCP servers; Censys estimated 21,000+ MCP-related endpoints
- 2026-06-17 · [LLMjacking evolved: attackers are using stolen AI compute to build offensive agentic tools](https://sysdig.com/blog/llmjacking-evolved-attackers-are-using-stolen-ai-compute-to-build-offensive-agentic-tools/) (Sysdig Threat Research Team) · observed 12 June 2026
- 2026-06-03 · [How attackers are gaining access to LLM inference](https://intezer.com/blog/how-attackers-access-llm-inference) (Intezer (with Kodem Security)) · about 4,500 hosts scanned across eleven inference platforms
- 2026-05-12 · [LLM raiders and how to repel them](https://www.kaspersky.com/blog/llmjacking-2026-private-ai-server-security/55768/) (Kaspersky blog) · 113,000+ requests in a month to a Raspberry Pi posing as an AI server
- 2026-03-26 · [What gets deployed via exposed Docker APIs](https://ellio.tech/en/blog/what-gets-deployed-on-exposed-docker-apis/) (ELLIO Threat Research Lab) · 1,000+ IPs a day scan for open Docker APIs; 20 operators actually created containers
- 2026-02-23 · [12,000 Ollama instances exposed: when 'local-first' meets the real world](https://blog.leakix.net/2026/02/ollama-exposed/) (LeakIX) · 12,269 Ollama instances reachable with no authentication
- 2026-01-28 · [Operation Bizarre Bazaar: first attributed LLMjacking campaign with commercial marketplace monetization](https://www.pillar.security/blog/operation-bizarre-bazaar-first-attributed-llmjacking-campaign-with-commercial-marketplace-monetization) (Pillar Security) · 35,000+ honeypot sessions in about 40 days
- 2026-01 · [Threat actors actively targeting LLMs](https://www.greynoise.io/blog/threat-actors-actively-targeting-llms) (GreyNoise) · 91,403 attack sessions on an Ollama honeypot, Oct 2025 - Jan 2026
