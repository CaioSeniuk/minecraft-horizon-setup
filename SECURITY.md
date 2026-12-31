# Security

[Português](SECURITY.pt-BR.md)

You should not have to trust us. This page shows how to check this repository before running anything,
and is plain about what the checks cannot prove.

## Check it yourself

1. **Read the script.** [`install.sh`](install.sh) is short, commented and not obfuscated.
2. **Download first, run later**, instead of piping it straight into bash:

   ```bash
   git clone https://github.com/CaioSeniuk/minecraft-horizon-setup.git
   cd minecraft-horizon-setup
   less install.sh
   python3 verify.py
   ./install.sh
   ```

   Run this way, `install.sh` uses the files you just checked and does not download the repository again.
3. **Look at the public checks.** [GitHub Actions](https://github.com/CaioSeniuk/minecraft-horizon-setup/actions/workflows/verify.yml)
   runs ShellCheck, the tests and `verify.py` on GitHub's machines on every change and every week. The logs are public.

## What `verify.py` does

It only reads files and downloads official data. It installs and changes nothing.

| Result | Meaning |
|---|---|
| `OK` | Byte-for-byte identical to the file in Horizon's public registry or on Modrinth |
| `CHANGED` | Converted for Horizon or edited; it shows how many files differ from the official download |
| `UNKNOWN` | There is no official file to compare with |
| `FAIL` | Not in the registry, revoked by it, or a pack that contains program files. The command exits with an error |

A renamed file counts as one added and one removed. `CHANGED` and `UNKNOWN` are not proof of safety. Packs and shaders hold images, sounds, text and shader code,
and `verify.py` fails if it finds a program inside one.

## What `install.sh` does

- Downloads this repository from GitHub to a temporary folder, removed at the end, when run without a clone
- Calls `horizon-launcher` to download the pinned Horizon version, create a **new** instance and select it
- Runs `fetch_packs.py`, which downloads the restricted packs and the shaders from Modrinth, three converters from our own
  repositories and Horizon Translator from its GitHub release. Every download is pinned by SHA-512; a different file stops
  the installation. The shader converter inside Horizon Translator is a third-party program that runs on your computer
- Copies the native mods into that instance
- Asks before compiling the native mods; the default answer is **no**

It does not use `sudo`, read passwords or accounts, send data anywhere, start with the system, or change existing
instances and worlds. Signing in to Minecraft happens only in `horizon-launcher`.

## What this does not prove

- **Native mods are third-party code that runs with your user's permissions, without a sandbox.** Matching the Horizon
  registry proves we did not alter them, not that they are harmless. Their source is inside each `.hmod`, which is a zip
  file. If in doubt, answer **N** when the script asks.
- `verify.py` covers the files in this repository. The downloaded ones are checked by SHA-512 during the installation.
- No automatic check can prove that software is free of malicious code.
- `horizon-launcher` and Horizon are separate projects, not covered here.

## Report a problem

[Open an issue](https://github.com/CaioSeniuk/minecraft-horizon-setup/issues).
