# Administração de Sistemas Abertos (ASA 2026.2)

Material didático, laboratórios guiados e referências técnicas para implantação e administração de infraestrutura de redes utilizando **Alpine Linux** e **Debian 13**.

## Mapa de Módulos da Disciplina

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 🖥️ 1. Virtualização e Sistemas Base
:link: 01-fundamentos-vm/index
:link-type: doc

Configuração de redes no Virt-Manager (KVM) e instalação do Alpine Linux, Debian 13 e Ubuntu Server 26.04.
+++
{badge}`Agosto 2026,bg-primary`
:::

:::{grid-item-card} 🌐 2. Serviços Essenciais e Firewall
:link: 02-servicos-base/index
:link-type: doc

Implantação comparada (Alpine vs. Debian 13) de SSH, HTTP, RDP, gerenciamento de daemons e regras de firewall.
+++
{badge}`Setembro 2026,bg-success`
:::

:::{grid-item-card} 🔐 3. Diretório AD e Controle de Versão
:link: 03-identidade-git/index
:link-type: doc

Controlador de domínio Samba-AD-DC, ingresso de clientes Linux no domínio e autenticação LDAP/LDAPS no Gitea.
+++
{badge}`Setembro / Outubro 2026,bg-warning`
:::

:::{grid-item-card} 📡 4. Resolução DNS e Auditoria de Logs
:link: 04-dns-logs/index
:link-type: doc

Arquitetura DNS, gerenciamento de zonas via `samba-tool` e coleta centralizada de eventos com Syslog.
+++
{badge}`Outubro / Novembro 2026,bg-info`
:::

::::

:::{toctree}
:maxdepth: 2
:hidden:
:caption: Conteúdo Programático

01-fundamentos-vm/index
02-servicos-base/index
03-identidade-git/index
04-dns-logs/index
05-meta-projeto/index
:::