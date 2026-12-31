#!/usr/bin/env python3
"""Compares every mod, pack and shader here with its official source. Installs and changes nothing.

Example: python3 verify.py
"""
import hashlib
import io
import json
import sys
import urllib.error
import urllib.request
import zipfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
MOD_REGISTRY_URL = "https://horizon-rust.github.io/horizon-mods/index.json"
MODRINTH_API = "https://api.modrinth.com/v2"
REIMAGINED = "3tFrhmJ5"

# Packs converted for Horizon differ from the official download, so their contents are compared
# with this Modrinth version, file by file.
CONVERTED_FROM = {
    "RAYs_3D_Rails_v3.8-horizon.zip": "1kzNAKfd",
    "RAYs_3D_Ladders_v2.5-horizon.zip": "6ubKzVD3",
    "ComplementaryUnbound_r5.10.1-horizon.zip": "6R8q1g3h",
    "Sildur-s-Vibrant-Shaders-v2.03-High-horizon.zip": "ZQJe6Mwe",
    "Vanilla_Experience+_v2.1-horizon.zip": "mkAZb0Yd",
    "Reimagined_v1.63.7-horizon.zip": REIMAGINED,
    "Reimagined_v1.63.7-horizon-sem-baus.zip": REIMAGINED,
}

# First bytes of programs. Packs only need images, sounds, text and shader source.
PROGRAM_SIGNATURES = (b"\x7fELF", b"MZ", b"#!", b"\xca\xfe\xba\xbe", b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe")
PROGRAM_SUFFIXES = (".exe", ".dll", ".so", ".dylib", ".jar", ".class", ".sh", ".bat", ".cmd", ".ps1", ".vbs", ".py")

Fetch = Callable[[str], bytes]


@dataclass(frozen=True)
class Finding:
    """The result for one file. Example: Finding("OK", "rails.zip", "identical to Modrinth")"""

    status: str
    file: str
    detail: str


def fetch_url(url: str) -> bytes:
    """Downloads a file. Example: fetch_url(MOD_REGISTRY_URL)"""
    request = urllib.request.Request(url, headers={"User-Agent": "minecraft-horizon-setup-verify"})
    with urllib.request.urlopen(request, timeout=90) as response:
        return response.read()


def verify_mods(mods: list[Path], fetch: Fetch) -> list[Finding]:
    """Checks mods against Horizon's public registry. Example: verify_mods([Path("a.hmod")], fetch_url)"""
    registry = json.loads(fetch(MOD_REGISTRY_URL))
    published = {
        version["file"]["sha256"]: f"{project['name']} {version['version']}"
        for project in registry["projects"]
        for version in project["versions"]
        if "sha256" in (version.get("file") or {})
    }
    revoked = {entry.get("sha256") for entry in registry["revoked"]}
    return [check_mod(mod, published, revoked) for mod in mods]


def check_mod(mod: Path, published: dict[str, str], revoked: set[str | None]) -> Finding:
    """Checks one mod. Example: check_mod(Path("a.hmod"), {"<sha256>": "A 1.0"}, set())"""
    sha256 = hashlib.sha256(mod.read_bytes()).hexdigest()
    if sha256 in revoked:
        return Finding("FAIL", mod.name, "revoked by the Horizon registry")
    if sha256 not in published:
        return Finding("FAIL", mod.name, f"SHA-256 {sha256} is not in the Horizon registry")
    return Finding("OK", mod.name, f"identical to {published[sha256]} in the Horizon registry")


def find_programs(pack: bytes) -> list[str]:
    """Lists files in a pack that look like programs. Example: find_programs(Path("a.zip").read_bytes())"""
    with zipfile.ZipFile(io.BytesIO(pack)) as archive:
        return [
            name
            for name in archive.namelist()
            if name.lower().endswith(PROGRAM_SUFFIXES) or archive.read(name).startswith(PROGRAM_SIGNATURES)
        ]


def is_on_modrinth(pack: bytes, fetch: Fetch) -> bool:
    """Tells whether Modrinth publishes this exact file. Example: is_on_modrinth(pack, fetch_url)"""
    sha512 = hashlib.sha512(pack).hexdigest()
    try:
        fetch(f"{MODRINTH_API}/version_file/{sha512}?algorithm=sha512")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return False
        raise
    return True


def read_entries(pack: bytes) -> dict[str, bytes]:
    """Maps each file in a pack to its content. Example: read_entries(Path("a.zip").read_bytes())"""
    with zipfile.ZipFile(io.BytesIO(pack)) as archive:
        return {entry.filename: archive.read(entry) for entry in archive.infolist() if not entry.is_dir()}


def describe_changes(pack: bytes, version_id: str, fetch: Fetch) -> str:
    """Counts the differences from an official version. Example: describe_changes(pack, "1kzNAKfd", fetch_url)"""
    version = json.loads(fetch(f"{MODRINTH_API}/version/{version_id}"))
    official = read_entries(fetch(version["files"][0]["url"]))
    ours = read_entries(pack)
    changed = sum(official[name] != ours[name] for name in official.keys() & ours.keys())
    added, removed = len(ours.keys() - official.keys()), len(official.keys() - ours.keys())
    return f"of {len(official)} official files: {changed} changed, {added} added, {removed} removed"


def verify_pack(path: Path, fetch: Fetch) -> Finding:
    """Checks one pack or shader. Example: verify_pack(Path("rails.zip"), fetch_url)"""
    pack = path.read_bytes()
    programs = find_programs(pack)
    if programs:
        return Finding("FAIL", path.name, f"contains program files: {programs[:5]}")
    if is_on_modrinth(pack, fetch):
        return Finding("OK", path.name, "identical to the Modrinth download, no program files")
    if path.name in CONVERTED_FROM:
        return Finding("CHANGED", path.name, describe_changes(pack, CONVERTED_FROM[path.name], fetch))
    return Finding("UNKNOWN", path.name, "no official file to compare with; it has no program files")


def main() -> int:
    """Prints one line per file; fails if any check fails. Example: sys.exit(main())"""
    mods = sorted(REPO_DIR.glob("native-mods/*.hmod")) + sorted(REPO_DIR.glob("instance/horizon-mods/*.hmod"))
    packs = sorted(REPO_DIR.glob("instance/resourcepacks/*.zip")) + sorted(REPO_DIR.glob("instance/shaderpacks/*.zip"))
    try:
        findings = verify_mods(mods, fetch_url) + [verify_pack(pack, fetch_url) for pack in packs]
    except OSError as error:
        print(f"Error: could not reach an official source: {error}", file=sys.stderr)
        return 1
    for finding in findings:
        print(f"{finding.status:<8} {finding.file}: {finding.detail}")
    return int(any(finding.status == "FAIL" for finding in findings))


if __name__ == "__main__":
    sys.exit(main())
