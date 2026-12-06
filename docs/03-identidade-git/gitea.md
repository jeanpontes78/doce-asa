# GITEA: Implantação do Gitea com Integração Active Directory (AD) no Alpine Linux

## 1. Visão Geral e Arquitetura

### 1.1 Objetivo
Prover um guia completo para implantação de um servidor de repositórios Git interno leve, performático e centralizado utilizando **Gitea** sobre **Alpine Linux 3.23.x**, integrado ao **Active Directory (AD)** para autenticação única (Single Sign-On / Directory Integration).

### 1.2 Por que Gitea + Alpine Linux?
- **Consumo Mínimo de Recursos:** O Alpine Linux combinado com o binário compilado em Go do Gitea consome menos de 150 MB de memória RAM em IDLE.
- **Segurança:** Alpine utiliza `musl libc` e `busybox` com uma superfície de ataque extremamente reduzida.
- **Suporte Corporativo:** Integração nativa com LDAP/AD, SSH sobre Git, LFS (Large File Storage) e suporte a bancos relacionais como PostgreSQL.

### 1.3 Fluxo de Autenticação

```text
┌─────────────────────────────────────────────────────────┐
│ Servidor Alpine Linux (192.168.100.200)                 │
│                                                         │
│  ┌────────────────┐        ┌──────────────────────┐     │
│  │  Gitea Engine  │◄──────►│  PostgreSQL 17       │     │
│  │  (Porta 3000)  │        │  (Porta 5432 / Local)│     │
│  └────────┬───────┘        └──────────────────────┘     │
│           │                                             │
│           │ OpenRC (supervise-daemon)                   │
│           ▼                                             │
│  ┌────────────────┐        ┌──────────────────────┐     │
│  │ /etc/gitea/    │        │ /var/lib/gitea/      │     │
│  │ app.ini        │        │ repos, data, custom  │     │
│  └────────────────┘        └──────────────────────┘     │
└─────────────────────────────────────────────────────────┘
           │
           │ Bind LDAP (389) / LDAPS (636)
           ▼
┌─────────────────────────────────────────────────────────┐
│ Controlador de Domínio Active Directory                 │
│ IP: 192.168.100.10 | Domínio: empresa.local             │
│                                                         │
│ Estrutura LDAP:                                         │
│ DC=empresa,DC=local                                     │
│  ├── CN=Users                                           │
│  │   └── CN=svc_gitea_ldap (Conta de Serviço Read-Only) │
│  ├── OU=Usuarios                                        │
│  │   └── CN=carlosgomes (sAMAccountName)                │
│  └── OU=Grupos                                          │
│      └── CN=Gitea_Admins (Grupo Administrativo)         │
└─────────────────────────────────────────────────────────┘
```

---

## 2. Pré-requisitos e Topologia

### 2.1 Especificações do Ambiente

| Parâmetro | Requisito Mínimo | Recomendado (Produção) |
| :--- | :--- | :--- |
| **Sistema Operacional** | Alpine Linux 3.23.x (x86_64) | Alpine Linux 3.23.x LTS |
| **Memória RAM** | 512 MB | 2 GB + |
| **Armazenamento** | 5 GB | 50 GB+ (SSD/NVMe) |
| **Endereço IP Gitea** | `192.168.100.200` | `192.168.100.200` |
| **Controlador AD** | `192.168.100.10` | `192.168.100.10` |
| **Domínio AD** | `empresa.local` | `empresa.local` |

### 2.2 Tabela de Portas do Firewall Interno

| Porta | Protocolo | Serviço | Origem / Destino |
| :--- | :--- | :--- | :--- |
| **3000** | TCP | Interface HTTP Gitea | Clientes ➔ Gitea |
| **22** | TCP | Acesso SSH ao Git | Clientes ➔ Gitea |
| **80 / 443** | TCP | Nginx Reverse Proxy | Clientes ➔ Gitea |
| **5432** | TCP | Banco PostgreSQL | Localhost (127.0.0.1) |
| **389** | TCP | LDAP (Unencrypted) | Gitea ➔ Active Directory |
| **636** | TCP | LDAPS (TLS/SSL) | Gitea ➔ Active Directory |

---

## 3. Script de Instalação Automatizada

Crie o arquivo `/root/gitea-alpine-install.sh`:

```bash
#!/usr/bin/env bash
#
# gitea-alpine-install.sh — Instalação automatizada do Gitea + PostgreSQL no Alpine Linux
#
set -euo pipefail

# ==================================================================
# 1. VARIÁVEIS DE CONFIGURAÇÃO
# ==================================================================
DB_TYPE="${DB_TYPE:-postgres}"
DB_NAME="${DB_NAME:-gitea}"
DB_USER="${DB_USER:-gitea}"
GITEA_HTTP_PORT="${GITEA_HTTP_PORT:-3000}"
GITEA_SSH_PORT="${GITEA_SSH_PORT:-22}"
GITEA_APP_INI="/etc/gitea/app.ini"
GITEA_WORK_DIR="/var/lib/gitea"
GITEA_LOG_DIR="/var/log/gitea"
GITEA_USER="gitea"
GITEA_GROUP="www-data"

log()   { printf '\033[1;34m[INFO]\033[0m %s\n' "$*"; }
error() { printf '\033[1;31m[ERRO]\033[0m %s\n' "$*" >&2; exit 1; }

gen_random() {
    head -c 512 /dev/urandom | LC_ALL=C tr -dc 'A-Za-z0-9' | cut -c1-"${1:-24}"
}

# ==================================================================
# 2. VALIDAÇÃO DE AMBIENTE
# ==================================================================
[[ -f /etc/alpine-release ]] || error "Este script deve ser executado no Alpine Linux."

log "Atualizando repositórios do Alpine..."
apk update

log "Instalando dependências essenciais..."
apk add --no-cache git git-lfs bash curl openssh coreutils grep less lsof dialog openldap-clients

# ==================================================================
# 3. INSTALAÇÃO DO GITEA E OPENRC
# ==================================================================
log "Instalando pacotes do Gitea..."
apk add --no-cache gitea gitea-openrc

if ! id -u "${GITEA_USER}" &>/dev/null; then
    log "Criando usuário do sistema: ${GITEA_USER}..."
    adduser -S -D -H -h "${GITEA_WORK_DIR}" -s /sbin/nologin -G "${GITEA_GROUP}" "${GITEA_USER}" 2>/dev/null || true
fi

# ==================================================================
# 4. BANCO DE DADOS (POSTGRESQL 17)
# ==================================================================
if [[ "${DB_TYPE}" == "postgres" ]]; then
    log "Instalando e configurando PostgreSQL 17..."
    apk add --no-cache postgresql17 postgresql17-contrib postgresql17-openrc

    if [[ ! -f /var/lib/postgresql/data/PG_VERSION ]]; then
        log "Inicializando cluster do PostgreSQL..."
        /etc/init.d/postgresql setup
    fi

    rc-service postgresql start
    rc-update add postgresql default

    DB_PASS="$(gen_random 24)"

    log "Configurando banco de dados e privilégios..."
    su postgres -c "psql -c \"CREATE USER ${DB_USER} WITH ENCRYPTED PASSWORD '${DB_PASS}';\"" 2>/dev/null || true
    su postgres -c "psql -c \"CREATE DATABASE ${DB_NAME} OWNER ${DB_USER};\"" 2>/dev/null || true
    su postgres -c "psql -c \"GRANT ALL PRIVILEGES ON DATABASE ${DB_NAME} TO ${DB_USER};\"" 2>/dev/null || true

    DB_HOST="127.0.0.1:5432"
else
    error "Tipo de banco não suportado neste script."
fi

# ==================================================================
# 5. DIRETÓRIOS E PERMISSÕES
# ==================================================================
log "Criando estrutura de diretórios do Gitea..."
mkdir -p "${GITEA_WORK_DIR}"/{custom,data,repositories}
mkdir -p "${GITEA_LOG_DIR}"

chown -R "${GITEA_USER}:${GITEA_GROUP}" "${GITEA_WORK_DIR}" "${GITEA_LOG_DIR}"
chmod -R 750 "${GITEA_WORK_DIR}" "${GITEA_LOG_DIR}"

# ==================================================================
# 6. ARQUIVO DE CONFIGURAÇÃO (app.ini)
# ==================================================================
log "Gerando arquivo de configuração ${GITEA_APP_INI}..."

GITEA_DOMAIN="${GITEA_DOMAIN:-$(hostname -f 2>/dev/null || hostname)}"
GITEA_ROOT_URL="${GITEA_ROOT_URL:-http://${GITEA_DOMAIN}:${GITEA_HTTP_PORT}/}"

SECRET_KEY="$(gen_random 32)"
INTERNAL_TOKEN="$(gen_random 32)"
JWT_SECRET="$(gen_random 32)"

mkdir -p "$(dirname "${GITEA_APP_INI}")"

cat > "${GITEA_APP_INI}" <<EOF
APP_NAME = Gitea: Enterprise Git Service
RUN_USER = ${GITEA_USER}
RUN_MODE = prod

[server]
PROTOCOL         = http
DOMAIN           = ${GITEA_DOMAIN}
HTTP_ADDR        = 0.0.0.0
HTTP_PORT        = ${GITEA_HTTP_PORT}
ROOT_URL         = ${GITEA_ROOT_URL}
DISABLE_SSH      = false
SSH_PORT         = ${GITEA_SSH_PORT}
SSH_LISTEN_PORT  = ${GITEA_SSH_PORT}
OFFLINE_MODE     = false
LFS_START_SERVER = true

[database]
DB_TYPE  = postgres
HOST     = ${DB_HOST}
NAME     = ${DB_NAME}
USER     = ${DB_USER}
PASSWD   = ${DB_PASS}
SCHEMA   = public
SSL_MODE = disable

[repository]
ROOT = ${GITEA_WORK_DIR}/repositories

[security]
INSTALL_LOCK   = true
SECRET_KEY     = ${SECRET_KEY}
INTERNAL_TOKEN = ${INTERNAL_TOKEN}

[oauth2]
JWT_SECRET = ${JWT_SECRET}

[service]
DISABLE_REGISTRATION   = false
REQUIRE_SIGNIN_VIEW    = false
REGISTER_EMAIL_CONFIRM = false

[log]
MODE      = console
LEVEL     = info
ROOT_PATH = ${GITEA_LOG_DIR}
EOF

chown "${GITEA_USER}:${GITEA_GROUP}" "${GITEA_APP_INI}"
chmod 640 "${GITEA_APP_INI}"

# ==================================================================
# 7. MIGRAÇÃO E INICIALIZAÇÃO DO SERVIÇO
# ==================================================================
log "Executando migrações do banco de dados Gitea..."
su - "${GITEA_USER}" -s /bin/sh -c "GITEA_WORK_DIR=${GITEA_WORK_DIR} gitea migrate --config ${GITEA_APP_INI}"

log "Iniciando o serviço OpenRC..."
rc-update add gitea default
rc-service gitea start

echo ""
echo "======================================================"
echo "  Instalação concluída com sucesso!"
echo "  Acesso HTTP: ${GITEA_ROOT_URL}"
echo "  Credenciais do Banco salvas em: ${GITEA_APP_INI}"
echo "======================================================"
```

Para executar o script:

```bash
chmod +x /root/gitea-alpine-install.sh
/root/gitea-alpine-install.sh
```

---

## 4. Validação Pós-Instalação

Execute os comandos abaixo no terminal do Alpine para validar a saúde dos serviços:

```bash
# 1. Verificar status dos serviços no OpenRC
rc-service postgresql status
rc-service gitea status

# 2. Confirmar portas ativas
ss -tlnp | grep -E ':3000|:5432|:22'

# 3. Testar resposta HTTP local
curl -I http://localhost:3000

# 4. Validar permissões do arquivo app.ini
stat -c "%U:%G %a %n" /etc/gitea/app.ini
# Esperado: gitea:www-data 640 /etc/gitea/app.ini
```

---

## 5. Gerenciamento do Usuário Administrador

Crie a conta de administrador local via CLI antes de desabilitar os registros locais:

```bash
# Criar usuário Administrador
su - gitea -s /bin/sh -c "gitea admin user create \
    --admin \
    --username admin \
    --password 'SuaSenhaForteAqui123!' \
    --email 'admin@empresa.local' \
    --config /etc/gitea/app.ini"

# Listar usuários cadastrados
su - gitea -s /bin/sh -c "gitea admin user list --config /etc/gitea/app.ini"
```

---

## 6. Integração Completa com Active Directory (AD)

### 6.1 Método 1 — LDAP Simples (Porta 389 - Laboratório)

1. Acesse o Gitea como `admin` em `http://192.168.100.200:3000`.
2. Vá em **Administração do Site** ➔ **Fontes de Autenticação** ➔ **Adicionar Fonte de Autenticação**.
3. Preencha os campos com os parâmetros abaixo:

| Campo | Valor |
| :--- | :--- |
| **Tipo de Autenticação** | LDAP (via BindDN) |
| **Nome da Autenticação** | `AD-Empresa-LDAP` |
| **Protocolo de Segurança** | Sem criptografia |
| **Servidor** | `192.168.100.10` |
| **Porta** | `389` |
| **Vincular DN (Bind DN)** | `cn=svc_gitea_ldap,cn=Users,dc=empresa,dc=local` |
| **Vincular Senha** | `SenhaContaServico123` |
| **Base de Pesquisa do Usuário** | `dc=empresa,dc=local` |
| **Filtro de Usuário** | `(&(objectCategory=Person)(sAMAccountName=%s)(!(UserAccountControl:1.2.840.113556.1.4.803:=2)))` |
| **Atributo Nome de Usuário** | `sAMAccountName` |
| **Atributo Primeiro Nome** | `givenName` |
| **Atributo Sobrenome** | `sn` |
| **Atributo E-mail** | `userPrincipalName` |

> **Nota:** Utilizar `userPrincipalName` no campo e-mail garante o preenchimento válido do e-mail no Gitea mesmo que o atributo `mail` esteja vazio no AD.

---

### 6.2 Método 2 — LDAPS Seguro (Porta 636 - Produção)

Para utilizar comunicação criptografada (LDAPS), o serviço LDAP do Active Directory precisa possuir um certificado válido instalado no repositório do serviço **NTDS**.

#### Configuração do Lado do Active Directory (PowerShell Administrador)

```powershell
# 1. Gerar certificado para o Active Directory
$cert = New-SelfSignedCertificate `
    -DnsName "dc1.empresa.local", "empresa.local" `
    -CertStoreLocation "Cert:\LocalMachine\My" `
    -KeyAlgorithm RSA `
    -KeyLength 2048 `
    -NotAfter (Get-Date).AddYears(5) `
    -KeyUsage DigitalSignature, KeyEncipherment `
    -TextExtension @("2.5.29.37={text}1.3.6.1.5.5.7.3.1")

# 2. Exportar o certificado gerado
$pwd = ConvertTo-SecureString -String "SenhaTemporaria123!" -Force -AsPlainText
Export-PfxCertificate -Cert "Cert:\LocalMachine\My\$($cert.Thumbprint)" `
    -FilePath "C:\temp\ldaps.pfx" -Password $pwd

# 3. Importar no repositório NTDS do Active Directory
certutil -importPFX -service NTDS C:\temp\ldaps.pfx NoExport

# 4. Reiniciar o serviço do AD
Restart-Service NTDS -Force
```

#### Teste e Importação da CA no Alpine Linux

```bash
# Testar o handshake TLS no Alpine
openssl s_client -connect 192.168.100.10:636 -showcerts

# (Opcional) Importar o certificado da CA interna no Alpine
cp /caminho/ca-interna.crt /usr/local/share/ca-certificates/
update-ca-certificates

# Atualizar a Fonte de Autenticação no Gitea:
# Protocolo de Segurança: LDAPS
# Porta: 636
```

---

### 6.3 Sincronização de Grupos do AD com Times do Gitea

Para que grupos do Active Directory sejam vinculados a times nas Organizações do Gitea:

1. Crie uma **Organização** no Gitea (ex: `desenvolvimento`).
2. Crie uma **Equipe** dentro da organização (ex: `Devs-Core`).
3. Em **Sincronização de Grupo Externo**, insira o Distinguished Name (DN) do grupo no AD:
   `CN=Gitea_Devs,OU=Grupos,DC=empresa,DC=local`
4. Para mapear Administradores do Gitea via grupo do AD, adicione ao campo **Filtro de Administrador** na Fonte de Autenticação:
   `(memberOf=CN=Gitea_Admins,OU=Grupos,DC=empresa,DC=local)`

---

## 7. Proxy Reverso Avançado com Nginx (HTTP/HTTPS)

### 7.1 Instalação do Nginx
```bash
apk add nginx
rc-update add nginx default
```

### 7.2 Configuração do Nginx (`/etc/nginx/http.d/gitea.conf`)

```nginx
server {
    listen 80;
    server_name gitea.empresa.local 192.168.100.200;

    client_max_body_size 512M;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Valide e reinicie o serviço:
```bash
nginx -t
rc-service nginx restart
```

---

## 8. Estratégia de Backup e Restauração

### 8.1 Script de Backup Automatizado (`/etc/periodic/daily/gitea-backup`)

```bash
#!/bin/sh
BACKUP_DIR="/var/lib/gitea/backups"
mkdir -p "$BACKUP_DIR"

# Gerar Dump de repositórios, banco de dados e arquivos de configuração
su - gitea -s /bin/sh -c "gitea dump --config /etc/gitea/app.ini --file ${BACKUP_DIR}/gitea-dump-$(date +%Y%m%d).zip"

# Remover backups com mais de 7 dias
find "$BACKUP_DIR" -type f -name "gitea-dump-*.zip" -mtime +7 -delete
```

Garanta a permissão de execução:
```bash
chmod +x /etc/periodic/daily/gitea-backup
```

---

## 9. Guia de Solução de Problemas (Troubleshooting)

#### Erros Frequentes e Soluções

| Sintoma / Mensagem de Erro | Causa Provável | Solução Recomendada |
| :--- | :--- | :--- |
| `connection reset by peer` (Porta 636) | Ausência de certificado válido no repositório NTDS do AD | Execute o procedimento da seção 6.2 no Active Directory. |
| `Invalid Credentials` (LDAP Error 49) | Credenciais do Bind DN incorretas | Verifique a senha da conta de serviço `svc_gitea_ldap`. |
| `Email address does not exist` | Atributo `mail` não preenchido no AD | Altere o mapeamento do campo de e-mail no Gitea para `userPrincipalName`. |
| `Permission denied` ao salvar repositório | Permissões incorretas em `/var/lib/gitea` | Execute: `chown -R gitea:www-data /var/lib/gitea`. |

---

## 10. Checklist de Implantação

- [x] Instalação do Alpine Linux concluída e pacotes atualizados.
- [ ] Script de instalação executado e serviço PostgreSQL em execução.
- [ ] Conta de Administrador local criada via CLI.
- [ ] Integração LDAP/LDAPS configurada e testada com login de usuário do AD.
- [ ] Registro público desabilitado no `app.ini` (`DISABLE_REGISTRATION = true`).
- [ ] Proxy Reverso Nginx ativo e configurado com limite de upload ajustado (`client_max_body_size`).
- [ ] Rotina de backup em `/etc/periodic/daily/` configurada e validada.

