# 2. Serviços Essenciais e Firewall

Este módulo apresenta a implantação paralela (**Alpine Linux** vs. **Debian 13**) dos serviços fundamentais de rede, gerenciamento de daemons e controle de tráfego por firewall.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 🔐 Servidor SSH
:link: ssh
:link-type: doc

Acesso remoto seguro, endurecimento (*hardening*) de configurações e validação de logs no OpenSSH.
+++
{badge}`Aulas 09/09 e 16/09,bg-primary`
:::

:::{grid-item-card} 🌍 Servidores Web (HTTP/HTTPS)
:link: http
:link-type: doc

Implantação e configuração de Virtual Hosts com Nginx e Apache2 comparados entre Alpine e Debian 13.
+++
{badge}`Aulas 09/09 e 16/09,bg-success`
:::

:::{grid-item-card} 🖥️ Acesso Gráfico Remoto (RDP)
:link: rdp
:link-type: doc

Configuração de ambiente gráfico leve e servidor XRDP para acesso remoto via protocolo RDP.
+++
{badge}`Aulas 09/09 e 16/09,bg-info`
:::

:::{grid-item-card} 🛡️ Daemons e Firewall Linux
:link: firewall-servicos
:link-type: doc

Gerenciamento de serviços (OpenRC vs. Systemd) e filtragem de pacotes com UFW e nftables.
+++
{badge}`Aula 23/09,bg-warning`
:::

::::

:::{toctree}
:maxdepth: 2
:hidden:

ssh
http
rdp
fwl-serv
:::