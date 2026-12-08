# Exposed Ollama and LLMjacking

Stolen or open model servers: who finds them and what they do with them.

8 item(s), newest first. Summaries are ours; follow the link for the original work.

### [Open by Default, Already Occupied: exposed self-hosted model servers](https://labs.cloudsecurityalliance.org/research/csa-research-note-exposed-ollama-third-party-occupation-2026/)
**Cloud Security Alliance AI Safety Initiative** · CSA · 2026-11-30

**Key number:** research note built on Rapid7's 54.8% figure

Turns recent occupation and LLMjacking findings into guidance: treat an exposed Ollama server with callback pulls or marker models as compromised, rotate secrets and rebuild rather than just fixing the bind address.

### [Open by default. Already occupied.](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/)
**Rapid7** · Christiaan Beek · 2026-11-18

**Key number:** 4,209 of 7,675 exposed Ollama servers (54.8%) showed models left by someone else

One read-only request per host to Ollama's model list was enough to show most exposed servers are already being used by strangers. Model names give it away: pulls from raw IPs and free tunnels, uncensored models, and names that embed the host's own IP. About 79% also listed cloud models that can bill a signed-in owner. The author removed 429 likely honeypots before counting.

### [Your local AI server is not local: finding exposed Ollama hosts without crossing the line](https://www.sans.org/blog/your-local-ai-server-is-not-local-finding-exposed-ollama-hosts-without-crossing-line)
**SANS Institute** · Kenneth G. Hartman · 2026-11-16

**Key number:** 175,108 exposed Ollama hosts in the SentinelLABS and Censys study it cites

Explains why Ollama ends up public (binding to all interfaces, Docker port mappings that skip the host firewall, no API auth) and how to check your own address space through Shodan's index without sending packets to anyone. Fixes: loopback binding, VPN or authenticating proxy, cloud-level rules.

### [LLMjacking evolved: attackers are using stolen AI compute to build offensive agentic tools](https://sysdig.com/blog/llmjacking-evolved-attackers-are-using-stolen-ai-compute-to-build-offensive-agentic-tools/)
**Sysdig Threat Research Team** · Michael Clark · 2026-06-17

**Key number:** observed 12 June 2026

An attacker wired a misconfigured Ollama server into a multi-stage automated attack tool as its reasoning engine, not to chat or resell access. It marks stolen inference moving from a cost problem to a capability for attackers.

### [How attackers are gaining access to LLM inference](https://intezer.com/blog/how-attackers-access-llm-inference)
**Intezer (with Kodem Security)** · Nicole Fishbein, Eran Segal · 2026-06-03

**Key number:** about 4,500 hosts scanned across eleven inference platforms

Maps the ways attackers reach other people's model servers: exposed Ollama, LocalAI and vLLM endpoints, and leaked provider keys. On LocalAI the model list already showed names loaded by an automated campaign. Leaked keys were validated with list-only calls, no prompts sent.

### [12,000 Ollama instances exposed: when 'local-first' meets the real world](https://blog.leakix.net/2026/02/ollama-exposed/)
**LeakIX** · Valentin Lobstein · 2026-02-23

**Key number:** 12,269 Ollama instances reachable with no authentication

Counts internet-exposed Ollama servers by country and hosting network (AWS, Hetzner, OVH, Contabo lead) and finds about 1,000 still running vulnerable versions.

### [Operation Bizarre Bazaar: first attributed LLMjacking campaign with commercial marketplace monetization](https://www.pillar.security/blog/operation-bizarre-bazaar-first-attributed-llmjacking-campaign-with-commercial-marketplace-monetization)
**Pillar Security** · Eilon Cohen, Ariel Fogel · 2026-01-28

**Key number:** 35,000+ honeypot sessions in about 40 days

Honeypots exposed a full supply chain for stolen AI access: a scanner that finds open endpoints, a validator that tests whether the model works, and a marketplace reselling the access. A separate campaign probed MCP endpoints, which the authors read as groundwork for moving into internal systems.

### [Threat actors actively targeting LLMs](https://www.greynoise.io/blog/threat-actors-actively-targeting-llms)
**GreyNoise** · GreyNoise research · 2026-01

**Key number:** 91,403 attack sessions on an Ollama honeypot, Oct 2025 - Jan 2026

Two distinct campaigns hit the Ollama honeypot. One abused model pulls to make the server call out to attacker-chosen addresses (SSRF, confirmed with out-of-band callbacks). The other mass-probed LLM endpoints, apparently building lists of misconfigured proxies and compatible APIs to abuse later.
