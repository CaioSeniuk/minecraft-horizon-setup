"""Run with ./tests/run.sh, or alone: python3 -m unittest tests/test_verify.py"""
import hashlib
import io
import json
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import verify  # noqa: E402


def build_pack(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as pack:
        for name, content in files.items():
            pack.writestr(name, content)
    return buffer.getvalue()


class FakeOfficialSources:
    """Stands in for the Horizon registry and Modrinth; unknown addresses answer 404."""

    def __init__(self, pages: dict[str, bytes]) -> None:
        self.pages = pages

    def fetch(self, url: str) -> bytes:
        if url not in self.pages:
            raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
        return self.pages[url]


class VerifyTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def write(self, name: str, content: bytes) -> Path:
        path = self.folder / name
        path.write_bytes(content)
        return path

    def mod_status(self, published: bytes, revoked: list[bytes]) -> str:
        def sha256(content: bytes) -> str:
            return hashlib.sha256(content).hexdigest()

        version = {"version": "1.0", "file": {"sha256": sha256(published)}}
        registry = {
            "projects": [{"name": "Trees", "versions": [version, {"version": "0.9"}]}],
            "revoked": [{"sha256": sha256(content)} for content in revoked],
        }
        sources = FakeOfficialSources({verify.MOD_REGISTRY_URL: json.dumps(registry).encode()})
        return verify.verify_mods([self.write("trees.hmod", b"mod")], sources.fetch)[0].status

    def test_mod_in_registry_is_ok(self) -> None:
        self.assertEqual(self.mod_status(b"mod", []), "OK")

    def test_tampered_mod_fails(self) -> None:
        self.assertEqual(self.mod_status(b"original", []), "FAIL")

    def test_revoked_mod_fails(self) -> None:
        self.assertEqual(self.mod_status(b"mod", [b"mod"]), "FAIL")

    def test_pack_published_on_modrinth_is_ok(self) -> None:
        pack = build_pack({"pack.mcmeta": b"{}"})
        url = f"{verify.MODRINTH_API}/version_file/{hashlib.sha512(pack).hexdigest()}?algorithm=sha512"
        sources = FakeOfficialSources({url: b"{}"})
        self.assertEqual(verify.verify_pack(self.write("a.zip", pack), sources.fetch).status, "OK")

    def test_pack_with_program_fails(self) -> None:
        for name, content in (("run.EXE", b""), ("texture.png", b"\x7fELF...")):
            with self.subTest(name):
                path = self.write("a.zip", build_pack({name: content}))
                self.assertEqual(verify.verify_pack(path, FakeOfficialSources({}).fetch).status, "FAIL")

    def test_converted_pack_reports_differences(self) -> None:
        name = "RAYs_3D_Rails_v3.8-horizon.zip"
        version = {"files": [{"url": "official"}]}
        sources = FakeOfficialSources({
            f"{verify.MODRINTH_API}/version/{verify.CONVERTED_FROM[name]}": json.dumps(version).encode(),
            "official": build_pack({"same": b"1", "edited": b"1", "gone": b"1"}),
        })
        path = self.write(name, build_pack({"same": b"1", "edited": b"2", "new": b"1"}))
        finding = verify.verify_pack(path, sources.fetch)
        self.assertEqual(finding.status, "CHANGED")
        self.assertEqual(finding.detail, "of 3 official files: 1 changed, 1 added, 1 removed")

    def test_pack_without_source_is_reported_as_unknown(self) -> None:
        path = self.write("other.zip", build_pack({"a.png": b"1"}))
        self.assertEqual(verify.verify_pack(path, FakeOfficialSources({}).fetch).status, "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
