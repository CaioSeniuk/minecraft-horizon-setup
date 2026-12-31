"""Run with ./tests/run.sh, or alone: python3 tests/test_fetch_packs.py"""
import contextlib
import hashlib
import io
import json
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_DIR))
import fetch_packs  # noqa: E402


def build_translator() -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        entry = tarfile.TarInfo(fetch_packs.SHADER_CONVERTER)
        entry.size = 4
        archive.addfile(entry, io.BytesIO(b"tool"))
    return buffer.getvalue()


class FakeSources:
    """Stands in for Modrinth and GitHub."""

    def fetch(self, url: str) -> bytes:
        return build_translator() if url == fetch_packs.TRANSLATOR.url else b"pack"


class FakeConverters:
    """Stands in for the converter programs: writes the file each one would create."""

    def run(self, command: list[str]) -> None:
        if command[1] == "port":
            source = Path(command[2])
            source.with_name(f"{source.stem}-horizon.zip").write_bytes(b"shader")
        else:
            Path(command[-1]).write_bytes(b"converted")


class FetchPacksTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.instance = Path(folder.name)
        for name in ("resourcepacks", "shaderpacks"):
            (self.instance / name).mkdir()
        output = contextlib.redirect_stdout(io.StringIO())
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)

    def test_repository_and_downloads_cover_every_enabled_pack(self) -> None:
        with mock.patch.object(fetch_packs, "fetch_verified", lambda download, fetch: fetch(download.url)):
            fetch_packs.add_packs(self.instance, FakeSources().fetch, FakeConverters().run)
        options = (REPO_DIR / "instance/options.txt").read_text().splitlines()
        line = next(line for line in options if line.startswith("resourcePacks:"))
        enabled = {name[5:] for name in json.loads(line.split(":", 1)[1]) if name.startswith("file/")}
        folders = (self.instance / "resourcepacks", REPO_DIR / "instance/resourcepacks")
        self.assertEqual(enabled, {path.name for folder in folders for path in folder.glob("*.zip")})
        graphics = (REPO_DIR / "instance/horizon-graphics.txt").read_text()
        self.assertTrue(any(f"pickedShaderPack:{path.name}" in graphics for path in self.instance.glob("shaderpacks/*")))

    def test_changed_download_is_rejected(self) -> None:
        with self.assertRaisesRegex(fetch_packs.PackError, "expected abc"):
            fetch_packs.fetch_verified(fetch_packs.Download("url", "abc"), FakeSources().fetch)

    def test_verified_download_is_returned(self) -> None:
        download = fetch_packs.Download("url", hashlib.sha512(b"pack").hexdigest())
        self.assertEqual(fetch_packs.fetch_verified(download, FakeSources().fetch), b"pack")


if __name__ == "__main__":
    unittest.main()
