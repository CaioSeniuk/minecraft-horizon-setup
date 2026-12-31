# minecraft-horizon-setup

[English](README.md) | **Português (Brasil)**

> [!IMPORTANT]
> **SOMENTE PARA O HORIZON.** Todos os mods, pacotes de textura, shaders e configurações daqui são para o [Horizon](https://playhorizon.dev), a reimplementação do Minecraft: Java Edition em
> Rust. **Não** são para o Minecraft original, Fabric, Forge, NeoForge ou Bedrock, e não foram testados neles.
>
> **Versão do jogo:** Minecraft **26.4.1**, no Horizon `nightly-2026-12-30-66610a2`.

Minha configuração do [Horizon](https://playhorizon.dev): mods, pacotes de textura, shaders e opções do jogo.

![Pôr do sol ao lado de uma casa de pedra](docs/screenshots/sunset.jpg)

| Selva | Lago |
|---|---|
| ![Selva com o sol atrás da montanha](docs/screenshots/jungle.jpg) | ![Lago entre montanhas](docs/screenshots/lake.jpg) |

## É seguro?

[![Verify](https://github.com/CaioSeniuk/minecraft-horizon-setup/actions/workflows/verify.yml/badge.svg)](https://github.com/CaioSeniuk/minecraft-horizon-setup/actions/workflows/verify.yml)

Não acredite só na nossa palavra. Clone o repositório, leia o `install.sh` e rode `python3 verify.py`, que compara cada mod,
pacote e shader com a fonte oficial sem instalar nada. O [SECURITY.pt-BR.md](SECURITY.pt-BR.md) lista o que o script faz
e o que essas verificações não provam.

## Instalar

Requisitos: Linux de 64 bits (x86-64), `horizon-launcher` (no Arch, `yay -S horizon-launcher-bin`), Python 3.10 ou mais novo e uma conta com Minecraft: Java Edition.

Sem clonar o repositório, em bash ou zsh:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/CaioSeniuk/minecraft-horizon-setup/v1.0.0/install.sh)
```

Ou a partir de um clone:

```bash
git clone https://github.com/CaioSeniuk/minecraft-horizon-setup.git
cd minecraft-horizon-setup
./install.sh
```

O script cria uma **instância nova** e a seleciona. As instâncias e os mundos que já existem não são alterados.
No fim, ele pergunta se pode compilar os mods nativos, que rodam com as suas permissões.
Para isso, entre antes na sua conta pelo launcher.
As mensagens do script são em inglês: responda `y` para compilar.

O idioma do jogo salvo é o português do Brasil. Dá para mudar nas opções de idioma do jogo.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `instance/` | Opções do jogo, o mod `fps_overlay` e os quatro pacotes cuja licença permite compartilhar |
| `fetch_packs.py` | Baixa os outros pacotes e os shaders das fontes oficiais, confere e converte |
| `native-mods/` | Mods nativos. Ficam separados porque a importação do launcher os ignora |

`Reimagined_v1.63.7-horizon-sem-baus.zip` é uma cópia do Reimagined sem os modelos e texturas de baú,
que apareciam quebrados no Horizon. Para gerar essa cópia, veja
[reimagined-horizon-chest-fix](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix).

Não estão incluídos: mundos, conta, lista de servidores e pontos marcados no mapa.

Mods, pacotes e shaders pertencem aos seus autores e seguem as licenças de cada um.
Se você é autor de algum deles e quer que ele saia daqui, abra uma issue.

## Mods

Todos estão ativos e foram salvos do Horizon `nightly-2026-12-30-66610a2` (Minecraft 26.4.1).

| Mod | Versão | O que faz | Autores | Licença |
|---|---|---|---|---|
| [Dynamic Trees](https://playhorizon.dev/mods/dynamictrees) | 0.1.38 | Árvores que crescem de forma gradual, com galhos e troncos de várias espessuras | Ferreusveritas, AdLf0208 | MIT |
| [Panda's Falling Tree's](https://playhorizon.dev/mods/fallingtrees) | 0.4.2 | Derruba a árvore ao cortar o tronco | não informado no mod | GPL-3.0 |
| [YUNG's Better Mineshafts](https://playhorizon.dev/mods/bettermineshafts) | 0.2.2 | Minas abandonadas refeitas. Só aparecem em áreas ainda não geradas | YUNGNICKYOUNG, AdLf0208 | LGPL-3.0 |
| [Just Enough Items for Horizon](https://playhorizon.dev/mods/jei_hzn) | 0.10.12 | Lista de itens e receitas dentro do inventário | mezz, Horizon JEI contributors | MIT |
| [Minimap, Worldmap and waypoints reworked](https://playhorizon.dev/mods/minimap_worldmap_waypoints_reworked) | 0.9.2 | Minimapa, mapa do mundo e pontos marcados | daniliammo, Gurov08ruS | GPL-3.0 |
| [FPS Counter](https://playhorizon.dev/mods/fps_overlay) | 3.0.4 | Mostra o fps no canto da tela | Horizon | MIT |

O FPS Counter fica em `instance/horizon-mods/`. Os outros cinco são mods nativos, compilados na instalação.

## Shaders

| Shader | Versão | Estado | Ajustes salvos |
|---|---|---|---|
| [Complementary Unbound](https://modrinth.com/shader/complementary-unbound) | r5.10.1 | **Selecionado** | `AMBIENT_MULT=50`, `BLOOM_STRENGTH=0.10`, `MOTION_BLUR_EFFECT=1`, `SHADOW_SMOOTHING=3`, `shadowDistance=96.0` |
| [Sildur's Vibrant Shaders](https://modrinth.com/shader/sildurs-vibrant-shaders) | v2.03 High | Instalado, não selecionado | `ao_strength=0.5`, `shadowMapResolution=512` |

Opções gráficas principais: Vulkan, renderização 16, simulação 10, limite de 140 fps, V-Sync desligado,
ocultação de entidades e partículas em modo síncrono. O maior peso na placa de vídeo costuma ser o shader.

## Pacotes de textura

Ordem do menu do jogo, de cima para baixo. **Quando dois pacotes mudam o mesmo arquivo, vale o que está mais acima.**

| # | Pacote | Versão | O que muda |
|---|---|---|---|
| 1 | Vanilla Experience+ | 2.1 | Melhorias e correções no visual padrão |
| 2 | [Reimagined](https://modrinth.com/resourcepack/reimagined), cópia sem baús | 1.63.7 | Modelos e texturas de blocos, itens e mobs |
| 3 | [Distant Panoramas](https://modrinth.com/resourcepack/distantpanoramas) | 26.4.x | Fundo do menu principal |
| 4 | [Enchantment Outlines](https://modrinth.com/resourcepack/glowing-glints) | 2.0.1 | Contorno em itens encantados |
| 5 | [Even Better Enchants](https://modrinth.com/resourcepack/even-better-enchants) | 3 | Livros encantados com visual próprio |
| 6 | [Fresh Animations: Extensions](https://modrinth.com/resourcepack/fresh-animations-extensions) | 1.10.3 | Extensões do Fresh Animations |
| 7 | [Fresh Animations](https://modrinth.com/resourcepack/fresh-animations) | 1.11.3 | Animações dos mobs |
| 8 | [Mini Items](https://modrinth.com/resourcepack/mini-items-pack) | 1.10.0 | Modelos de itens |
| 9 | [RAY's 3D Rails](https://modrinth.com/resourcepack/rays-3d-rails) | 3.8 | Trilhos em 3D |
| 10 | [RAY's 3D Ladders](https://modrinth.com/resourcepack/rays-3d-ladders) | 2.5 | Escadas de mão em 3D |


### ⚠️ Conflitos

A lista vem da comparação dos arquivos de cada pacote, nesta ordem. Só o conflito dos baús foi visto no jogo;
os outros são o efeito esperado.

| Conflito | Efeito esperado | Como resolver |
|---|---|---|
| **Baús do Reimagined no Horizon** | Com o pacote original, a tampa flutua e o corpo do baú some | Use a cópia `sem-baus` e não ative o original junto |
| **Baús do Fresh Animations: Extensions** | Ele também traz modelos de baú, que valem quando a cópia sem baús é usada | Se o baú aparecer quebrado, desative esse pacote para testar |
| **Reimagined × Fresh Animations** (os dois pacotes) | O Reimagined substitui os modelos de vaca, porco, galinha, ovelha, esqueleto e outros, que podem perder as animações | Suba os dois Fresh Animations para cima do Reimagined, com o Extensions acima do principal. Confira os baús depois |
| **Vanilla Experience+ × RAY's 3D Rails** | Os quatro tipos de trilho são substituídos, e os trilhos 3D podem não aparecer | Suba o RAY's 3D Rails para o topo |
| **Reimagined × Distant Panoramas** | As seis imagens do fundo do menu são substituídas, e o Distant Panoramas fica sem efeito | Suba o Distant Panoramas para cima do Reimagined |
| **Vanilla Experience+ × Enchantment Outlines** | 48 definições de itens, como arco, espadas e ferramentas, são substituídas e podem perder o contorno | Suba o Enchantment Outlines para o topo |
| **Reimagined × Enchantment Outlines** | Quatro shaders internos de itens são substituídos, o que pode afetar o contorno | Suba o Enchantment Outlines para cima do Reimagined |
| **Enchantment Outlines × Even Better Enchants** | Os dois mudam o livro encantado, e vale o do Enchantment Outlines | Suba o Even Better Enchants se preferir os livros dele |
| **Vanilla Experience+ × Reimagined** | 539 arquivos em comum, entre texturas, modelos e traduções. Vale o Vanilla Experience+ | Nenhuma ação, a menos que prefira o visual do Reimagined |

O Fresh Animations: Extensions também substitui arquivos do Fresh Animations, mas isso é esperado: ele é uma extensão e deve ficar acima.

## Convertidos com o Horizon Translator

O [Horizon Translator](https://github.com/merenotnoonereal/Horizon-Translator) 1.0.10 adapta para o Horizon mods, pacotes e
shaders feitos para o Minecraft: Java Edition. Estes arquivos são conversões:

| Arquivo | Versão | De onde vem |
|---|---|---|
| [`Reimagined_v1.63.7-horizon-sem-baus.zip`](https://github.com/CaioSeniuk/reimagined-horizon) | 1.63.7 | Convertido no seu computador e sem os baús quebrados, pelo [reimagined-horizon-chest-fix](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix) |
| [`Vanilla_Experience+_v2.1-horizon.zip`](https://github.com/CaioSeniuk/vanilla-experience-plus-horizon) | 2.1 | Convertido no seu computador |
| [`RAYs_3D_Rails_v3.8-horizon.zip`](https://github.com/CaioSeniuk/rays-3d-rails-horizon) | 3.8 | Neste repositório (MIT); só o `pack.mcmeta` mudou |
| [`RAYs_3D_Ladders_v2.5-horizon.zip`](https://github.com/CaioSeniuk/rays-3d-ladders-horizon) | 2.5 | Neste repositório (MIT); só o `pack.mcmeta` mudou |
| `ComplementaryUnbound_r5.10.1-horizon.zip` | r5.10.1 | Convertido no seu computador pela ferramenta do Horizon Translator |
| `Sildur-s-Vibrant-Shaders-v2.03-High-horizon.zip` | v2.03 High | Convertido no seu computador pela ferramenta do Horizon Translator |

**Nenhum mod daqui foi convertido.** Os seis vêm prontos do registro do Horizon.

## Testes

```bash
./tests/run.sh
```

## Licença

O código deste repositório está sob a [licença MIT](LICENSE). Ela não cobre o jogo, os mods, os pacotes nem os shaders, que
pertencem aos seus autores.
