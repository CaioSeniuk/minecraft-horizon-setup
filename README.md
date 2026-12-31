# minecraft-horizon-setup

**English** | [Português (Brasil)](README.pt-BR.md)

> [!IMPORTANT]
> **FOR HORIZON ONLY.** Every mod, resource pack, shader and setting here is made for [Horizon](https://playhorizon.dev), the Rust reimplementation of Minecraft: Java
> Edition. They are **not** meant for the original Minecraft, Fabric, Forge, NeoForge or Bedrock, and were not tested there.
>
> **Game version:** Minecraft **26.4.1**, on Horizon `nightly-2026-12-30-66610a2`.

My [Horizon](https://playhorizon.dev) setup: mods, resource packs, shaders and game settings.

![Sunset beside a stone house](docs/screenshots/sunset.jpg)

| Jungle | Lake |
|---|---|
| ![Jungle with the sun behind a mountain](docs/screenshots/jungle.jpg) | ![Lake between mountains](docs/screenshots/lake.jpg) |

## Is it safe?

[![Verify](https://github.com/CaioSeniuk/minecraft-horizon-setup/actions/workflows/verify.yml/badge.svg)](https://github.com/CaioSeniuk/minecraft-horizon-setup/actions/workflows/verify.yml)

Do not take our word for it. Clone the repository, read `install.sh` and run `python3 verify.py`, which compares every mod,
pack and shader with its official source without installing anything. [SECURITY.md](SECURITY.md) lists what the script does
and what these checks cannot prove.

## Install

Requirements: 64-bit Linux (x86-64), `horizon-launcher` (on Arch, `yay -S horizon-launcher-bin`), Python 3.10 or newer and an account that owns Minecraft: Java Edition.

Without cloning the repository, in bash or zsh:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/CaioSeniuk/minecraft-horizon-setup/v1.0.0/install.sh)
```

Or from a clone:

```bash
git clone https://github.com/CaioSeniuk/minecraft-horizon-setup.git
cd minecraft-horizon-setup
./install.sh
```

The script creates a **new instance** and selects it. Your existing instances and worlds are not changed.
At the end, it asks whether it may compile the native mods, which run with your user's permissions.
Sign in to your account in the launcher before that step.

The saved game language is Brazilian Portuguese. You can change it in the game's language options.

## What is included

| Folder | Contents |
|---|---|
| `instance/` | Game settings, the `fps_overlay` mod and the four packs whose licenses allow sharing |
| `fetch_packs.py` | Downloads the other packs and the shaders from their official sources, checks and converts them |
| `native-mods/` | Native mods, kept apart because the launcher's import skips them |

`Reimagined_v1.63.7-horizon-sem-baus.zip` ("sem baús" is Portuguese for "without chests") is a copy of Reimagined
without its chest models and textures, which looked broken in Horizon. To make such a copy yourself, see
[reimagined-horizon-chest-fix](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix).

Not included: worlds, account, server list and map waypoints.

Mods, packs and shaders belong to their authors and follow their own licenses.
If you are the author of one of them and want it removed, open an issue.

## Mods

All of them are enabled and were saved from Horizon `nightly-2026-12-30-66610a2` (Minecraft 26.4.1).

| Mod | Version | What it does | Authors | License |
|---|---|---|---|---|
| [Dynamic Trees](https://playhorizon.dev/mods/dynamictrees) | 0.1.38 | Trees that grow gradually, with branches and trunks of varying thickness | Ferreusveritas, AdLf0208 | MIT |
| [Panda's Falling Tree's](https://playhorizon.dev/mods/fallingtrees) | 0.4.2 | Fells the tree when you cut its trunk | not stated in the mod | GPL-3.0 |
| [YUNG's Better Mineshafts](https://playhorizon.dev/mods/bettermineshafts) | 0.2.2 | Redesigned abandoned mineshafts. They only appear in areas not generated yet | YUNGNICKYOUNG, AdLf0208 | LGPL-3.0 |
| [Just Enough Items for Horizon](https://playhorizon.dev/mods/jei_hzn) | 0.10.12 | Item and recipe list inside the inventory | mezz, Horizon JEI contributors | MIT |
| [Minimap, Worldmap and waypoints reworked](https://playhorizon.dev/mods/minimap_worldmap_waypoints_reworked) | 0.9.2 | Minimap, world map and waypoints | daniliammo, Gurov08ruS | GPL-3.0 |
| [FPS Counter](https://playhorizon.dev/mods/fps_overlay) | 3.0.4 | Shows the frame rate in a corner of the screen | Horizon | MIT |

FPS Counter is in `instance/horizon-mods/`. The other five are native mods, compiled during installation.

## Shaders

| Shader | Version | Status | Saved settings |
|---|---|---|---|
| [Complementary Unbound](https://modrinth.com/shader/complementary-unbound) | r5.10.1 | **Selected** | `AMBIENT_MULT=50`, `BLOOM_STRENGTH=0.10`, `MOTION_BLUR_EFFECT=1`, `SHADOW_SMOOTHING=3`, `shadowDistance=96.0` |
| [Sildur's Vibrant Shaders](https://modrinth.com/shader/sildurs-vibrant-shaders) | v2.03 High | Installed, not selected | `ao_strength=0.5`, `shadowMapResolution=512` |

Main graphics settings: Vulkan, render distance 16, simulation distance 10, 140 fps limit, V-Sync off,
entity and particle culling in synchronous mode. The shader is usually the heaviest load on the graphics card.

## Resource packs

Listed as in the game's menu, from top to bottom. **When two packs change the same file, the higher one wins.**

| # | Pack | Version | What it changes |
|---|---|---|---|
| 1 | Vanilla Experience+ | 2.1 | Improvements and fixes to the default look |
| 2 | [Reimagined](https://modrinth.com/resourcepack/reimagined), copy without chests | 1.63.7 | Block, item and mob models and textures |
| 3 | [Distant Panoramas](https://modrinth.com/resourcepack/distantpanoramas) | 26.4.x | Main menu background |
| 4 | [Enchantment Outlines](https://modrinth.com/resourcepack/glowing-glints) | 2.0.1 | Outline on enchanted items |
| 5 | [Even Better Enchants](https://modrinth.com/resourcepack/even-better-enchants) | 3 | Distinct looks for enchanted books |
| 6 | [Fresh Animations: Extensions](https://modrinth.com/resourcepack/fresh-animations-extensions) | 1.10.3 | Extensions for Fresh Animations |
| 7 | [Fresh Animations](https://modrinth.com/resourcepack/fresh-animations) | 1.11.3 | Mob animations |
| 8 | [Mini Items](https://modrinth.com/resourcepack/mini-items-pack) | 1.10.0 | Item models |
| 9 | [RAY's 3D Rails](https://modrinth.com/resourcepack/rays-3d-rails) | 3.8 | 3D rails |
| 10 | [RAY's 3D Ladders](https://modrinth.com/resourcepack/rays-3d-ladders) | 2.5 | 3D ladders |


### ⚠️ Conflicts

This list comes from comparing the files of each pack, in this order. Only the chest conflict was seen in the game;
the others are the expected effect.

| Conflict | Expected effect | How to solve it |
|---|---|---|
| **Reimagined's chests in Horizon** | With the original pack, the lid floats and the chest body disappears | Use the `sem-baus` copy and do not enable the original with it |
| **Fresh Animations: Extensions' chests** | It also has chest models, which take effect when the copy without chests is used | If chests look broken, disable this pack to test |
| **Reimagined × Fresh Animations** (both packs) | Reimagined replaces the cow, pig, chicken, sheep, skeleton and other models, which may lose their animations | Move both Fresh Animations packs above Reimagined, with Extensions above the main one. Check the chests afterwards |
| **Vanilla Experience+ × RAY's 3D Rails** | All four rail types are replaced, and the 3D rails may not appear | Move RAY's 3D Rails to the top |
| **Reimagined × Distant Panoramas** | The six menu background images are replaced, so Distant Panoramas has no effect | Move Distant Panoramas above Reimagined |
| **Vanilla Experience+ × Enchantment Outlines** | 48 item definitions, such as the bow, swords and tools, are replaced and may lose their outline | Move Enchantment Outlines to the top |
| **Reimagined × Enchantment Outlines** | Four internal item shaders are replaced, which may affect the outline | Move Enchantment Outlines above Reimagined |
| **Enchantment Outlines × Even Better Enchants** | Both change the enchanted book, and the Enchantment Outlines one wins | Move Even Better Enchants up if you prefer its books |
| **Vanilla Experience+ × Reimagined** | 539 files in common, including textures, models and translations. Vanilla Experience+ wins | Nothing to do, unless you prefer Reimagined's look |

Fresh Animations: Extensions also replaces Fresh Animations files. That is expected: it is an extension and must stay above.

## Converted with Horizon Translator

[Horizon Translator](https://github.com/merenotnoonereal/Horizon-Translator) 1.0.10 adapts mods, packs and shaders made for
Minecraft: Java Edition to Horizon. These files are conversions:

| File | Version | Where it comes from |
|---|---|---|
| [`Reimagined_v1.63.7-horizon-sem-baus.zip`](https://github.com/CaioSeniuk/reimagined-horizon) | 1.63.7 | Converted on your computer, then stripped of its broken chests by [reimagined-horizon-chest-fix](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix) |
| [`Vanilla_Experience+_v2.1-horizon.zip`](https://github.com/CaioSeniuk/vanilla-experience-plus-horizon) | 2.1 | Converted on your computer |
| [`RAYs_3D_Rails_v3.8-horizon.zip`](https://github.com/CaioSeniuk/rays-3d-rails-horizon) | 3.8 | In this repository (MIT); only `pack.mcmeta` changed |
| [`RAYs_3D_Ladders_v2.5-horizon.zip`](https://github.com/CaioSeniuk/rays-3d-ladders-horizon) | 2.5 | In this repository (MIT); only `pack.mcmeta` changed |
| `ComplementaryUnbound_r5.10.1-horizon.zip` | r5.10.1 | Converted on your computer by the tool in Horizon Translator |
| `Sildur-s-Vibrant-Shaders-v2.03-High-horizon.zip` | v2.03 High | Converted on your computer by the tool in Horizon Translator |

**No mod here was converted.** All six come ready-made from the Horizon registry.

## Tests

```bash
./tests/run.sh
```

## License

Code in this repository is under the [MIT license](LICENSE). It does not cover the game, mods, packs or shaders, which
belong to their authors.
