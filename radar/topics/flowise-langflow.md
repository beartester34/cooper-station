# Flowise and Langflow

Attacks on low-code AI app builders.

1 item(s), newest first. Summaries are ours; follow the link for the original work.

### [Flowise x-request-from header sprayed without a session](https://github.com/beartester34/bearbuilds-honeynet/blob/main/docs/articles/flowise-x-request-from.md)
**Bear Builds Honeynet (ours)** · Sunny Raghvendra Singh · 2026-12-07

**Key number:** 387 requests from 146 IPs, none with the session cookie the bypass needs

Our login-protected fake Flowise saw steady attempts at the CVE-2026-30820 header trick against credential, variable and API-key endpoints, all failing for lack of a session. Includes the request fingerprint and a log-only nginx rule.
