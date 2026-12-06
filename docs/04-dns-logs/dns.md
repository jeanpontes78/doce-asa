# DNS: Tempestade de ideias

## 1. Conceito e Definição

**O que significa a sigla DNS?**

DNS significa *Domain Name System*, ou Sistema de Nomes de Domínio.

**O que é o DNS e qual é a sua principal função na Internet?**

É um sistema distribuído e hierárquico que associa nomes de domínio, mais fáceis de memorizar, a informações como endereços IP. Sua função mais conhecida é permitir que dispositivos encontrem o endereço IP correspondente a um nome, como `www.exemplo.com`.

**O que aconteceria se o sistema DNS parasse de funcionar em todo o mundo por 1 hora?**

Novas consultas e resoluções que dependessem de DNS poderiam falhar ou ficar lentas: sites e serviços acessados por nome não seriam encontrados. Conexões já estabelecidas e serviços acessados por IP poderiam continuar funcionando, e alguns nomes ainda poderiam resolver enquanto houvesse respostas válidas em cache. O impacto exato dependeria da duração dos caches e dos serviços envolvidos.

**O que são registros DNS e para que servem os tipos mais comuns (A, AAAA, CNAME, MX)?**

São entradas que informam quais dados estão associados a um nome. Os tipos mais comuns incluem:

- **A:** associa um nome a um endereço IPv4.
- **AAAA:** associa um nome a um endereço IPv6.
- **CNAME:** cria um alias que aponta para outro nome de domínio, em vez de apontar diretamente para um IP.
- **MX:** informa quais servidores recebem e-mail destinado ao domínio.

**O que é um Nome de Domínio Totalmente Qualificado (FQDN) e o que o diferencia de um nome de host simples?**

FQDN (*Fully Qualified Domain Name*) é o nome completo de um dispositivo ou serviço na hierarquia DNS, incluindo o host e os domínios até o domínio raiz. Por exemplo, `www.exemplo.com.` é um FQDN; o ponto final representa a raiz e costuma ser omitido. `www`, sozinho, é apenas um nome de host e pode depender de um domínio de busca para ser interpretado.

## 2. Motivação e Importância

**Por que precisamos do DNS se os computadores conseguem se comunicar usando apenas endereços IP?**

Pessoas lembram nomes com mais facilidade do que sequências de números, e os endereços IP podem mudar. O DNS permite usar nomes estáveis e memoráveis enquanto os responsáveis pelo domínio atualizam os endereços associados.

**Por que a analogia de uma agenda telefônica ou lista de contatos é frequentemente usada para explicar o DNS?**

Assim como uma agenda associa um nome a um número de telefone, o DNS associa um nome de domínio a dados como endereços IP. A analogia é útil para a ideia básica, embora o DNS seja distribuído, hierárquico e contenha diversos tipos de registros, não apenas pares de nome e número.

**Por que o DNS utiliza uma estrutura hierárquica (em árvore) em vez de manter uma única lista gigante com todos os domínios do mundo?**

Uma árvore distribui a administração e as consultas entre muitas organizações e servidores. Isso evita depender de uma lista central gigantesca, facilita escalar o sistema mundialmente e permite que cada responsável mantenha sua parte da hierarquia.

**Por que o mecanismo de cache DNS é importante para o desempenho da rede?**

O cache guarda temporariamente respostas já obtidas. Assim, consultas repetidas podem ser respondidas mais rapidamente, com menos tráfego e menos carga nos servidores DNS. Cada resposta pode ser mantida pelo tempo indicado pelo seu TTL.

## 3. Atores e Papéis

**Quem são os Servidores Raiz (*Root Servers*) e qual é o papel deles no ecossistema da Internet?**

São servidores que atendem consultas sobre a raiz da hierarquia DNS. Eles não mantêm os endereços de todos os sites: indicam ao resolvedor quais servidores são responsáveis pelo TLD consultado, como `.br` ou `.com`. Existem 13 identidades de servidores raiz, operadas por diferentes organizações e servidas por muitas instâncias distribuídas pelo mundo, frequentemente usando *anycast*.

**Quem é responsável por registrar e gerenciar os nomes de domínio no Brasil (ex.: `.br`) e no mundo?**

No Brasil, o Registro.br, serviço do NIC.br, administra os domínios sob `.br` e oferece o registro de nomes. No sistema global, a ICANN coordena políticas e a delegação dos TLDs, enquanto a IANA, função exercida pela ICANN, mantém a coordenação técnica da zona raiz. Cada TLD tem um operador ou registro responsável por sua administração; registradores atendem quem deseja registrar domínios.

**Qual é a diferença entre o papel do *resolver* (resolvedor recursivo) e o do Servidor Autoritativo?**

O resolvedor recursivo recebe a consulta do dispositivo e busca a resposta em cache ou consulta outros servidores DNS em nome do cliente. O servidor autoritativo publica as informações oficiais de uma zona, como os registros do domínio, e responde por esses dados.

**Quem consulta o DNS: o usuário diretamente, o navegador web ou o sistema operacional?**

O usuário inicia o processo ao acessar um nome, mas a consulta é feita automaticamente pelo navegador e pelo sistema operacional, que normalmente encaminham a solicitação a um resolvedor recursivo configurado. A divisão exata pode variar conforme o navegador e as configurações de DNS, como DNS sobre HTTPS.

## 4. Localização e Arquitetura

**Onde ficam armazenadas as informações de DNS quando você digita um endereço no navegador?**

As informações podem estar em caches do navegador, do sistema operacional e do resolvedor recursivo, além dos servidores autoritativos das zonas. Se a resposta não estiver em cache, o resolvedor percorre a hierarquia DNS até obtê-la. A localização depende do tipo de informação: não há uma única base central com todos os registros.

**Onde está localizado o arquivo local no seu sistema operacional (como o arquivo `hosts`) que pode sobrescrever a consulta ao DNS?**

O arquivo `hosts` é local ao dispositivo. Em Linux e macOS, normalmente fica em `/etc/hosts`; no Windows, em `%SystemRoot%\\System32\\drivers\\etc\\hosts`. O sistema costuma verificar as entradas locais antes de consultar o DNS, de acordo com sua configuração.

**Onde ficam os servidores DNS que o seu computador usa por padrão?**

O computador usa os servidores informados pela configuração de rede, frequentemente recebidos do roteador por DHCP. Eles podem estar no próprio roteador, no provedor de Internet ou em um serviço público, como `1.1.1.1` e `8.8.8.8`. O usuário ou a organização também pode configurá-los manualmente.

## 5. Momento e Temporalidade

**Em que momento da navegação na web a consulta DNS é executada?**

Em geral, antes de o navegador iniciar uma conexão com o servidor web, ele precisa resolver o nome do host para um endereço IP. Se houver uma resposta válida em cache ou uma entrada local aplicável, uma nova consulta externa pode não ser necessária.

**O que é o TTL (*Time to Live*) de um registro DNS e, quando ele expira, o que acontece?**

TTL é o tempo, em segundos, pelo qual uma resposta pode permanecer em cache. Quando expira, o cache deixa de usar aquela resposta como válida e o resolvedor precisa consultar novamente para obter dados atualizados.

**Quando você altera o IP do seu servidor de hospedagem, por que o site não atualiza instantaneamente para todos os usuários no mundo?**

Resolvedores podem continuar usando a resposta anterior até o TTL expirar. Além disso, caches em diferentes níveis podem ter tempos de atualização distintos. Por isso, a propagação da mudança leva algum tempo; reduzir o TTL antes de uma migração pode diminuir essa espera, mas não elimina todos os caches imediatamente.

**Quando uma consulta DNS falha, qual é a mensagem de erro típica que o navegador exibe?**

Depende do navegador e da causa. Uma mensagem comum é `DNS_PROBE_FINISHED_NXDOMAIN`, que indica que o nome não foi encontrado. Também podem aparecer erros como `ERR_NAME_NOT_RESOLVED` ou mensagens de servidor DNS indisponível.

## 6. Funcionamento e Processos

**Como funciona o processo de resolução, passo a passo, desde a digitação de `www.exemplo.com.br` até a obtenção do IP?**

1. O navegador verifica seus dados recentes; o sistema operacional também pode verificar o cache local e o arquivo `hosts`.
2. Se ainda não houver resposta, o dispositivo consulta o resolvedor recursivo configurado, que pode responder usando seu próprio cache.
3. Sem resposta em cache, o resolvedor consulta um servidor raiz. A raiz indica os servidores responsáveis pelo TLD `.br`.
4. O resolvedor consulta um servidor de `.br`, que indica os servidores responsáveis por `com.br`.
5. O servidor de `com.br` indica os servidores autoritativos de `exemplo.com.br`.
6. O resolvedor consulta um servidor autoritativo pelo registro de `www.exemplo.com.br`, recebe o endereço IP e o devolve ao dispositivo. A resposta pode ficar em cache pelo TTL; então o navegador pode se conectar ao servidor usando esse IP.

**Como o protocolo transporta suas mensagens na rede (qual porta padrão e por que usa prioritariamente UDP em vez de TCP)?**

O DNS usa normalmente a porta 53, tanto em UDP quanto em TCP. UDP é comum por ter menos sobrecarga e atender bem a consultas e respostas pequenas. TCP também é usado, por exemplo, quando uma resposta é grande ou truncada, em transferências de zona entre servidores e em outros casos previstos pelo protocolo. Extensões como EDNS permitem respostas maiores por UDP.

**Como podemos usar ferramentas de linha de comando (como `nslookup`, `dig` ou `host`) para consultar manualmente um servidor DNS?**

Por exemplo, para consultar o registro A usando o servidor `1.1.1.1`:

```bash
dig @1.1.1.1 www.exemplo.com.br A
```

Também é possível usar `nslookup www.exemplo.com.br 1.1.1.1` ou `host www.exemplo.com.br 1.1.1.1`. Sem indicar um servidor, normalmente a ferramenta usa o resolvedor configurado no sistema.

**Como ataques simples, como *DNS Spoofing* ou *DNS Cache Poisoning*, conseguem redirecionar um usuário para um site falso?**

O atacante tenta fazer o dispositivo ou um resolvedor aceitar uma resposta DNS falsa, associando o domínio legítimo ao IP controlado por ele. Se essa resposta for armazenada em cache, outros usuários daquele resolvedor também podem receber o destino incorreto até a entrada ser substituída ou expirar. Mitigações incluem manter resolvedores atualizados, restringir quem pode enviar respostas, usar aleatoriedade adequada nas consultas e validar respostas com DNSSEC quando disponível. DNSSEC autentica a origem e a integridade dos dados DNS, mas não cifra a consulta.

## Aplicação Pedagógica

Imagine uma dinâmica com vocês e seus colegas. Cada pessoa representa um componente:

1. **Navegador Web (cliente):** pede o endereço IP de `www.exemplo.com.br`.
2. **Resolvedor recursivo (provedor/local):** recebe o pedido e procura a resposta em seu cache. Se não encontrar, encaminha consultas aos servidores da hierarquia.
3. **Servidor raiz (`.`):** informa quais servidores atendem ao TLD `.br`.
4. **Servidor TLD (`.br`):** indica os servidores responsáveis pela próxima parte do nome, como `com.br`.
5. **Servidor autoritativo (`exemplo.com.br`):** informa o registro DNS de `www`, incluindo o IP.

O resolvedor leva a resposta de volta ao navegador, que então pode iniciar a conexão com o IP recebido. Para representar o percurso completo, a turma pode incluir também uma pessoa como servidor de `com.br` entre o servidor `.br` e o servidor autoritativo. Se o resolvedor já tiver a resposta em cache, a encenação pode pular as consultas seguintes até o TTL expirar.