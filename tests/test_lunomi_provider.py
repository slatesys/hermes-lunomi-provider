"""Unit tests for the Lunomi Hermes Agent model provider plugin."""

from __future__ import annotations

import dataclasses
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

PLUGIN_ROOT = Path(__file__).resolve().parent.parent


def _load_plugin() -> tuple[types.ModuleType, list[Any]]:
    registered: list[Any] = []

    @dataclasses.dataclass
    class StubProviderProfile:
        name: str
        api_mode: str = "chat_completions"
        aliases: tuple[str, ...] = ()
        display_name: str = ""
        description: str = ""
        signup_url: str = ""
        env_vars: tuple[str, ...] = ()
        base_url: str = ""
        models_url: str = ""
        auth_type: str = "api_key"
        supports_vision: bool = False
        default_aux_model: str = ""
        fallback_models: tuple[str, ...] = ()
        model_capabilities: dict[str, dict[str, Any]] = dataclasses.field(
            default_factory=dict
        )

    providers_mod = types.ModuleType("providers")
    providers_mod.register_provider = lambda p: registered.append(p)
    providers_base_mod = types.ModuleType("providers.base")
    providers_base_mod.ProviderProfile = StubProviderProfile

    spec = importlib.util.spec_from_file_location(
        "hermes_lunomi_provider_test",
        str(PLUGIN_ROOT / "__init__.py"),
        submodule_search_locations=[str(PLUGIN_ROOT)],
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    with mock.patch.dict(
        sys.modules,
        {"providers": providers_mod, "providers.base": providers_base_mod},
    ):
        spec.loader.exec_module(module)
    return module, registered


class TestLunomiHermesProvider(unittest.TestCase):
    def test_registers_single_declarative_provider(self) -> None:
        _, registered = _load_plugin()
        self.assertEqual(len(registered), 1)
        p = registered[0]
        self.assertEqual(p.name, "lunomi")
        self.assertEqual(p.display_name, "Lunomi")
        self.assertEqual(p.aliases, ("lunomi.io",))
        self.assertEqual(p.base_url, "https://api.lunomi.io/v1")
        self.assertEqual(p.signup_url, "https://lunomi.io/keys")
        self.assertEqual(p.env_vars, ("LUNOMI_API_KEY", "LUNOMI_BASE_URL"))
        self.assertEqual(p.auth_type, "api_key")
        self.assertFalse(p.supports_vision)
        self.assertEqual(p.default_aux_model, "deepseek-v4.1-flash-uncensored-nothink")

    def test_model_catalog_specs(self) -> None:
        _, registered = _load_plugin()
        p = registered[0]
        expected_ids = (
            "deepseek-v4.1-flash-uncensored",
            "deepseek-v4.1-flash-uncensored-nothink",
            "qwen4-35b-a3b-uncensored",
            "qwen4-35b-a3b-uncensored-nothink",
        )
        self.assertEqual(p.fallback_models, expected_ids)
        self.assertEqual(tuple(p.model_capabilities.keys()), expected_ids)
        for model_id in expected_ids:
            caps = p.model_capabilities[model_id]
            self.assertEqual(caps["context_window"], 1_048_576)
            self.assertTrue(caps["supports_tools"])
            self.assertFalse(caps["supports_vision"])


if __name__ == "__main__":
    unittest.main()
