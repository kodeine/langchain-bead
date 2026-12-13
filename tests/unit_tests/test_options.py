from importlib.metadata import entry_points

import pytest

from langchain_bead import sandbox_options


@pytest.mark.parametrize("api_key", [None, ""])
def test_requires_bead_key(monkeypatch, api_key):
    monkeypatch.setenv("E2B_API_KEY", "unused")
    if api_key is None:
        monkeypatch.delenv("BEAD_API_KEY", raising=False)
    else:
        monkeypatch.setenv("BEAD_API_KEY", api_key)
    with pytest.raises(ValueError, match="BEAD_API_KEY"):
        sandbox_options()


def test_bead_connection_settings_are_explicit(monkeypatch):
    monkeypatch.setenv("E2B_DOMAIN", "example.invalid")
    monkeypatch.setenv("BEAD_API_KEY", "unit-test-key")
    assert sandbox_options() == {
        "api_key": "unit-test-key",
        "domain": "bead.run",
        "api_url": "https://api.bead.run",
    }


def test_cli_discovers_bead_without_credentials(monkeypatch):
    monkeypatch.delenv("BEAD_API_KEY", raising=False)
    (entry_point,) = entry_points(
        group="deepagents_code.sandbox_providers", name="bead"
    )
    provider = entry_point.load()()
    assert provider.metadata.name == "bead"
    with pytest.raises(ValueError, match="BEAD_API_KEY"):
        provider.get_or_create()
