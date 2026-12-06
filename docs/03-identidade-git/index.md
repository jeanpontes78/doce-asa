# 3. Diretório Active Directory e Git Interno

Neste módulo exploramos a centralização de identidade em redes corporativas com **Samba-AD-DC**, gestão de contas, ingresso de estações Linux no domínio e integração LDAP/LDAPS com servidor **Gitea**.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 🏛️ Controlador de Domínio Samba-AD-DC
:link: samba-ad-dc
:link-type: doc

Provisionamento de domínio Active Directory, estrutura Kerberos e validação de serviços de diretório.
+++
{badge}`Aula 29/09,bg-primary`
:::

:::{grid-item-card} 🦊 Servidor Git (Gitea + LDAP/AD)
:link: gitea
:link-type: doc

Implantação do Gitea com PostgreSQL, proxy reverso Nginx e autenticação integrada ao Active Directory.
+++
{badge}`Aula 07/10,bg-success`
:::

:::{grid-item-card} 👥 Usuários e Grupos no Samba AD
:link: usuarios-grupos
:link-type: doc

Administração de objetos, Unidades Organizacionais (OUs) e políticas de acesso via `samba-tool`.
+++
{badge}`Aula 14/10,bg-warning`
:::

:::{grid-item-card} 🔗 Ingresso de Clientes no Domínio
:link: ingressar-dominio
:link-type: doc

Configuração de máquinas Debian 13 e Alpine Linux para autenticação centralizada no domínio AD.
+++
{badge}`Aula 16/10,bg-info`
:::

::::

:::{toctree}
:maxdepth: 2
:hidden:

samba-ad-dc
gitea
usuarios-grupos
ingressar-dominio
:::