# Has anyone found your AI server? Check your own logs

Run these on logs from a server **you** run. They look for the first steps strangers took against our decoys. A hit means your server was found, not that it was abused.

Two log formats are covered: **nginx "combined"** (the default `access.log` line, `"GET /path HTTP/1.1"`) and **JSON access logs** (Caddy, and Traefik with `format: json`). For other formats, adapt the path patterns.

```bash
LOG=/var/log/nginx/access.log       # nginx combined
JLOG=/var/log/caddy/access.log      # Caddy / Traefik JSON (needs jq)
# Caddy JSON puts the path in .request.uri; Traefik JSON uses .RequestPath. Swap below if needed.
P='.request.uri // .RequestPath'
```

## Someone listed your models or checked your version

```bash
grep -cE '"(GET|POST) /(api/tags|api/ps|api/version|v1/models|model/info)' "$LOG"
jq -r "$P" "$JLOG" | grep -cE '^/(api/tags|api/ps|api/version|v1/models|model/info)'
```

## Someone pulled, created or deleted an Ollama model (and you didn't)

```bash
grep -E '"(POST|DELETE) /api/(pull|push|create|delete|copy)' "$LOG"
jq -c "select(($P) | test(\"^/api/(pull|push|create|delete|copy)\"))" "$JLOG"
```

Then compare `ollama list` with what you installed. An unfamiliar model is a reason to check your deployment history and investigate unauthorised use; if nobody on your side pulled it, rotate secrets and rebuild.

## Requests reached your prompt endpoints

Per day. A spike may be automated; look at the requests and their source before deciding what it is.

```bash
grep -E '"POST /(api/chat|api/generate|v1/chat/completions|v1/completions|v1/messages)' "$LOG" \
  | awk '{print $4}' | cut -d: -f1 | sort | uniq -c
jq -r "select(($P) | test(\"^/(api/chat|api/generate|v1/chat/completions|v1/completions|v1/messages)\")) | (.ts // .time // .StartUTC) | if type == \"number\" then (floor | todate) else tostring end" "$JLOG" \
  | cut -c1-10 | sort | uniq -c
```

A request to these routes doesn't prove a readable prompt was sent. If your app logs prompt text, look for short one-right-answer prompts: a capital city "in one word", "reply with exactly …", "write a function that adds two numbers", "call the … tool with …". Those are validation checks.

## Someone tried LiteLLM's placeholder key

Most servers don't log the `Authorization` header, and you shouldn't start. Instead run `check_my_ai_server.py` against your host: if `sk-1234` works, change the master key now and rotate every key LiteLLM handed out.

## Someone hunted secret files on the same port

```bash
grep -cE '"GET [^ ]*(\.env|/\.git/|\.aws/|id_rsa|\.kube/config)' "$LOG"
jq -r "$P" "$JLOG" | grep -cE '(\.env|/\.git/|\.aws/|id_rsa|\.kube/config)'
```

## Someone spoke MCP to it

```bash
grep -E '"(GET|POST) /(mcp|sse|messages)( |/|\?)' "$LOG"
jq -c "select(($P) | test(\"^/(mcp|sse|messages)([/?]|$)\"))" "$JLOG"
```

On an MCP server, log JSON-RPC methods. `initialize` and `tools/list` from strangers is mapping. `tools/call` from a stranger is use: find out what the tool did.
