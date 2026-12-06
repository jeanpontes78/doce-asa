# 4. Resolução DNS e Auditoria de Logs

Fundamentos e operação prática do sistema de nomes de domínio integrado ao Active Directory, seguidos pela arquitetura de coleta, monitoramento e análise de eventos do sistema com Syslog.

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} 🌐 Fundamentos do Protocolo DNS
:link: dns
:link-type: doc

Hierarquia de nomes, tipos de registros (A, AAAA, CNAME, MX), cache, TTL e resolução recursiva.
+++
{badge}`Aula 24/10,bg-primary`
:::

:::{grid-item-card} 🛠️ DNS na Prática (`samba-tool`)
:link: dns-samba-tool
:link-type: doc

Criação, consulta e manutenção de zonas e registros de recursos diretamente no Samba-AD-DC.
+++
{badge}`Aula 04/11,bg-success`
:::

:::{grid-item-card} 📋 Protocolo Syslog e Análise de Logs
:link: syslog-auditoria
:link-type: doc

Geração, coleta centralizada e diagnóstico de eventos de serviços no Alpine Linux e Debian 13.
+++
{badge}`Aulas 14/11 e 18/11,bg-warning`
:::

::::

:::{toctree}
:maxdepth: 2
:hidden:

dns
dns-samba-tool
syslog-auditoria
:::