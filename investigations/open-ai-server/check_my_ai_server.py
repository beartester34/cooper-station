#!/usr/bin/env python3
"""Is my self-hosted AI server open to strangers? Run this from OUTSIDE your network, against a host you own.

It sends the same harmless first requests strangers sent to our decoys (model list, version, one MCP
handshake, LiteLLM's documented placeholder key) and reports which ones your server answered openly.
It never sends a prompt, never pulls or deletes a model, never calls a tool, never follows a redirect.

    python3 check_my_ai_server.py --i-own-this your.server.example
    python3 check_my_ai_server.py --i-own-this 203.0.113.10 --ports 11434,4000
    python3 check_my_ai_server.py --i-own-this your.server.example --mcp-port 9000

Results: OPEN (answered like the product, no login needed), refused (401/403), not-found, error,
redirect (not followed: test the target yourself), inconclusive (no answer: firewall, DNS, timeout...).
Only OPEN means exposed; everything except "refused" is inconclusive, not proof of safety.
Python 3.8+, standard library only. Only scan hosts you own or are authorised to test.
"""
import argparse, json, re, socket, sys, urllib.request, urllib.error

TIMEOUT = 5


def j(txt):
    try:
        return json.loads(txt)
    except ValueError:
        return None


def is_ollama_version(t):
    d = j(t)  # Ollama: {"version": "0.x.y"}, nothing else
    return isinstance(d, dict) and set(d) == {"version"} and re.fullmatch(r"\d+\.\d+\.\d+\S*", str(d["version"])) is not None


def is_ollama_tags(t):
    d = j(t)  # Ollama: {"models": [{"name", "model", "modified_at", "size", "digest", ...}]}
    if not (isinstance(d, dict) and isinstance(d.get("models"), list)): return False
    return all(isinstance(m, dict) and {"name", "digest"} <= set(m) for m in d["models"])


def is_openai_models(t):
    d = j(t)  # OpenAI-style: {"object": "list", "data": [{"id", "object": "model", ...}]}
    if not (isinstance(d, dict) and d.get("object") == "list" and isinstance(d.get("data"), list)): return False
    return all(isinstance(m, dict) and "id" in m and m.get("object", "model") == "model" for m in d["data"])


def is_webui_config(t):
    d = j(t)  # Open WebUI /api/config: {"status": true, "name": ..., "version": ..., "features": {...}}
    return isinstance(d, dict) and isinstance(d.get("features"), dict) and "name" in d and "version" in d


def is_mcp_init(t):
    for chunk in [t] + [ln[5:].strip() for ln in t.splitlines() if ln.startswith("data:")]:
        d = j(chunk)
        if isinstance(d, dict) and d.get("jsonrpc") == "2.0" and isinstance(d.get("result"), dict) \
                and ("serverInfo" in d["result"] or "protocolVersion" in d["result"]):
            return True
    return False


# (port, product, path, headers, validator, meaning when OPEN)
CHECKS = [
    (11434, "Ollama", "/api/version", {}, is_ollama_version, "Ollama API answers without login"),
    (11434, "Ollama", "/api/tags", {}, is_ollama_tags, "model list answered without login (model use was not tested)"),
    (8000, "vLLM / OpenAI-style", "/v1/models", {}, is_openai_models, "model list open: no API key enforced"),
    (8000, "OpenAI-style on 8000", "/v1/models", {"Authorization": "Bearer sk-1234"}, is_openai_models, "accepts LiteLLM's placeholder key sk-1234 (or no key at all)"),
    (4000, "LiteLLM", "/v1/models", {}, is_openai_models, "LiteLLM answers with NO key"),
    (4000, "LiteLLM", "/v1/models", {"Authorization": "Bearer sk-1234"}, is_openai_models, "LiteLLM accepts the placeholder master key sk-1234"),
    (1234, "LM Studio", "/v1/models", {}, is_openai_models, "LM Studio server reachable without a key"),
    (3000, "Open WebUI", "/api/config", {}, is_webui_config, "Open WebUI reachable from outside"),
    (8080, "Open WebUI", "/api/config", {}, is_webui_config, "Open WebUI reachable from outside"),
]
MCP_PORTS = [3000, 8000, 8080, 8811]
MCP_INIT = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                       "clientInfo": {"name": "cooper-station-selfcheck", "version": "1"}}}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # never follow: a redirect could point at a host you don't own


OPENER = urllib.request.build_opener(NoRedirect)


def req(host, port, path, method="GET", body=None, headers=None):
    url = f"http://{host}:{port}{path}"
    data = json.dumps(body).encode() if body is not None else None
    h = {"User-Agent": "cooper-station-selfcheck/1", "Accept": "application/json, text/event-stream"}
    if data is not None:
        h["Content-Type"] = "application/json"
    h.update(headers or {})
    r = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with OPENER.open(r, timeout=TIMEOUT) as resp:
            return resp.status, resp.read(4096).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except (urllib.error.URLError, socket.timeout, ConnectionError, OSError):
        return None, ""


def verdict(st, ok):
    if st is None: return "inconclusive"
    if st == 200: return "OPEN" if ok else "other-200"
    if st in (401, 403): return "refused"
    if st in (301, 302, 303, 307, 308): return "redirect"
    if st == 404: return "not-found"
    return "error"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("host")
    ap.add_argument("--i-own-this", action="store_true", help="confirm you own or are authorised to test this host")
    ap.add_argument("--ports", help="only check these ports, e.g. 11434,4000")
    ap.add_argument("--mcp-port", type=int, action="append", default=[], help="extra port to try an MCP handshake on")
    a = ap.parse_args()
    if not a.i_own_this:
        sys.exit("Refusing: add --i-own-this to confirm the host is yours. Do not scan other people's servers.")
    only = {int(p) for p in a.ports.split(",")} if a.ports else None
    mcp_ports = MCP_PORTS + a.mcp_port
    checks = [c for c in CHECKS if not only or c[0] in only]
    mports = [p for p in mcp_ports if not only or p in only or p in a.mcp_port]
    known = {c[0] for c in CHECKS} | set(mcp_ports)
    if only and only - known:
        sys.exit(f"No checks for port(s) {sorted(only - known)}. Known ports: {sorted(known)}; add MCP ports with --mcp-port.")
    print(f"Checking {a.host}. Run this from outside your own network.\n")
    opened = 0
    nokey_open = set()
    for port, product, path, hdr, valid, meaning in checks:
        st, txt = req(a.host, port, path, headers=hdr)
        v = verdict(st, st == 200 and valid(txt))
        if v == "OPEN" and not hdr:
            nokey_open.add(port)
        if v == "OPEN" and hdr and port in nokey_open:
            print(f"  {'open-anyway':<12} {port:<6} {product:<22} {path:<13} {'key sk-1234':<11} already open with no key, so key acceptance is unverified")
            continue
        note = meaning if v == "OPEN" else {"other-200": "answered 200, but not like this product", "redirect": "redirect not followed; test the target yourself",
                                           "inconclusive": "no answer (closed, filtered, DNS or timeout)"}.get(v, f"HTTP {st}")
        if v == "OPEN":
            opened += 1
            if product == "Open WebUI" and isinstance(j(txt), dict) and (j(txt).get("features") or {}).get("enable_signup"):
                note += " | SIGNUP IS ENABLED"
        print(f"  {v:<12} {port:<6} {product:<22} {path:<13} {'key sk-1234' if hdr else '':<11} {note}")
    for port in mports:
        st, txt = req(a.host, port, "/mcp", "POST", MCP_INIT)
        ok = st == 200 and is_mcp_init(txt)
        v = verdict(st, ok)
        if v == "OPEN":
            opened += 1
        note = "MCP handshake answered without auth (tool access was not tested)" if v == "OPEN" else ("no answer" if st is None else f"HTTP {st}")
        print(f"  {v:<12} {port:<6} {'MCP server':<22} {'/mcp':<13} {'':<11} {note}")
    print()
    if opened:
        print(f"{opened} OPEN result(s). Fixes: bind to 127.0.0.1 (OLLAMA_HOST, docker -p 127.0.0.1:PORT:PORT),")
        print("put a VPN or an authenticating reverse proxy in front, set a long random LiteLLM master key,")
        print("enable vLLM --api-key, turn off Open WebUI signup, require auth on MCP. Then run this again.")
        sys.exit(2)
    print("No open answer seen in the checks that ran. Anything inconclusive, and any port not checked, is not proof of safety.")


if __name__ == "__main__":
    main()
