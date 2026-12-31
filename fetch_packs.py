#!/usr/bin/env python3
"""Downloads the packs this repository may not redistribute and converts them for Horizon.

Example: python3 fetch_packs.py instance
"""
import hashlib
import io
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Download:
    """A file at its official source. Example: Download("https://example.org/a.zip", "<sha512>")"""

    url: str
    sha512: str


# Every download is pinned by SHA-512, so a file changed at its source stops the installation.
READY_PACKS = {
    "FreshAnimations_v1.11.3_26.1+.zip": Download(
        "https://cdn.modrinth.com/data/50dA9Sha/versions/2xpwnIdv/FreshAnimations_v1.11.3_26.1%2B.zip",
        "d96aee238767a05f3b8cd1da1f27ecbc5b237bbbcc9b2f136361c6fc7180b48b"
        "288fdb06c555db6a43d6a0a848be0592878c1b2dcd63d941b29ca867801ee353",
    ),
    "FA+All_Extensions-v1.10.3.zip": Download(
        "https://cdn.modrinth.com/data/YAVTU8mK/versions/vrCmJytA/FA%2BAll_Extensions-v1.10.3.zip",
        "7bbec9143612ef2ab28053e90d264511198e4a6cbdde543a076e3f7425ff026b"
        "ed9d0349ea7e5fd8c0d77c40f0e8ea89b80bc566a48c0f64cfaff575d53cf7ad",
    ),
    "Enchantment Outlines.zip": Download(
        "https://cdn.modrinth.com/data/A32gwfe8/versions/OQyBZ2nD/Enchantment%20Outlines.zip",
        "793956ac85a48f83a0536f0bfbfab81331733642173055b82fe14fbb37689dfe"
        "898dabb6ee4aac719848c139d4df90424d4498358bc9a88bc0c65e14e171b251",
    ),
    "Mini Items.zip": Download(
        "https://cdn.modrinth.com/data/ZmyjTSjb/versions/z3fgMJpE/Mini%20Items.zip",
        "f6a3928741596cca53f710b59dc75d625ac2840efbf4e1fbd1267d569eb1367c"
        "e0fd51a22dca97591796a47ad5c51ee9cb3149e322ba48b546a067600c8ef1d9",
    ),
}
SHADERS = {
    "ComplementaryUnbound_r5.10.1": Download(
        "https://cdn.modrinth.com/data/R6NEzAwj/versions/6R8q1g3h/ComplementaryUnbound_r5.10.1.zip",
        "a4dd92aad49c96db70c12e5958febb45aea39db9d05705b9e7cab564c3e24c7b"
        "41ed39ce900a955747f2505728198b996320117429a26854781ec47264dbad02",
    ),
    "Sildur-s-Vibrant-Shaders-v2.03-High": Download(
        "https://cdn.modrinth.com/data/z8EjLYqN/versions/ZQJe6Mwe/Sildur%27s%20Vibrant%20Shaders%20v2.03%20High.zip",
        "cb81c7dff002d986f3eb847cbb7bcb919f506650ee5acfb67932600a993fdf78"
        "8f492472469d642325527fd854b5f2c05df122ec7068b8ae99ed9c6ee8215332",
    ),
}
VANILLA_CONVERTER = Download(
    "https://raw.githubusercontent.com/CaioSeniuk/vanilla-experience-plus-horizon/v1.0.0/convert.py",
    "e4fe8561f54b477598e5cb1b56a93995dfb8b1a0e20d9b9410ffd38b3829c474"
    "f749b8a09d9162f84513c133cff2d2bee5c4e211570f8dd0e71e8d303a5974a1",
)
REIMAGINED_CONVERTER = Download(
    "https://raw.githubusercontent.com/CaioSeniuk/reimagined-horizon/v1.0.0/convert.py",
    "bea547bba0cdab666f48de94aa1be7149ad6f2bb718ab795442e9dfe06e93f2e"
    "3bec9d8326d3b32ea81072532d988959ed1d67ee9927b559aa8f2dce76abffdb",
)
CHEST_FIX = Download(
    "https://raw.githubusercontent.com/CaioSeniuk/reimagined-horizon-chest-fix/v1.0.0/fix_chests.py",
    "b63940bc0c1813bef5829e87e7aeb5405a6a3fe22da747254116c45acf71b21d"
    "6e60a211eba206309d9c5724a11e471531352bc977678772fa8a7f93c6689c9e",
)
TRANSLATOR = Download(
    "https://github.com/merenotnoonereal/Horizon-Translator/releases/download/1.0.10/HorizonTranslator-linux-x64.tar.gz",
    "ca646cb3df109ab1c59bc304baf7b8b8f7f0755d687ed305869e241ab0068530"
    "10015f180b8427ca37b94d639e4292083d042f7127123df675dd14fc330011e4",
)
SHADER_CONVERTER = "HorizonTranslator/lib/app/horizon-shaderport"

VANILLA_PACK = "Vanilla_Experience+_v2.1-horizon.zip"
# The name options.txt enables; "sem baus" is Portuguese for "without chests".
REIMAGINED_PACK = "Reimagined_v1.63.7-horizon-sem-baus.zip"

Fetch = Callable[[str], bytes]
Run = Callable[[list[str]], None]


class PackError(Exception):
    """A problem the player can act on. Example: raise PackError("could not download a.zip")"""


def fetch_url(url: str) -> bytes:
    """Downloads a file. Example: fetch_url(TRANSLATOR.url)"""
    request = urllib.request.Request(url, headers={"User-Agent": "minecraft-horizon-setup"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def run_command(command: list[str]) -> None:
    """Runs a converter. Example: run_command([sys.executable, "convert.py"])"""
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL)


def fetch_verified(download: Download, fetch: Fetch) -> bytes:
    """Downloads a file and checks it. Example: fetch_verified(TRANSLATOR, fetch_url)"""
    print(f"  {download.url}")
    try:
        content = fetch(download.url)
    except OSError as error:
        raise PackError(f"could not download {download.url}: {error}") from error
    found = hashlib.sha512(content).hexdigest()
    if found != download.sha512:
        raise PackError(f"{download.url} changed: SHA-512 {found}, expected {download.sha512}")
    return content


def add_ready_packs(packs: Path, fetch: Fetch) -> None:
    """Adds the packs Horizon loads as published. Example: add_ready_packs(Path("resourcepacks"), fetch_url)"""
    for name, download in READY_PACKS.items():
        (packs / name).write_bytes(fetch_verified(download, fetch))


def add_converted_packs(packs: Path, work: Path, fetch: Fetch, run: Run) -> None:
    """Adds Vanilla Experience+ and Reimagined; their converters download the official packs.

    Example: add_converted_packs(Path("resourcepacks"), Path("/tmp/work"), fetch_url, run_command)
    """
    scripts = {"vanilla.py": VANILLA_CONVERTER, "reimagined.py": REIMAGINED_CONVERTER, "chests.py": CHEST_FIX}
    for name, download in scripts.items():
        (work / name).write_bytes(fetch_verified(download, fetch))
    reimagined = str(work / "reimagined.zip")
    run([sys.executable, str(work / "vanilla.py"), "-o", str(packs / VANILLA_PACK)])
    run([sys.executable, str(work / "reimagined.py"), "-o", reimagined])
    run([sys.executable, str(work / "chests.py"), reimagined, "-o", str(packs / REIMAGINED_PACK)])


def add_shaders(shaders: Path, work: Path, fetch: Fetch, run: Run) -> None:
    """Adds the shaders, converted by Horizon Translator's own tool.

    Example: add_shaders(Path("shaderpacks"), Path("/tmp/work"), fetch_url, run_command)
    """
    with tarfile.open(fileobj=io.BytesIO(fetch_verified(TRANSLATOR, fetch))) as archive:
        member = archive.extractfile(SHADER_CONVERTER)
        if member is None:
            raise PackError(f"{TRANSLATOR.url} has no {SHADER_CONVERTER}")
        converter = work / "horizon-shaderport"
        converter.write_bytes(member.read())
    converter.chmod(0o700)
    for name, download in SHADERS.items():
        original = work / f"{name}.zip"
        original.write_bytes(fetch_verified(download, fetch))
        run([str(converter), "port", str(original), "--out", str(work)])
        (shaders / f"{name}-horizon.zip").write_bytes((work / f"{name}-horizon.zip").read_bytes())


def add_packs(instance: Path, fetch: Fetch, run: Run) -> None:
    """Completes an instance folder. Example: add_packs(Path("instance"), fetch_url, run_command)"""
    with tempfile.TemporaryDirectory() as folder:
        add_ready_packs(instance / "resourcepacks", fetch)
        add_converted_packs(instance / "resourcepacks", Path(folder), fetch, run)
        add_shaders(instance / "shaderpacks", Path(folder), fetch, run)


def main() -> int:
    """Runs the command line. Example: sys.exit(main())"""
    if len(sys.argv) != 2 or not Path(sys.argv[1], "resourcepacks").is_dir():
        print("Usage: python3 fetch_packs.py <instance folder with resourcepacks/>", file=sys.stderr)
        return 1
    print("Downloading packs and shaders from their official sources (about 90 MB):")
    try:
        add_packs(Path(sys.argv[1]), fetch_url, run_command)
    except (PackError, OSError, KeyError, tarfile.TarError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
