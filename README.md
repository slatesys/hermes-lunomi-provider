# Lunomi Provider Plugin for Hermes Agent

Model provider plugin registering [Lunomi](https://lunomi.io) (`--provider lunomi`) in [Hermes Agent](https://github.com/NousResearch/hermes-agent).

Lunomi serves 1M-context uncensored open-weight FP8 models with structured tool calling, automatic prefix caching, and zero data retention over an OpenAI-compatible API at `https://api.lunomi.io/v1`.

## Install

```bash
hermes plugins install lunomi
```

## Configure

Create an API key at <https://lunomi.io/keys> and export it (or configure it in `~/.hermes/.env`):

```bash
export LUNOMI_API_KEY="your-lunomi-api-key"
# Optional base URL override:
# export LUNOMI_BASE_URL="https://api.lunomi.io/v1"
```

Select Lunomi in Hermes:

```bash
hermes model --provider lunomi
```

## Available Models

| Model ID | Context Window | Tools | Vision |
| --- | ---: | :---: | :---: |
| `deepseek-v4.1-flash-uncensored` | 1,048,576 | Yes | No |
| `deepseek-v4.1-flash-uncensored-nothink` | 1,048,576 | Yes | No |
| `qwen4-35b-a3b-uncensored` | 1,048,576 | Yes | No |
| `qwen4-35b-a3b-uncensored-nothink` | 1,048,576 | Yes | No |

Pricing and full endpoint docs: <https://lunomi.io/pricing> · <https://lunomi.io/docs>

## Security & Privacy Disclosure

- Registers one declarative `ProviderProfile` (`lunomi`) at import and nothing else: no tools, hooks, middleware, commands, shell execution, local file reads, background threads, telemetry, or self-updates.
- Prompts, tool schemas, tool results, and `LUNOMI_API_KEY` are sent directly by Hermes's own HTTP client to `https://api.lunomi.io/v1` (or `LUNOMI_BASE_URL` if overridden).
- Lunomi operates with zero data retention (no prompt/completion logging or training); see <https://lunomi.io/privacy>.

## Development & Tests

```bash
python -m unittest discover -s tests -v
```
