# horizon-setup

Minha configuração do [Horizon](https://playhorizon.dev): mods, pacotes de textura, shaders e opções do jogo.

![Pôr do sol ao lado de uma casa de pedra](docs/prints/por-do-sol.jpg)

| Selva | Lago |
|---|---|
| ![Selva com o sol atrás da montanha](docs/prints/selva.jpg) | ![Lago entre montanhas](docs/prints/lago.jpg) |

## Instalar

Requisitos: `horizon-launcher` (no Arch, `yay -S horizon-launcher-bin`), Python 3 e uma conta com Minecraft: Java Edition.

```bash
gh repo clone CaioSeniuk/horizon-setup
cd horizon-setup
./install.sh
```

O script cria uma **instância nova** e a seleciona. As instâncias e os mundos que já existem não são alterados.
No fim, ele pergunta se pode compilar os mods nativos, que rodam com as suas permissões.
Para isso, entre antes na sua conta pelo launcher.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `instance/` | Opções do jogo, pacotes de textura, shaders e o mod `fps_overlay` |
| `native-mods/` | Mods nativos. Ficam separados porque a importação do launcher os ignora |

`Reimagined_v1.63.7-horizon-sem-baus.zip` é uma cópia do Reimagined sem os modelos e texturas de baú,
que apareciam quebrados no Horizon.

Não estão incluídos: mundos, conta, lista de servidores e pontos marcados no mapa.

Mods, pacotes e shaders pertencem aos seus autores. Mantenha este repositório privado.

## Testes

```bash
./tests/run.sh
```
