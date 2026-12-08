"""Initialise the application and Expose packages classes."""

import tomllib
from importlib.metadata import metadata
from pathlib import Path

import bfgcardplay.opening_lead
from bfgcardplay.opening_lead import *
from bfgcardplay.opening_lead_card import *
from bfgcardplay.opening_lead_suit import *
from bfgcardplay.suggested_card import *

# must be package name in pyproject.toml
__app_name__ = "bfgcardplay"

meta = metadata(__app_name__)
__summary__: str = meta["Summary"]
__author__: str = meta["Author"] or "Unknown"


def _get_version() -> str:
    """Read the version directly from pyproject.toml.

    Avoids depending on installed package metadata, which isn't
    reliably present since project has no [build-system] and is
    run in-place via PYTHONPATH rather than pip/uv installed.
    """
    pyproject_path = (
        Path(__file__).resolve().parent.parent.parent / "pyproject.toml"
    )
    try:
        with open(pyproject_path, "rb") as f:
            data = tomllib.load(f)
        return data["project"]["version"]
    except (FileNotFoundError, KeyError):
        return "unknown"


__version__ = _get_version()
