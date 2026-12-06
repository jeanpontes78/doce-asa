(alpine)=
# Alpine: Instalação do Sistema Alpine Linux

Guia de implantação do **Alpine Linux** em máquina virtual utilizando o **Virt-Manager (KVM/libvirt)** sobre uma máquina hospedeira com **Debian 13**.

---

## 1. Pré-requisitos e Downloads

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 💿 Imagem ISO Oficial

Baixe a versão **Standard** ou **Virtual** (`x86_64`) diretamente do portal oficial do projeto Alpine Linux.
+++
{badge}`Download ISO,bg-info` [↗️ Acessar site](https://alpinelinux.org/downloads/){target="_blank" rel="noopener"}
:::

:::{grid-item-card} 🖥️ Ambiente KVM / Libvirt

Documentação oficial do Debian para instalação e configuração do hipervisor KVM e do gerenciador Virt-Manager no Host.
+++
{badge}`Wiki Debian,bg-secondary` [↗️ Consultar guia](https://wiki.debian.org/KVM){target="_blank" rel="noopener"}
:::

::::

---

## 2. Fluxo do Processo de Instalação

```{mermaid}
flowchart TD
    A[Baixar ISO do Alpine Linux no navegador] --> B{KVM e virt-manager instalados no Debian?}
    B -->|Não| C[Instalar pacotes KVM/Libvirt, adicionar usuário aos grupos e relogar]
    B -->|Sim| D[Criar e iniciar VM no virt-manager]
    C --> D
    D --> E[Logar como root e executar setup-alpine]
    E --> F[Reiniciar sistema com reboot]
    F --> G[Validar sistema instalado: os-release, free -h e df -h]
```

---

## 3. Comandos de Preparação e Instalação

```{note}
As **linhas 1 a 4** em destaque referem-se à instalação do **KVM/Libvirt no Host (Debian 13)**, caso ainda não esteja configurado. Os demais comandos são executados após iniciar a VM do Alpine.
```

```{literalinclude} ./inc/inst-alpine.txt
:linenos:
:emphasize-lines: 1-4
:caption: Comandos no terminal — Preparação do Host e Instalação do Alpine Linux.
:name: cod-ins-alp
```

---

## 4. Demonstração em Vídeo

Acompanhe abaixo a execução prática de todas as etapas descritas neste roteiro:

```{youtube} YHykmxo5exg
:width: 100%
:aspect: 16:9
```