"""Fake pack downloader: adds one pack, or fails when FAKE_PACKS_EXIT is set."""
import os
import sys
from pathlib import Path

if os.environ.get("FAKE_PACKS_EXIT"):
    sys.exit(1)
Path(sys.argv[1], "resourcepacks", "fetched.zip").write_bytes(b"pack")
