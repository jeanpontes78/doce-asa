# Sphinx: Recursos Práticos em Markdown (.md)
Aqui estão exemplos práticos de como estruturar seus arquivos .md usando o MyST para tornar a leitura dinâmica e visualmente rica:

## 1. Abas de Código (Tabbed Content)
Ideal para mostrar comandos em diferentes sistemas operacionais ou linguagens:

Markdown
::::{tab-set}

:::{tab-item} Debian / Ubuntu
```bash
sudo apt update && sudo apt install build-essential
```
:::

:::{tab-item} Alpine
```bash
apk update && apk add build-base
```
:::

::::
## 2. Cards e Grids (Organização Visual)
Substitua listas longas por painéis visuais:

Markdown
::::{grid} 1 2 2 3
:gutter: 3

:::{grid-item-card} ⛰️ Instalação do Alpine
:link: https://www.youtube.com/watch?v=YHykmxo5exg
:link-type: https://www.youtube.com/watch?v=YHykmxo5exg

Confira a instalação simples e rápida do Alpine Linux
:::

:::{grid-item-card} 📚 Guias Práticos
:link: guias/index
:link-type: doc

Confira tutoriais passo a passo para integração avançada.
:::

::::
## 3. Chamadas Visuais (Admonitions)
Destaque avisos, dicas e notas importantes:

Markdown
```{note}
Esta é uma dica importante sobre a configuração do seu ambiente.
```

```{warning}
Certifique-se de ativar o ambiente virtual antes de executar os comandos `uv`.
```

```{seealso}
Confira a documentação oficial do [Sphinx Book Theme](https://sphinx-book-theme.readthedocs.io/).
```
## 4. Diagramas e Fluxogramas (Mermaid)
Crie diagramas diretamente no Markdown sem precisar de imagens externas:

Markdown
```{mermaid}
graph TD
    A[Início: Arquivo .md] --> B[MyST Parser]
    B --> C[Sphinx Engine]
    C --> D[Sphinx Book Theme]
    D --> E[Página HTML Interativa]
```