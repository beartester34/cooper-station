# Docker API

Open Docker Engine APIs and what attackers deploy through them.

2 item(s), newest first. Summaries are ours; follow the link for the original work.

### [The Parasite That Ate Itself: tracking an OpenClaw AI agent in the wild](https://www.countercraftsec.com/blog/openclaw-malware-ai-agent-attack/)
**CounterCraft** · Vicente Diaz · 2026-11-12

**Key number:** one exposed Docker API to root on the host

An attacker used an unauthenticated Docker API to start a container with the host mounted, escaped to the host and installed an AI agent framework as a service. The agent harvested planted cloud keys, hunted for more open Docker hosts and mined crypto, then ran scripts that destroyed its own tooling.

### [What gets deployed via exposed Docker APIs](https://ellio.tech/en/blog/what-gets-deployed-on-exposed-docker-apis/)
**ELLIO Threat Research Lab** · ELLIO · 2026-03-26

**Key number:** 1,000+ IPs a day scan for open Docker APIs; 20 operators actually created containers

Most scanners stop at a version check, but the ones that act usually start privileged containers with the host's root filesystem mounted. Payloads fall into seven money-making groups: droppers, proxies, botnets, miners, tunnels, backdoors and a defacement loop.
