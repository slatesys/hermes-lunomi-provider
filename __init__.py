"""Lunomi model provider plugin for Hermes Agent.

Lunomi (https://lunomi.io) serves uncensored open-weight models with
1M-token context windows, structured tool calling, automatic prefix caching,
and no prompt or reply logging over an OpenAI-compatible API at
https://api.lunomi.io/v1.

What this plugin does:

* Registers one declarative ``lunomi`` ``ProviderProfile`` (alias ``lunomi.io``)
  at import via ``providers.register_provider`` and adds nothing else (no tools,
  hooks, middleware, commands, shell calls, local file reads, or background
  threads).
* Hermes reads ``LUNOMI_API_KEY`` (and optional ``LUNOMI_BASE_URL``) and makes
  authenticated ``GET /v1/models`` discovery and chat completion requests to
  ``https://api.lunomi.io/v1`` directly through Hermes's own client.
"""

from __future__ import annotations

from providers import register_provider
from providers.base import ProviderProfile

__version__ = "1.0.0"

# Context windows and capabilities published at https://lunomi.io/docs.
_MODEL_SPECS: dict[str, dict[str, object]] = {
    "deepseek-v4.1-flash-uncensored": {
        "supports_tools": True,
        "supports_vision": False,
        "context_window": 1_048_576,
    },
    "deepseek-v4.1-flash-uncensored-nothink": {
        "supports_tools": True,
        "supports_vision": False,
        "context_window": 1_048_576,
    },
    "qwen4-35b-a3b-uncensored": {
        "supports_tools": True,
        "supports_vision": False,
        "context_window": 1_048_576,
    },
    "qwen4-35b-a3b-uncensored-nothink": {
        "supports_tools": True,
        "supports_vision": False,
        "context_window": 1_048_576,
    },
}

lunomi_provider = ProviderProfile(
    name="lunomi",
    aliases=("lunomi.io",),
    display_name="Lunomi",
    description=(
        "Lunomi: 1M-context uncensored open-weight models "
        "(DeepSeek V4.1 Flash, Qwen4 35B-A3B) with tool calling, "
        "automatic prefix caching, and no prompt or reply logging"
    ),
    signup_url="https://lunomi.io/keys",
    env_vars=("LUNOMI_API_KEY", "LUNOMI_BASE_URL"),
    base_url="https://api.lunomi.io/v1",
    auth_type="api_key",
    supports_vision=False,
    default_aux_model="deepseek-v4.1-flash-uncensored-nothink",
    fallback_models=tuple(_MODEL_SPECS),
    model_capabilities=_MODEL_SPECS,
)

register_provider(lunomi_provider)
