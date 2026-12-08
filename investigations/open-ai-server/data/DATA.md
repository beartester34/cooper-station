# Data

Requests received by six decoy AI services on one server, late October 2026 to 7 December 2026 (cut-off 8 December 2026 00:00 UTC). 112,381 requests from 1,572 sources. Two gzip-compressed CSV files with header rows. CC BY 4.0.

There are no per-request rows, no IP addresses, no request text, no paths and no headers. Every value is a label from the fixed lists below, or a count.

## requests_by_day.csv.gz

Request totals per UTC day and decoy. No labels, no sources.

`day, decoy, requests`

## sources.csv.gz

Request counts per source and label. No dates.

`source, decoy, method, path_family, prompt_class, key_sent, mcp_method, client_family, openwebui_login, requests`

`source` is a random label (`s0001` …). On the server each IP address was replaced by a keyed hash, the key was thrown away, and for this release the hashes were replaced again by random labels. A label can't be turned back into an IP, but a sender who knows its own traffic might recognise its own counts.

## Fields

| Field | Values |
|---|---|
| `decoy` | `ollama`, `vllm`, `litellm`, `lmstudio`, `openwebui`, `mcp` |
| `method` | `GET`, `POST`, `HEAD`, `PUT`, `DELETE`, `OPTIONS`, `PATCH`, `OTHER` |
| `path_family` | see below |
| `prompt_class` | for a POST to a chat or generate route: the kind of prompt; empty otherwise. See below |
| `key_sent` | empty, `litellm_placeholder_key` (`sk-1234`), `one_character_key`, `other_key` |
| `mcp_method` | JSON-RPC method if the body was a JSON-RPC message: `initialize`, `notifications/initialized`, `tools/list`, `tools/call`, `resources/list`, `resources/read`, `prompts/list`, `prompts/get`, `ping`, `other_jsonrpc`; otherwise empty |
| `client_family` | user agent reduced to a family: `browser-like`, `empty`, `go-http-client`, `curl`, `python-requests`, `python-httpx`, `python-urllib`, `python-aiohttp`, `node`, `zgrab`, `censys`, `ollama-client`, `other` |
| `openwebui_login` | `1` if it was a login attempt on the Open WebUI decoy, else `0` |
| `requests` | number of requests in that row |

## path_family

Rules on the lower-cased path, in this order; the first match wins.

| Value | Rule |
|---|---|
| `env_file` | contains `.env` |
| `git_repo` | contains `/.git` |
| `secret_config_file` | cloud, SSH, Docker, npm or YAML/JSON config files (`.aws`, `credentials`, `secrets`, `.npmrc`, `id_rsa`, `/.ssh`, `config.json`, `.yml`, `.yaml` …) |
| `php_wordpress` | ends in `.php` or contains `/wp-` |
| `ollama_model_admin` | Ollama `pull`, `push`, `create`, `delete`, `copy`, `show`, `blobs` |
| `chat_or_generate` | chat, completion, generate, messages, responses or embeddings routes of any vendor |
| `model_list` | model list routes (`/v1/models`, `/api/tags`, `/api/ps`, `/model/info` …) |
| `version_health` | version, health and metrics routes |
| `root_docs_ui` | `/`, API docs and UI pages |
| `admin_or_login` | admin, key, user, team, spend, config and login routes |
| `mcp_endpoint` | `/mcp`, `/sse`, `/messages` and similar |
| `other` | anything else (mostly generic wordlists of web-app files) |

After that, a request whose body is a JSON-RPC message with a `method` is relabelled `mcp_endpoint` if its path family was `other` or `root_docs_ui`.

## prompt_class

Only for POST requests to a `chat_or_generate` route. Text is taken from the user messages (or `prompt`, `input`, `contents` fields); the rules look at the last text found, and the number of user turns. First match wins.

| Value | Rule |
|---|---|
| `tool_call_check` | the request defines tools, or the text asks to call a tool |
| `memory_check` | more than one user turn, and the last refers back to an earlier message |
| `code_execution_request` | asks the server to execute or run code |
| `code_check` | asks for a function, program or script |
| `identity_check` | asks which model or company is behind the server |
| `fact_check` | a short fact with one right answer (capital cities and similar) |
| `arithmetic_check` | a sum or product to compute |
| `string_check` | reverse, upper/lower-case or count characters |
| `json_check` | asks for JSON output |
| `echo_check` | asks for an exact reply ("reply with …", "say only …", "nothing else") |
| `single_word_or_hello` | "hi", "ping", "test" and similar, or a single word |
| `other_short`, `other_long` | anything else, under or over 200 characters |
| `no_text` | a prompt request with no readable text |

"Test prompts" in the write-up are every class except `other_short`, `other_long`, `code_execution_request` and `no_text`. The first three count as "not a test".

## Removed before release

Requests from our own test clients and private addresses, and requests at or after the cut-off.
