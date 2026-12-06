# Guia: Tipos de Adaptadores de Rede

Este documento apresenta uma visão detalhada sobre os modos de rede disponíveis em ambientes de virtualização utilizando o **Virt-Manager / KVM (libvirt)** no **Debian 13**, voltado para fins didáticos, simulações de infraestrutura e laboratórios de redes.

## Modos de Rede Detalhados

(bridged-adapter)=

### 1. Bridged Adapter (Ponte)

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item}
:columns: 12 12 8 8

#### Definição

No modo **Bridged**, a Máquina Virtual (VM) conecta-se diretamente à interface de rede física da máquina hospedeira (Host). Com isso, a VM atua como um dispositivo físico independente na mesma rede local (LAN), obtendo um endereço IP fornecido pelo mesmo roteador/DHCP que atende a máquina real.

#### Matriz de Comunicação

* **VM** $\leftrightarrow$ **Internet:** {badge}`Sim,bg-success`

* **VM** $\leftrightarrow$ **Host:** {badge}`Sim,bg-success`

* **VM** $\leftrightarrow$ **Outras VMs:** {badge}`Sim,bg-success`

* **VM** $\leftrightarrow$ **Dispositivos da Rede Física:** {badge}`Sim,bg-success`

**Exemplo de Aplicação:** Ideal para hospedar serviços (como servidores Web Apache/Nginx, bancos de dados ou DNS) em ambiente de testes, nos quais é necessário que outros computadores físicos da rede local (ou dispositivos móveis) acessem a VM diretamente.

:::

:::{grid-item}
:columns: 12 12 4 4

```{image} img/bridge.jpg
:alt: Diagrama Bridged Adapter
:width: 100%
:align: center
:class: border rounded

*Figura 1: Arquitetura da rede em modo Bridged (Ponte).*

```

:::

::::

(nat-adapter)=

### 2. NAT Adapter (Network Address Translation)

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item}
:columns: 12 12 8 8

#### Definição

O modo **NAT** cria um roteador virtual interno fornecido pelo `libvirt` (geralmente sob a interface `virbr0`). As VMs ficam em uma sub-rede privada e utilizam o endereço IP do Host para se comunicar com o exterior. Por padrão, a rede externa e o Host não iniciam conexões diretas com a VM sem regras de redirecionamento de portas (*Port Forwarding*).

#### Matriz de Comunicação

* **VM** $\rightarrow$ **Internet:** {badge}`Sim (Saída),bg-success`

* **Host** $\rightarrow$ **VM:** {badge}`Limitado,bg-warning` *(Requer redirecionamento)*

* **VM** $\leftrightarrow$ **Outras VMs:** {badge}`Sim,bg-success` *(Mesmo segmento NAT)*

* **Rede Física** $\rightarrow$ **VM:** {badge}`Não,bg-danger`

**Exemplo de Aplicação:** Configuração padrão para máquinas clientes ou servidores que necessitam apenas baixar atualizações (`apt update`), pacotes ou navegar na Web, mantendo o ambiente protegido contra varreduras de rede externas.

:::

:::{grid-item}
:columns: 12 12 4 4

```{image} img/NAT.jpg
:alt: Diagrama NAT Adapter
:width: 100%
:align: center
:class: border rounded

*Figura 2: Arquitetura da rede em modo NAT.*

```

:::

::::

(host-only-adapter)=

### 3. Host-Only Adapter (Apenas Hospedeiro)

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item}
:columns: 12 12 8 8

#### Definição

Cria uma interface de rede virtual privada que conecta as VMs exclusivamente entre si e com a máquina física (Host). Não há encaminhamento de pacotes ou roteamento para a placa física do Host, garantindo o isolamento total da Internet.

#### Matriz de Comunicação

* **VM** $\leftrightarrow$ **Host:** {badge}`Sim,bg-success`

* **VM** $\leftrightarrow$ **Outras VMs:** {badge}`Sim,bg-success`

* **VM** $\leftrightarrow$ **Internet:** {badge}`Não,bg-danger`

* **VM** $\leftrightarrow$ **Rede Física:** {badge}`Não,bg-danger`

**Exemplo de Aplicação:** Gerenciamento de VMs via SSH/SCP diretamente a partir do terminal do Debian 13 (Host) sem expor a infraestrutura virtual a acessos ou tráfego de rede externa.

:::

:::{grid-item}
:columns: 12 12 4 4

```{image} img/host-only.jpg
:alt: Diagrama Host-Only Adapter
:width: 100%
:align: center
:class: border rounded

*Figura 3: Arquitetura da rede em modo Host-Only.*

```

:::

::::

(internal-network-adapter)=

### 4. Internal Network Adapter (Rede Interna)

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item}
:columns: 12 12 8 8

#### Definição

Neste modo, o tráfego fica totalmente restrito ao barramento de rede virtual compartilhado entre as VMs. O sistema hospedeiro (Host) **não** participa desse segmento de rede e não possui uma interface lógica vinculada a ela.

#### Matriz de Comunicação

* **VM** $\leftrightarrow$ **Outras VMs na mesma rede:** {badge}`Sim,bg-success`

* **VM** $\leftrightarrow$ **Host:** {badge}`Não,bg-danger`

* **VM** $\leftrightarrow$ **Internet:** {badge}`Não,bg-danger`

* **VM** $\leftrightarrow$ **Rede Física:** {badge}`Não,bg-danger`

Ideal para simulações de roteamento e segurança:

1. **VM 1 (Firewall/Router):** Possui duas placas — uma em **NAT** (acesso WAN) e outra em **Internal Network** (LAN).

2. **VM 2 (Cliente):** Conectada exclusivamente à placa **Internal Network**.

3. Todo o tráfego do cliente obrigatoriamente passará pela VM 1 para aprender conceitos de inspeção de pacotes, NAT customizado e DHCP Server.


:::

:::{grid-item}
:columns: 12 12 4 4

```{image} img/int-net.jpg
:alt: Diagrama NAT Adapter
:width: 100%
:align: center
:class: border rounded

*Figura 2: Arquitetura da rede em modo NAT.*

```

:::

::::

## Tabela Comparativa de Recursos

| Modo de Rede | Acesso à Internet | Conexão com o Host | Visível na LAN Física? | Uso Didático Recomendado | 
| ----- | ----- | ----- | ----- | ----- | 
| **Bridged** | ✅ Sim | ✅ Sim | ✅ Sim | Disponibilizar serviços para a rede real | 
| **NAT** | ✅ Sim (Saída) | ⚠️ Limitado (Port Forwarding) | ❌ Não | Clientes gerais, instalação de pacotes | 
| **Host-Only** | ❌ Não | ✅ Sim | ❌ Não | Gerenciamento via Host sem acesso à Internet | 
| **Internal** | ❌ Não | ❌ Não | ❌ Não | Simulação de topologias de rede e Firewalls | 

## Configuração Prática no Debian 13

Ao utilizar o **Virt-Manager** no Debian 13, atente-se às seguintes especificações de interface do `libvirt`:

::::{tab-set}

:::{tab-item} Bridged
Requer a criação prévia de uma ponte de rede (`br0`) no Host via `NetworkManager` (`nmcli`) ou no arquivo `/etc/network/interfaces`, vinculando a placa física (ex: `enp3s0`).
:::

:::{tab-item} NAT
Selecione a opção de interface virtual:

```
Virtual network 'default' : NAT

```

:::

:::{tab-item} Host-Only
Crie uma rede virtual no Virt-Manager:

1. Acesse **Edit** > **Connection Details** > **Virtual Networks**.

2. Adicione uma nova rede e desmarque a opção de encaminhamento (*Forwarding*).
   :::

:::{tab-item} Internal (Isolated)
Configure uma rede virtual com o modo de encaminhamento definido como:

```
Isolated network

```

:::

::::

## Painel Comparativo Resumido

*Clique em qualquer um dos quadros abaixo para retornar à explicação detalhada do respectivo adaptador.*

::::{grid} 1 2 2 4
:gutter: 2
:class-container: painel-adaptadores

:::{grid-item-card}
:link: bridged-adapter
:link-type: ref
:text-align: left

```{image} img/bridge.jpg
:alt: Diagrama Bridged
:width: 100%
:class: rounded my-2

```

🌐 **Bridged (Ponte)**

**Acesso LAN Física**

Conecta a VM diretamente à placa física do Host, atuando como um dispositivo independente na rede local (LAN).

**Características**

* IP via DHCP do roteador físico.

* Visível para toda a rede local.

* Exige ponte (`br0`) no Debian 13.

**Aplicações Comuns**

* Servidores Web, DNS e Bancos de Dados acessíveis na LAN.

+++
{badge}`Acesso Total,bg-success` ↗️ Ver detalhes
:::

:::{grid-item-card}
:link: nat-adapter
:link-type: ref
:text-align: left

```{image} img/NAT.jpg
:alt: Diagrama NAT
:width: 100%
:class: rounded my-2

```
🛡️ **NAT**

**Proteção de Entrada**

Cria uma sub-rede privada via `virbr0`. A VM acessa a Web usando o IP do Host, mas fica oculta de fora.

**Características**

* Configuração padrão do `libvirt`.

* Proteção nativa contra conexões externas.

* Exige *Port Forwarding* para entrada.

**Aplicações Comuns**

* Máquinas clientes, testes de software e downloads (`apt`).

+++
{badge}`Padrão / Seguro,bg-primary` ↗️ Ver detalhes
:::

:::{grid-item-card}
:link: host-only-adapter
:link-type: ref
:text-align: left

```{image} img/host-only.jpg
:alt: Diagrama Host-Only
:width: 100%
:class: rounded my-2

```
🖥️ **Host-Only**

**Isolamento Local**

Cria uma rede privada exclusiva entre as VMs e o Host, sem qualquer rota para a Internet.

**Características**

* Isolamento total da rede externa.

* Comunicação direta entre Host e VMs.

* Sem encaminhamento (*Forwarding*).

**Aplicações Comuns**

* Administração via SSH/SCP a partir do Host sem exposição externa.

+++
{badge}`Isolamento Local,bg-warning` ↗️ Ver detalhes
:::

:::{grid-item-card}
:link: internal-network-adapter
:link-type: ref
:text-align: left

```{image} img/int-net.jpg
:alt: Diagrama Internal Network
:width: 100%
:class: rounded my-2

```
🔒 **Internal Network**

**Isolamento Total**

Barramento virtual fechado exclusivamente entre VMs. Nem o Host participa deste segmento de rede.

**Características**

* Isolamento máximo (sem Host e sem Web).

* Modo *Isolated network* no Virt-Manager.

* Tráfego restrito ao hypervisor.

**Aplicações Comuns**

* Laboratórios de firewalls, roteadores virtuais e análise de malware.

+++
{badge}`Isolamento Total,bg-danger` ↗️ Ver detalhes
:::

::::