# Miraculous: Rise of the Sphinx — Tradução PT-BR

**Tradução PT-BR: Flash21** · versão 1.0 · para a versão Steam do jogo

## Baixar

👉 **[Baixe o instalador na página de Releases](https://github.com/Flash2021/Miraculous-PTBR/releases/latest)** (`Miraculous_Traducao_PTBR_v1.0.exe`).

1. Feche o jogo.
2. Execute o instalador. Ele encontra o jogo sozinho (ou selecione o `MiraculousRiseOfTheSphinx.exe` na pasta do jogo).
3. Abra o jogo pela Steam. O jogo não tem menu de idioma: ele usa o idioma escolhido na Steam. Se aparecer outro idioma, deixe o jogo em **inglês** na Steam (Propriedades > Idioma); o português ocupa o lugar do inglês.

Se a Steam restaurar os arquivos do jogo, é só executar o instalador de novo. Para remover, desinstale pelo Windows (Configurações > Aplicativos). Mais detalhes no [LEIAME](instalador/LEIAME.txt).

## Sobre a tradução

Tradução completa para português do Brasil, feita a partir do **francês**, o idioma original da série (o inglês serviu só de apoio), com os nomes usados no Brasil (Sr. Pombo, Lobipai…).

- Menus, opções, controles, pausa e créditos
- Falas e legendas de todas as cenas, conversas com os amigos e falas durante as fases
- Missões, tutoriais, quiz do Gamer, biografias, figurinhas e loja do Mestre Fu
- Imagens com texto, nas fontes e cores originais: manchete do celular, placa "OPERAÇÃO PARIS LIMPA!", quadros das fases (SR. POMBO, LOBIPAI, AMEAÇA SUBTERRÂNEA, A ASCENSÃO DO SPHINX), cartaz do Sr. Pombo e as telas "FALHA NO SISTEMA" e "FIM DE JOGO" do Gamer

As vozes continuam em inglês ou francês, como você escolher nas opções. Continuam no original: o aviso legal e os logotipos da abertura, o logotipo do jogo, as placas e lojas do cenário de Paris (que já são em francês), o nome DÉCIREBELLE no quadro da fase e o que a Steam mostra fora do jogo.

![Amostra da tradução no jogo](docs/amostra.jpg)

![Placa da abertura: original e tradução](docs/comparacao/tex_opening_cinematic_props_01_alb.jpg)

![Quadros das fases: original e tradução](docs/comparacao/tex_prop_activatorPicture_atlas.jpg)

## Apoie o tradutor

A tradução é **gratuita**. Se ela te ajudou e você quiser apoiar o trabalho (totalmente opcional):

**LivePix: https://livepix.gg/flash21**

<img src="apoio_livepix.png" alt="QR code do LivePix de Flash21" width="220">

## O que tem neste repositório

| Pasta | Conteúdo |
|---|---|
| `traducao/` | `pt.tsv` (a tradução: `id` e português) e `original_en_fr.tsv` (inglês dos EUA, inglês britânico e francês originais) |
| `imagens/` | Texturas com texto: `original/` e `pt/` (PNG) |
| `docs/` | Amostra no jogo e comparações original x tradução |
| `ferramentas/` | Scripts Python (leitura e gravação do banco de textos `texts_db`, varredura e troca de texturas nos pacotes Addressables, criação de cada imagem, montagem e teste do instalador) |
| `instalador/` | Script do Inno Setup, LEIAME e imagens do instalador |

Encontrou um erro? Abra uma *issue* dizendo onde aparece e como está.

## Como gerar a tradução a partir do código

Requer Python 3.12 com UnityPy, fontTools, Pillow, numpy e opencv-python, e o jogo instalado **sem** a tradução. Execute na pasta do repositório.

0. `python ferramentas/copia_originais.py "<pasta do jogo>"` — copia para `backup/` o `resources.assets` e, em `backup/bundles/`, os 6 pacotes das imagens, conferindo o SHA-1 de cada um com o guardado em `instalador/Miraculous_PTBR.iss`.
1. `mkdir -p texto saida && cp traducao/pt.tsv texto/pt.tsv` e `python ferramentas/build.py saida/resources.assets` — grava a tradução no banco de textos, nos espaços do inglês.
2. `python ferramentas/imagens.py` — grava as 6 imagens de `imagens/pt/` nos pacotes (mesmo formato e mips), em `saida/`. Para refazer uma imagem do zero, cada `*_tex.py` gera o PNG a partir do original (as fontes usadas — Anton, Lilita One, Bebas Neue, Montserrat, Bungee, Creepster, Lobster Two, URW Classico — não estão incluídas: ponha-as em `fontes/` ou `analise/`).
3. `python ferramentas/monta_instalador.py` — copia `saida/` para `instalador/arquivos/` e atualiza os SHA-1 no `.iss`.
4. Compile `instalador/Miraculous_PTBR.iss` no Inno Setup 6 (`/DTeste` gera `teste.exe`; `ferramentas/testa.sh` testa instalar, reinstalar e desinstalar numa cópia do jogo em `teste/jogo`).

Para voltar ao original, desinstale ou use "Verificar integridade dos arquivos" na Steam.

## Aviso

Tradução feita por fã, gratuita e sem vínculo com as empresas detentoras do jogo e da série.
Os direitos do jogo, dos textos originais e das imagens originais pertencem à ZAG, à Method Animation, à Magic Pockets e à GameMill Entertainment.
Este repositório não contém o jogo: é preciso ter a versão Steam original.
