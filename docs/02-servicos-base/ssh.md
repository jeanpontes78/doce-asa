(servico-ssh)=
# Acesso Remoto Seguro: Servidor SSH

Este guia apresenta a instalação, configuração endurecida (*hardening*) e validação do serviço **OpenSSH Server** de forma paralela entre **Alpine Linux** e **Debian 13**.

---

## 1. Visão Geral e Arquitetura Comparada

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 🏔️ Alpine Linux (Esquerda)
:class-header: bg-info text-white

**Características do Ambiente**
* **Gerenciador de Pacotes:** `apk`
* **Gerenciador de Serviços:** `OpenRC` (`rc-service` / `rc-update`)
* **Pacote Principal:** `openssh` (ou `openssh-server`)
* **Pegada de Memória:** ~4 MB em execução

**Matriz de Operação**
* **Porta Padrão:** `22/TCP` {badge}`Ativa,bg-success`
* **Login Root por Senha:** {badge}`Desabilitado por padrão,bg-warning`
* **Arquivo Principal:** `/etc/ssh/sshd_config`
:::

:::{grid-item-card} 🌀 Debian 13 Trixie (Direita)
:class-header: bg-danger text-white

**Características do Ambiente**
* **Gerenciador de Pacotes:** `apt`
* **Gerenciador de Serviços:** `Systemd` (`systemctl`)
* **Pacote Principal:** `openssh-server`
* **Pegada de Memória:** ~12 MB em execução

**Matriz de Operação**
* **Porta Padrão:** `22/TCP` {badge}`Ativa,bg-success`
* **Login Root por Senha:** {badge}`Prohibit-password,bg-warning`
* **Arquivo Principal:** `/etc/ssh/sshd_config`
:::

::::

---

## 2. Instalação e Habilitação no Boot

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item}
### 🏔️ Comandos no Alpine Linux

1. **Instalar o servidor OpenSSH:**
```bash
apk update
apk add openssh
```

2. **Habilitar na inicialização (runlevel default):**
```bash
rc-update add sshd default
```

3. **Iniciar o serviço imediatamente:**
```bash
rc-service sshd start
```
:::

:::{grid-item}
### 🌀 Comandos no Debian 13

1. **Instalar o servidor OpenSSH:**
```bash
sudo apt update
sudo apt install -y openssh-server
```

2. **Habilitar na inicialização (Systemd):**
```bash
sudo systemctl enable ssh
```

3. **Iniciar o serviço imediatamente:**
```bash
sudo systemctl start ssh
```
:::

::::

---

## 3. Configuração de Segurança (`sshd_config`)

Ambas as distribuições compartilham a mesma sintaxe do OpenSSH. Crie um arquivo modular em `/etc/ssh/sshd_config.d/99-asa-hardening.conf` para evitar conflitos em atualizações:

```text
Port 22
PermitRootLogin no
PasswordAuthentication yes
PubkeyAuthentication yes
MaxAuthTries 3
ClientAliveInterval 300
ClientAliveCountMax 2
```

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item}
### 🏔️ Validar e Aplicar no Alpine

```bash
# Testar sintaxe antes de reiniciar
sshd -t

# Recarregar o daemon via OpenRC
rc-service sshd restart
```
:::

:::{grid-item}
### 🌀 Validar e Aplicar no Debian 13

```bash
# Testar sintaxe antes de reiniciar
sudo sshd -t

# Recarregar o daemon via Systemd
sudo systemctl restart ssh
```
:::

::::

---

## 4. Validação de Porta e Logs em Tempo Real

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item}
### 🏔️ Diagnóstico no Alpine

```bash
# Verificar status do serviço
rc-service sshd status

# Confirmar escuta na porta 22
ss -tlnp | grep :22

# Acompanhar tentativas de acesso
tail -f /var/log/messages | grep sshd
```
:::

:::{grid-item}
### 🌀 Diagnóstico no Debian 13

```bash
# Verificar status do serviço
sudo systemctl status ssh

# Confirmar escuta na porta 22
sudo ss -tlnp | grep :22

# Acompanhar tentativas de acesso
sudo journalctl -u ssh -f
```
:::

::::

---

## 5. Painel Resumido de Comandos Rápidos

::::{grid} 1 1 2 2
:gutter: 2

:::{grid-item-card} 🏔️ Resumo Alpine (OpenRC)
* **Instalar:** `apk add openssh`
* **Status:** `rc-service sshd status`
* **Reiniciar:** `rc-service sshd restart`
* **Log:** `/var/log/messages`
+++
{badge}`Alpine 3.23+,bg-info`
:::

:::{grid-item-card} 🌀 Resumo Debian 13 (Systemd)
* **Instalar:** `apt install openssh-server`
* **Status:** `systemctl status ssh`
* **Reiniciar:** `systemctl restart ssh`
* **Log:** `journalctl -u ssh`
+++
{badge}`Debian 13,bg-danger`
:::

::::