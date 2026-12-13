"""bead sandbox integration for Deep Agents."""

import os
from typing import TypedDict

from langchain_e2b import AsyncE2BSandbox, E2BSandbox

__all__ = ["AsyncE2BSandbox", "E2BSandbox", "sandbox_options"]


class _SandboxOptions(TypedDict):
    api_key: str
    domain: str
    api_url: str


def sandbox_options() -> _SandboxOptions:
    """Return bead connection settings for the E2B SDK."""
    api_key = os.environ.get("BEAD_API_KEY")
    if not api_key:
        raise ValueError("Set BEAD_API_KEY to your bead API key.")
    return {
        "api_key": api_key,
        "domain": "bead.run",
        "api_url": "https://api.bead.run",
    }
