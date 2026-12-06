# 1. Virtualização e Sistemas Base

Este módulo reúne os fundamentos de virtualização com **KVM / Virt-Manager**, configuração de interfaces de rede e a instalação comentada dos sistemas operacionais que servirão de base para todos os laboratórios da disciplina.

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} 🌐 Tipos de Adaptadores de Rede
:link: adapt
:link-type: doc

Comparativo técnico entre Bridged, NAT, Host-Only e Internal Network no Virt-Manager.
+++
{badge}`Redes KVM,bg-primary`
:::

:::{grid-item-card} 🏔️ Instalação do Alpine Linux
:link: alpine
:link-type: doc

Roteiro passo a passo, fluxograma e vídeo de implantação da VM Alpine Linux.
+++
{badge}`Aula 19/08,bg-info`
:::

:::{grid-item-card} 🌀 Debian 13 & Ubuntu 26.04
:link: debian-ubuntu
:link-type: doc

Instalação comentada como servidor e configuração de rede estática comparada.
+++
{badge}`Aulas 12/08 e 19/08,bg-danger`
:::

::::

:::{toctree}
:maxdepth: 2
:hidden:

adapt
alpine
deb-ubu
:::