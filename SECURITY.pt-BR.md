# Segurança

[English](SECURITY.md)

Você não precisa confiar em nós. Esta página mostra como conferir o repositório antes de executar qualquer coisa
e deixa claro o que as verificações não conseguem provar.

## Confira você mesmo

1. **Leia o script.** O [`install.sh`](install.sh) é curto, comentado e não está ofuscado.
2. **Baixe primeiro e execute depois**, em vez de mandar direto para o bash:

   ```bash
   git clone https://github.com/CaioSeniuk/minecraft-horizon-setup.git
   cd minecraft-horizon-setup
   less install.sh
   python3 verify.py
   ./install.sh
   ```

   Assim, o `install.sh` usa os arquivos que você acabou de conferir e não baixa o repositório de novo.
3. **Veja as verificações públicas.** O [GitHub Actions](https://github.com/CaioSeniuk/minecraft-horizon-setup/actions/workflows/verify.yml)
   roda o ShellCheck, os testes e o `verify.py` nas máquinas do GitHub a cada mudança e toda semana. Os registros são públicos.

## O que o `verify.py` faz

Ele só lê arquivos e baixa dados oficiais. Não instala nem altera nada.

| Resultado | Significado |
|---|---|
| `OK` | Idêntico, byte a byte, ao arquivo do registro público do Horizon ou do Modrinth |
| `CHANGED` | Convertido para o Horizon ou editado; mostra quantos arquivos diferem do download oficial |
| `UNKNOWN` | Não há arquivo oficial para comparar |
| `FAIL` | Fora do registro, revogado por ele, ou pacote com programas dentro. O comando termina com erro |

Um arquivo renomeado conta como um adicionado e um removido. `CHANGED` e `UNKNOWN` não provam que o arquivo é seguro. Pacotes e shaders contêm imagens, sons, textos e código de
shader, e o `verify.py` falha se encontrar um programa dentro de um deles.

## O que o `install.sh` faz

- Baixa este repositório do GitHub para uma pasta temporária, apagada no fim, quando executado sem clone
- Chama o `horizon-launcher` para baixar a versão fixada do Horizon, criar uma instância **nova** e selecioná-la
- Roda o `fetch_packs.py`, que baixa os pacotes restritos e os shaders do Modrinth, três conversores dos nossos repositórios
  e o Horizon Translator da página dele no GitHub. Cada download é fixado por SHA-512; um arquivo diferente interrompe a
  instalação. O conversor de shaders do Horizon Translator é um programa de terceiros que roda no seu computador
- Copia os mods nativos para essa instância
- Pergunta antes de compilar os mods nativos; a resposta padrão é **não**

Ele não usa `sudo`, não lê senhas nem contas, não envia dados, não inicia com o sistema e não altera instâncias e mundos
existentes. O login do Minecraft acontece só no `horizon-launcher`.

## O que isto não prova

- **Mods nativos são código de terceiros que roda com as permissões do seu usuário, sem isolamento.** Bater com o registro
  do Horizon prova que não os alteramos, não que são inofensivos. O código-fonte está dentro de cada `.hmod`, que é um
  arquivo zip. Na dúvida, responda **N** quando o script perguntar.
- O `verify.py` cobre os arquivos deste repositório. Os baixados são conferidos por SHA-512 durante a instalação.
- Nenhuma verificação automática prova que um software não tem código malicioso.
- O `horizon-launcher` e o Horizon são projetos separados, não cobertos aqui.

## Relatar um problema

[Abra uma issue](https://github.com/CaioSeniuk/minecraft-horizon-setup/issues).
