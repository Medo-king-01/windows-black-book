#!/usr/bin/env python3
"""Default build command: regenerate the interactive site from content/source."""
from pathlib import Path
import runpy

BUILDER = Path(__file__).resolve().parent / "builders" / "build_merged.py"
runpy.run_path(str(BUILDER), run_name="__main__")
