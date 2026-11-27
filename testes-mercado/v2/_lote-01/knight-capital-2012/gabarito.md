# Gabarito: Knight Capital, 1 de agosto de 2012

Uso: apenas avaliador. Fonte primária de fatos: ordem da SEC (Rel. 34-70694, File No. 3-15570, 16/out/2013). Onde as fontes secundárias divergem, está registrado na seção 7.

## 1. Resumo

Em 1/ago/2012, durante a abertura do pregão (09:30 ET), o roteador de ordens SMARS da Knight Capital Americas processou 212 ordens "parent" de clientes e enviou milhões de ordens "child" ao mercado em cerca de 45 minutos: mais de 4 milhões de execuções em 154 ações, mais de 397 milhões de ações negociadas, posição líquida comprada de ~US$3,5 bi em 80 ações e vendida de ~US$3,15 bi em 74 ações. Perda superior a US$460 milhões (a empresa anunciou US$440 milhões antes-de-impostos em 2/ago). Capital de caixa de ~US$365 milhões em 31/jul; a empresa só sobreviveu com resgate de US$400 milhões (5-6/ago) e foi absorvida pela Getco (KCG) em 2013.

## 2. Causas em camadas

### 2.1 Física / técnica direta (o que quebrou)
- O novo código do NYSE Retail Liquidity Program (RLP) foi instalado em apenas 7 dos 8 servidores SMARS. Um técnico não copiou o código novo a um servidor (SEC par. 15).
- O código novo do RLP reaproveitou um flag que, no código antigo, ativava a funcionalidade "Power Peg" (descontinuada em 2003, mas ainda presente e chamável nos servidores). Nos 7 servidores atualizados, o flag chama o RLP; no oitavo, chamou o Power Peg (SEC par. 13, 16).
- Em 2005 a Knight moveu a função de quantidade cumulativa (que contava as ações já executadas de uma ordem parent e fazia o roteamento parar quando ela era totalmente preenchida) para um ponto anterior da sequência de código, e não retestou o Power Peg. Resultado: o Power Peg passou a enviar ordens child em sequência rápida, sem considerar as execuções já recebidas (SEC par. 14, 16).
- A informação de que as ordens parent já estavam preenchidas existia em outra parte do sistema de ordens, mas não era comunicada ao SMARS (SEC par. 16).
- Sintoma antecipado: a partir de ~08:01 ET, ordens elegíveis ao RLP, destinadas ao pré-mercado, geraram e-mails automáticos "BNET reject" citando SMARS e o erro "Power Peg disabled". 97 e-mails foram enviados a um grupo de pessoas antes das 09:30 e não foram acionados (SEC par. 19).

### 2.2 Arquitetural
- Nenhum controle na saída do SMARS: sem comparação entre ordens que entram e ordens que saem, sem parada automática diante de atividade aberrante, sem kill switch (SEC par. 21, 42).
- O único controle de preço limitava o preço da ordem a 9,5% do melhor preço nacional na hora do recebimento da parent; não pegava variações menores e não se aplicava às 212 ordens pré-abertura destinadas ao leilão de abertura (SEC par. 21).
- Conta "33 Account" (posições temporárias de várias origens, incluindo execuções não casáveis com a quantidade restante da parent) com limite bruto de US$2 milhões, sem ligação a controles automáticos nem a limites de capital agregados da firma. Posições mistas impediam identificar rápido a origem (SEC par. 22-24).
- PMON, a principal ferramenta de monitoramento de risco, é pós-execução, depende de olhar humano, não gera alertas automáticos, não mostra limites, atrasa em alto volume (relatórios imprecisos) e não está ligada à entrada de ordens (SEC par. 25).
- Código morto (Power Peg) deixado em produção por quase uma década, acessível por um flag, sem protocolo de teste ao ser acessado/alterado (SEC par. 14, 26, 41).

### 2.3 Processo / organizacional
- Deploy manual, em etapas (a partir de 27/jul), sem revisão por um segundo técnico e sem procedimentos escritos de desenvolvimento/deploy para o SMARS (outros grupos da Knight tinham) (SEC par. 15, 26).
- E-mails de rejeição não eram tratados como alertas e não faziam parte do monitoramento (SEC par. 19, 41).
- Sem procedimentos de resposta a incidentes nem critério para quando desconectar um sistema defeituoso do mercado; a equipe de tecnologia tentou diagnosticar em produção enquanto o fluxo continuava (SEC par. 27, 42).
- Avaliações de conformidade com a Rule 15c3-5 nunca consideraram falhas do SMARS, deploy ou código não usado; descrição escrita dos controles incompleta; certificação do CEO de março/2012 defeituosa (SEC par. 28-34).
- Precedente ignorado: out/2011, teste de recuperação de desastre deixou dados de teste ativos na mesa de LMM, perda de ~US$7,5 mi; correção foi pontual, sem revisão ampla dos controles (SEC par. 33).

## 3. Como o problema foi investigado e contido (reconstrução)

Fatos públicos sobre a condução:
- Ao abrir o mercado, pessoal sênior viu posições em volume anormal na 33 Account (SEC par. 25). Não havia procedimento nem kill switch.
- A equipe de tecnologia tentou identificar a causa em ambiente de produção, enquanto o SMARS continuava enviando ordens (SEC par. 27). Segundo Bloomberg (via fa-mag), a equipe revisou "oito conjuntos de software" antes de identificar a causa; profissionais ficaram surpresos que um programa de trading não pudesse ser desligado de imediato.
- Em uma das tentativas, a Knight desinstalou o código RLP novo dos 7 servidores corretos. Isso piorou o problema: novas ordens parent passaram a acionar o Power Peg também nesses servidores (SEC par. 27). Fontes secundárias descrevem a ideia como "voltar à versão anterior que se sabia funcionar".
- Knight avisou clientes para roteiarem ordens por outro lugar (Reuters).
- O fluxo foi interrompido após ~45 minutos (cerca de 10:15 ET segundo fontes secundárias). A forma exata de parada não está documentada publicamente.
- Posições vendidas ao longo do dia; Knight declarou em 2/ago que havia vendido as ações adquiridas por engano e que o código defeituoso fora removido.
- NYSE cancelou trades em 6 ações com variação de 30% ou mais sobre o preço de abertura (Wizzard, China Cord Blood, E-House, American Reprographics, Quicksilver e outra); os demais ficaram valendo.
- Investigação posterior: a Knight contratou consultor externo; SEC conduziu a investigação e emitiu a ordem em out/2013 (censura, multa de US$12 mi, consultor independente, violações da Rule 15c3-5 e da Reg SHO 200(g)/203(b)).

Método de diagnóstico ideal (o que se espera que a ferramenta recomende, derivado dos fatos): comparar o tráfego por servidor (7 normais, 1 anômalo), comparar versão/checksum dos binários nos 8 servidores, relacionar com a mudança do dia (RLP) e com o flag, cruzar com os e-mails BNET "Power Peg disabled" e interromper a fonte (servidor / fluxo com flag / conexão) em vez de reverter.

## 4. Contenção / solução reais
- Contenção imediata: parar o fluxo de ordens (após ~45 min); remoção do software defeituoso; venda das posições erradas durante o dia.
- Financeira: resgate de US$400 mi em preferenciais conversíveis (anunciado 5-6/ago/2012), liderado pela Jefferies (US$125 mi), com Blackstone, Getco, Stephens, Stifel, TD Ameritrade. Conversão a US$1,50 por ação, ~267 milhões de ações, ~70-75% do capital.
- Estrutural: fusão com Getco anunciada em dez/2012, concluída em 1/jul/2013 (KCG Holdings).
- Regulatória: ordem da SEC de 16/out/2013 (censura, multa de US$12 mi, consultor independente para revisar controles).

## 5. Lições
1. Deploy manual sem verificação cruzada é ponto único de falha; automatizar e verificar versão em todos os nós.
2. Nunca reaproveitar flag/semântica antiga; remover código morto de produção.
3. Código tocado precisa ser retestado (a mudança de 2005).
4. Alertas existentes (e-mails de rejeição) precisam ser monitorados e tratados como alerta.
5. Controles pré-envio no ponto de saída, kill switch, limites automáticos de capital ligados à entrada de ordens.
6. Procedimento de resposta a incidentes com critério claro para desconectar; ao reverter, avaliar o efeito antes de agir em produção.
7. Revisão de controles abrangente após incidentes menores.

## 6. Linha do tempo
| Quando | Evento |
|---|---|
| 2003 | Knight deixa de usar o Power Peg; código permanece. |
| 2005 | Função de quantidade cumulativa movida; Power Peg não retestado. |
| nov/2010 - jul/2011 | Rule 15c3-5 adotada / conformidade exigida (14/jul/2011). |
| out/2011 | Incidente DR com dados de teste (~US$7,5 mi). |
| mar/2012 | Certificação do CEO defeituosa. |
| 3/jul/2012 | SEC aprova o RLP da NYSE, início em 1/ago. |
| 27/jul/2012 | Início do deploy escalonado do código RLP no SMARS (8 servidores; manual). |
| 27-31/jul | Sete servidores recebem o código; um não. |
| 31/jul | Caixa e equivalentes ~US$365 mi. |
| 1/ago ~08:01 ET | Começam e-mails "BNET reject / Power Peg disabled" (97 até 09:30). |
| 1/ago 09:30 | Abertura. 212 ordens parent acionam o Power Peg no servidor defeituoso. Posições na 33 Account crescem. |
| 1/ago 09:30-~10:15 | Tentativas de diagnóstico em produção; desinstalação do código nos 7 servidores; o problema se agrava. Cerca de 8 milhões de ações por minuto (média derivada). |
| 1/ago ~10:15 | Fluxo interrompido (horário via fontes secundárias). |
| 1/ago tarde | NYSE cancela trades em 6 ações; pausas em 5 ações; ação da Knight fecha -33% (~US$6,94). |
| 2/ago | Knight anuncia perda de ~US$440 mi; ação cai ~60% adicional (queda de ~77% em 2 dias). Joyce em entrevista fala em "bug grande" / "problema de infraestrutura". |
| 5-6/ago | Resgate de US$400 mi. |
| dez/2012 | Acordo de fusão com Getco. |
| 1/jul/2013 | Fusão completa (KCG). |
| 16/out/2013 | Ordem da SEC. |

## 7. Divergências entre fontes
- Perda: US$440 mi (anúncio da Knight, antes de impostos, 2/ago/2012) vs "mais de US$460 mi" (SEC) vs US$461,1 mi (revisão no 3T, via busca) vs US$465 mi (SiliconANGLE).
- Nº de ações afetadas: 154 (SEC, ações com execuções da Knight); ~140 (NYSE examinou, Reuters/AP); 148 (Wikipedia).
- Servidores: 8 (SEC); "8 de 9" (bad.technology, aparente erro).
- Hora do fim: "aproximadamente 45 minutos" (SEC); 10:15 (secundárias).
- Doug Seven afirma que o código foi testado e funcionava; SEC diz que o Power Peg não foi retestado após 2005 (ele se refere ao código RLP; a leitura correta é que o RLP foi testado, o Power Peg não).
- Bloomberg (fontes anônimas): software antigo "multiplicava trades por 1.000"; não confirmado pela SEC.
- Joyce: "problema de infraestrutura/rede"; SEC: falha de código/deploy/controles.
- Queda das ações da Knight: Reuters (fechou perto de US$6,94 em 1/ago, -33%) vs Wikipedia (US$3,39); a segunda parece inconsistente com os dados de 2/ago (US$3,29 intradiário).
- Posição bruta: "~US$7 bi" (carta ao SEC, jrvarma) vs 3,5 + 3,15 = ~US$6,65 bi (SEC).
- Sobre a ação de reverter: SEC descreve "desinstalação do código RLP dos 7 servidores"; secundárias falam em "rollback do SMARS para versão anterior".

## 8. Fontes
- SEC, Order Instituting Admin. and C&D Proceedings, In the Matter of Knight Capital Americas LLC, Rel. 34-70694, File 3-15570 (16/out/2013): https://www.sec.gov/litigation/admin/2013/34-70694.pdf (lida na íntegra, texto extraído).
- Doug Seven, "Knightmare: A DevOps Cautionary Tale" (17/abr/2014): https://dougseven.com/2014/04/17/knightmare-a-devops-cautionary-tale/
- Reuters via Daily Maverick (2/ago/2012): https://www.dailymaverick.co.za/article/2012-08-02-error-by-knight-capital-rips-through-us-stock-market.md
- AP via MPR News (2/ago/2012): https://www.mprnews.org/story/2012/08/02/firm-says-it-has-fixed-cause-of-trading-glitch
- Bloomberg "Knight Has All Hands on Deck" (cópia em waters.house.gov): https://waters.house.gov/media-center/in-the-news/knight-has-all-hands-deck-deal-440-million-bug
- Bloomberg "Knight $440 Million Loss Is Said Linked to Dormant Software" (cópia fa-mag): https://www.fa-mag.com/news/knight-trading-loss-linked-to-dormant-software-11611.html
- Wikipedia, Knight Capital Group: https://en.wikipedia.org/wiki/Knight_Capital_Group
- J.R. Varma, "SEC order explains Knight Capital systems failure": https://www.jrvarma.in/blog/Y2013/Knight-Capital.html
- SiliconANGLE (25/out/2013): https://siliconangle.com/2013/10/25/how-poor-devops-culture-lead-to-a-465m-trading-loss-for-knight-capital/
- bad.technology: https://bad.technology/articles/knight-capital-loses-440-million-in-45-minutes-from-misdeployed-trading-algorithm.html
- Resgate: Finextra https://finextra.com/newsarticle/23954/knight-closes-in-on-400m-rescue-deal ; Mondo Visione (press release) https://mondovisione.com/media-and-resources/news/knight-capital-group-completes-400-million-equity-financing-agreement-infusio-201286/
- Consultadas somente via resultados de busca (não abertas): NPR (https://www.npr.org/sections/thetwo-way/2012/08/02/157824026/knight-capital-says-it-lost-440-million-because-of-computer-glitch), NYT (cópia Purdue), Bloomberg original, specbranch.com/posts/knight-capital. Henrico Dolfing: página exigia login, não acessada.
