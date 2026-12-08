# Honeypots and datasets

Honeypot studies and open datasets on attacks against AI services.

6 item(s), newest first. Summaries are ours; follow the link for the original work.

### [What we learned running an LLM honeypot network](https://vectoral.com/blog/llm-honeypot-network)
**Vectoral** · Matt Lenhard · 2026-12-05

**Key number:** 426,832 requests from 11,312 IPs in four weeks; about 6% of addresses asked a model for output

Fourteen decoys posing as open LiteLLM, vLLM and Ollama servers drew their first hostile request within five hours. Three quarters of requests were inventory: model lists, versions, health. Clients that did prompt mostly ran validation tests, one of them thousands of times, before any real use. Compare with our own decoys in investigations/open-ai-server.

### [Agentic AI attack frameworks in the wild: what our scans and honeypots show](https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show)
**Shadowserver** · Shadowserver Foundation · 2026-11-25

**Key number:** about 4,200 exposed ARTEX-style framework instances on 23 Nov; 10,000+ honeypot events from 80+ IPs

Daily scans count exposed consoles of open-source attack frameworks; honeypots show the same tools relaying traffic, hunting .env and Git files and sending old exploits. Most requests carried browser-like, often spoofed user agents. The authors warn against attributing activity by IP or country.

### [Tales of an Ollama Honeypot (Part 7): LLMjacking to fuel autonomous offensive operations with Xalgorix](https://posts.inthecyber.com/tales-of-an-ollama-honeypot-part-7-llmjacking-to-fuel-autonomous-offensive-operations-with-190dee95379d)
**InTheCyber** · Marco Pedrinazzi · 2026-11-19

**Key number:** seventh part of a running Ollama honeypot series (since March 2026)

A stolen Ollama endpoint was used as the brain of Xalgorix, an open-source autonomous pentest framework, with missions naming real targets. The repeated requests match the framework's retry loop, which resends the conversation with stronger reminders when the model doesn't call a tool. Includes detection rules for the prompts. Earlier parts cover the GHOST and PhantomBlue jailbreaks.

### [MAVHoney-D46: a 46-day multi-sensor dataset of internet traffic to a low-interaction MAVLink honeypot](https://zenodo.org/records/24287584)
**Zenodo (PES University)** · Sapna Vikram Mewundi, Medaramitla Prajwal Chowdary, Prasad B. Honnavalli · 2026-11-16

**Key number:** 33,207 sessions on TCP 5760 from three sensors (two in India)

Open dataset from a honeypot posing as a drone control endpoint. Most sessions are plain scanners; a few hundred speak the drone protocol. Source IPs are masked. CC BY 4.0.

### [OllamaDrama: designing and deploying a honeypot to measure attacks on exposed LLM infrastructure](https://arxiv.org/abs/2609.29757)
**arXiv (Technical University of Denmark)** · Karina Elzer, Niklas Netterstrom Johansen, Emmanouil Vasilomanolakis · 2026-09

**Key number:** 290,887 interactions from 2,793 IPs over 84 days

A low/medium-interaction honeypot that fakes the Ollama API with no model behind it, deployed on cloud and university networks. Mostly discovery and model enumeration, but also real exploitation attempts against both the server and the model layer.

### [LLM raiders and how to repel them](https://www.kaspersky.com/blog/llmjacking-2026-private-ai-server-security/55768/)
**Kaspersky blog** · Stan Kaminsky · 2026-05-12

**Key number:** 113,000+ requests in a month to a Raspberry Pi posing as an AI server

Retells a community experiment: a cheap device faking Ollama, LM Studio and other AI servers was found within hours and then flooded. Most traffic tried to use the compute for free. By week three the scanner tool had added simple abstract questions to tell real models from honeypots giving canned answers.
