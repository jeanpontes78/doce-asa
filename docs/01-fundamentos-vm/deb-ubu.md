(debian-ubuntu-base)=
# Instalação de Servidores e Configuração de Rede

Este guia aborda a preparação de máquinas virtuais servidoras (**Ubuntu Server 26.04** e **Debian 13**) e apresenta o comparativo direto entre **Alpine Linux** (esquerda) e **Debian 13** (direita) para configuração de endereço IP estático, gateway e resolução de nomes.

---

## 1. Preparação das VMs no Virt-Manager (KVM)

Para os laboratórios de servidores da disciplina, utilize as seguintes especificações base ao criar as máquinas virtuais no **Virt-Manager**:

| Recurso da VM | Alpine Linux (Leve) | Debian 13 (Servidor) | Ubuntu Server 26.04 |
| :--- | :--- | :--- | :--- |
| **vCPUs** | 1 vCPU | 2 vCPUs | 2 vCPUs |
| **Memória RAM** | 512 MB – 1 GB | 2 GB | 2 GB |
| **Disco Virtual (QCOW2)** | 8 GB | 20 GB | 20 GB |
| **Placa de Rede** | Bridged (`br0`) ou NAT | Bridged (`br0`) ou NAT | Bridged (`br0`) ou NAT |

---

## 2. Parâmetros de Instalação Comentada

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 🏔️ Alpine Linux (Esquerda)
:class-header: bg-info text-white

**Etapas do Script `setup-alpine`**
* **Teclado:** `br` / `br-abnt2`
* **Hostname:** `srv-alpine`
* **Interface de Rede:** `eth0` (DHCP inicial ou IP fixo)
* **Fuso Horário:** `America/Recife` (ou `America/Fortaleza`)
* **Servidor SSH:** `openssh`
* **Modo de Disco:** `sys` (instalação tradicional em disco rígido)

{badge}`Zero Bloatware,bg-info` {badge}`OpenRC,bg-secondary`
:::

:::{grid-item-card} 🌀 Debian 13 & Ubuntu 26.04 (Direita)
:class-header: bg-danger text-white

**Etapas do Instalador (Text/Subiquity)**
* **Idioma / Local:** Português (Brasil) / `pt_BR.UTF-8`
* **Hostname:** `srv-debian` (ou `srv-ubuntu`)
* **Particionamento:** Guiado — usar disco inteiro (sem LVM para facilitar redimensionamento)
* **Seleção de Software (`tasksel`):** Marcar **apenas** `SSH server` e `standard system utilities` (desmarcar ambiente gráfico)

{badge}`Estabilidade LTS,bg-danger` {badge}`Systemd,bg-secondary`
:::

::::

---

## 3. Configuração de IP Estático (Alpine | Debian 13)

Servidores precisam de endereços IP fixos para que clientes e serviços (DNS, Samba, Gitea) consigam localizá-los de forma previsível na rede.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item}
### 🏔️ Rede Estática no Alpine Linux

No Alpine, a configuração tradicional fica centralizada no arquivo `/etc/network/interfaces`.

1. **Edite o arquivo de interfaces:**
```bash
vi /etc/network/interfaces
```

2. **Defina os parâmetros estáticos:**
```text
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 192.168.100.200
    netmask 255.255.255.0
    gateway 192.168.100.1
```

3. **Reinicie o serviço de rede (OpenRC):**
```bash
rc-service networking restart
```
:::

:::{grid-item}
### 🌀 Rede Estática no Debian 13

No Debian 13 sem interface gráfica, o gerenciamento padrão é feito via `ifupdown` em `/etc/network/interfaces` (ou via `nmcli` caso utilize NetworkManager).

1. **Identifique o nome da interface (ex.: `enp1s0`):**
```bash
ip -br link show
```

2. **Edite `/etc/network/interfaces`:**
```text
auto lo
iface lo inet loopback

allow-hotplug enp1s0
iface enp1s0 inet static
    address 192.168.100.10/24
    gateway 192.168.100.1
    dns-nameservers 192.168.100.10 1.1.1.1
```

3. **Reinicie o serviço de rede (Systemd):**
```bash
sudo systemctl restart networking
```
:::

::::

---

## 4. Resolução de Nomes (`/etc/resolv.conf` e `/etc/hosts`)

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item}
### 🏔️ DNS e Hosts no Alpine

```bash
# Definir servidores DNS
printf "search empresa.local\nnameserver 192.168.100.10\nnameserver 1.1.1.1\n" > /etc/resolv.conf

# Adicionar entradas locais em /etc/hosts
printf "192.168.100.10  dc1.empresa.local dc1\n192.168.100.200 gitea.empresa.local gitea\n" >> /etc/hosts

# Validar IP e rota padrão
ip -br addr
ip route
```
:::

:::{grid-item}
### 🌀 DNS e Hosts no Debian 13

```bash
# Definir servidores DNS
printf "search empresa.local\nnameserver 192.168.100.10\nnameserver 1.1.1.1\n" | sudo tee /etc/resolv.conf

# Adicionar entradas locais em /etc/hosts
printf "192.168.100.10  dc1.empresa.local dc1\n192.168.100.200 gitea.empresa.local gitea\n" | sudo tee -a /etc/hosts

# Validar IP e rota padrão
ip -br addr
ip route
```
:::

::::

---

## 5. Painel Resumido de Configuração de Rede

::::{grid} 1 1 2 2
:gutter: 2

:::{grid-item-card} 🏔️ Resumo Alpine (OpenRC)
* **Arquivo de Rede:** `/etc/network/interfaces`
* **Reiniciar Rede:** `rc-service networking restart`
* **Ver IPs:** `ip -br addr`
* **Testar DNS:** `nslookup dc1.empresa.local`
+++
{badge}`Alpine 3.23+,bg-info`
:::

:::{grid-item-card} 🌀 Resumo Debian 13 (Systemd)
* **Arquivo de Rede:** `/etc/network/interfaces`
* **Reiniciar Rede:** `sudo systemctl restart networking`
* **Ver IPs:** `ip -br addr`
* **Testar DNS:** `dig dc1.empresa.local +short`
+++
{badge}`Debian 13,bg-danger`
:::

::::