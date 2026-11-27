# Oráculo: banco de fatos (agente Mundo)

**Regra: o que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.**

Convenções
- T0 = abertura do pregão (09:30 hora de Nova York). T+n min = n minutos depois. T-n = antes.
- Acesso: **público** (qualquer pessoa na mesa/mercado/imprensa sabe); **pessoa certa** (só a pessoa/função indicada, se perguntada diretamente); **teste** (só aparece depois que o engenheiro pede/executa o teste ou consulta específica); **formal** (só após investigação formal, perícia de código ou ordem regulatória; nunca durante o pregão).
- O Mundo responde só o que foi perguntado. Respostas de pessoas são curtas e na voz de quem as dá.
- O engenheiro é da área de operações/TI da corretora. Funções disponíveis para consulta: mesa de operações (trading desk), gestão de risco, NOC/monitoramento, equipe SMARS (desenvolvimento), responsável por deploy/release, rede/infraestrutura, compliance, gestão executiva, contatos na bolsa.

---

## A. Sintoma no mercado e nos números

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Logo após a abertura há volume e movimento de preço atípicos em dezenas de ações listadas na bolsa NYSE, sem padrão aparente de setor. | T0 a T+2 min | Mesa, telas de mercado | público |
| A-02 | Exemplo: a ação Wizzard Software, que fechou a US$3,50 na véspera, chega a US$14,76. | T+5 min em diante | Telas de mercado | público |
| A-03 | Exemplo: Molycorp, que costuma negociar ~2,65 milhões de ações por dia, passa de 5,7 milhões nos primeiros 45 minutos, entre US$17,50 e US$14,35. | T+45 min | Telas de mercado | público |
| A-04 | Algumas ações oscilam muito (variações de mais de 100% em casos extremos). | T+10 min em diante | Telas de mercado | público |
| A-05 | Pausas de negociação (circuit breakers por ativo) disparam em cinco ações: Corelogic, China Cord Blood, Kronos Worldwide, Trinity Industries, Molycorp. Os circuit breakers da bolsa funcionam normalmente. | T+10 a T+45 min | Mesa, bolsa | público |
| A-06 | O índice amplo S&P 500 fica apenas ligeiramente afetado (fecha -0,3% no dia). O mercado como um todo continua operando normalmente. | durante o dia | Telas de mercado | público |
| A-07 | As ordens indevidas atingem cerca de 150 ações listadas, quase todas NYSE; ações de grande liquidez e de baixa liquidez estão entre elas. | T+15 min | Mesa, relatório de execução | pessoa certa (mesa) |
| A-08 | O ritmo é da ordem de 8 a 9 milhões de ações executadas por minuto contra a firma, sem queda perceptível. | T+10 min em diante | Relatório de execuções, mesa | teste (contagem de execuções por minuto) |
| A-09 | As execuções são em sua maioria ao preço de mercado contra o livro: a firma compra caro e vende barato, e a perda realizada/não realizada aumenta continuamente. | T+10 min em diante | PMON, mesa | teste |
| A-10 | Em dezenas de ações, a participação da firma no volume do momento passa de 20%; em cerca de 37 delas passa de 50% e o preço se move mais de 10%. | só em análise posterior | Dados de mercado consolidados | formal |
| A-11 | Colegas de outras corretoras e a bolsa percebem o volume anormal e identificam a origem como a firma. | T+1 a T+3 min | Mesa, contatos na bolsa | pessoa certa |
| A-12 | Oficiais da bolsa ligam para a bancada da firma no pregão fazendo perguntas. A bancada fica abatida e sem respostas. | T+5 a T+30 min | Mesa | público |
| A-13 | Nenhum cliente reclamou de ordem executada errada ou não executada; as ordens de clientes das quais o fluxo se originou parecem normais, pequenas e de varejo. | T+10 min | Mesa, atendimento | pessoa certa |

## B. Monitoramento, alertas e sinais internos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | Na abertura, pessoal sênior vê no PMON posições crescendo rápido numa conta interna chamada "33 Account". | T0 a T+1 min | Risco, mesa, PMON | pessoa certa |
| B-02 | A 33 Account guarda posições temporárias de várias origens, inclusive execuções recebidas que os sistemas não conseguem casar com a quantidade restante de uma ordem parent. Por isso não dá para dizer rapidamente de onde vêm as posições. | consultável a qualquer momento | Risco | pessoa certa |
| B-03 | Limite bruto de posição da 33 Account: US$2 milhões. O valor atual da conta ultrapassa esse limite em ordens de grandeza e continua subindo. | T+2 min em diante | PMON, risco | teste (comparar PMON com o limite) |
| B-04 | O PMON mostra posições pós-execução e depende de alguém olhar. Não gera alerta automático, não exibe limites das contas e quem olha precisa saber o limite. | consultável | PMON, risco | pessoa certa |
| B-05 | O PMON atrasa sob volume alto; durante o evento seus números ficam defasados e inconsistentes entre atualizações. | T+5 min em diante | PMON | teste |
| B-06 | O PMON não está ligado à entrada de ordens; nada para quando um limite é ultrapassado. | consultável | Risco, NOC | pessoa certa |
| B-07 | Existe parada automática para certas estratégias de um grupo de trading quando o limite de perda é excedido; esse mecanismo não cobre o SMARS nem a 33 Account. | consultável | Risco | pessoa certa |
| B-08 | Numa caixa de e-mail compartilhada há mensagens automáticas de rejeição do sistema interno BNET, que citam o SMARS e o erro "Power Peg disabled". A primeira chegou por volta das 08:01. | disponível desde T-89 min; descobrível ao consultar e-mails/logs | Caixa de e-mail do grupo, NOC | teste (consultar a caixa) |
| B-09 | Foram 97 dessas mensagens antes da abertura, enviadas a um grupo de pessoas. Ninguém as leu como alarme; o sistema não foi desenhado para gerar alertas e o pessoal em geral não as revisa. | T0 | Caixa de e-mail | teste |
| B-10 | Se perguntarem a pessoas da lista: ninguém reconhece "Power Peg" como algo ativo hoje; alguns veteranos lembram de que foi uma funcionalidade antiga. | T+5 min em diante | Equipe SMARS, veteranos | pessoa certa |
| B-11 | Não existe alarme de divergência entre o número de ordens que entram no SMARS e o número que sai. | consultável | NOC, SMARS | pessoa certa |
| B-12 | Os painéis de infraestrutura dos 8 servidores SMARS (CPU, memória, rede, latência) mostram valores altos de tráfego mas sem falha: sem crash, sem reinício, sem erro de disco. | T+3 min em diante | NOC | teste |
| B-13 | Latência e perda de pacotes nos links com as bolsas estão dentro do normal; o feed consolidado de cotações chega sem atraso fora do usual para a abertura. | T+3 min em diante | Rede/infraestrutura | teste |
| B-14 | Contagem de ordens enviadas por servidor SMARS: um dos 8 servidores (smars-08) emite um volume extremamente maior de ordens child por parent que os outros sete, que têm tráfego dentro do normal. | T+2 min em diante, antes de qualquer reversão | Logs/métricas dos 8 servidores | teste (comparar tráfego por servidor) |
| B-15 | Nos logs do servidor anômalo, para cada ordem parent recebida surgem ordens child em sequência rápida e contínua, mesmo depois de a parent estar totalmente preenchida segundo os relatórios de execução recebidos das bolsas. | T+2 min em diante | Logs do smars-08 | teste |
| B-16 | O OMS (sistema interno de gestão de ordens) mostra as 212 parent envolvidas como totalmente preenchidas desde os primeiros minutos; essa informação não chega ao SMARS. | T+3 min em diante | OMS, operações | teste (consultar o status das parent no OMS) |
| B-17 | Depois que o código novo é desinstalado dos sete servidores (ver G-04), o tráfego anômalo passa a aparecer nos 8 servidores e a taxa total sobe. | após a ação G-04 | NOC, logs | teste |

## C. Arquitetura e fluxo de ordens

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | O SMARS é o roteador automático, algorítmico e de alta velocidade, da firma. Recebe ordens parent do restante da plataforma e, conforme a liquidez, envia ordens child às bolsas e demais centros de negociação. Representa cerca de 1% ou mais do volume total de ações dos EUA. | consultável | Equipe SMARS | público (internamente) |
| C-02 | Há 8 servidores SMARS em produção (smars-01 a smars-08); as ordens parent são distribuídas entre eles. | consultável | Equipe SMARS, NOC | pessoa certa |
| C-03 | Antes de chegar ao SMARS, as ordens passam pela interface do cliente, pelo OMS e pelo sistema de execução interna, todos com controles contra ordens errôneas, funcionando normalmente. | consultável | Equipe SMARS, risco | pessoa certa |
| C-04 | O único controle de preço no SMARS limita o preço da ordem parent (e portanto das child) a 9,5% do melhor preço nacional (compra/venda) vigente quando a parent é recebida. | consultável | Equipe SMARS | pessoa certa |
| C-05 | Esse controle de 9,5% não protege contra variações menores e não se aplica a ordens recebidas antes da abertura e destinadas ao leilão de abertura da bolsa primária, como as 212 em questão. | consultável | Equipe SMARS | pessoa certa |
| C-06 | O SMARS não tem controle de saída que compare ordens emitidas com ordens recebidas, nem parada automática diante de sua própria atividade anormal. | consultável | Equipe SMARS | pessoa certa |
| C-07 | Não existe um botão único de "parar tudo" para o SMARS. Parar significa derrubar processos em cada servidor ou cortar as sessões de conexão com as bolsas (equipe de rede). | T0 | Equipe SMARS, rede | pessoa certa |
| C-08 | A firma continua conectada às bolsas durante o evento; as sessões de conexão podem ser derrubadas pela equipe de rede, mas ninguém tem autoridade claramente definida para isso. | T0 | Rede, gestão | pessoa certa |
| C-09 | As 212 ordens parent chegaram antes da abertura, vindas de corretoras cujos clientes eram elegíveis a um programa novo da bolsa, e foram distribuídas entre os servidores SMARS. | T0 | OMS, SMARS | teste (consultar entradas do OMS) |
| C-10 | Dessas 212 parent, as que foram para o smars-08 geraram o tráfego anômalo; as demais ordens do dia seguem normais nos outros sete servidores. | T+2 min em diante | Logs | teste |

## D. Estado dos servidores, versões e código

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | Ao comparar versão/checksum do binário do SMARS nos 8 servidores: sete mostram o build com o código novo do programa da bolsa (instalado entre 27 e 31/jul). O smars-08 mostra o build anterior a 27/jul. | consultável a qualquer momento | Servidores, responsável por deploy | teste (comparar versão/checksum nos 8) |
| D-02 | O build anterior contém um módulo chamado Power Peg: funcionalidade que a firma deixou de usar em 2003, mas que continua presente e chamável. | consultável | Código-fonte, build anterior | teste (inspecionar o build do smars-08) |
| D-03 | Os pedidos do programa novo da bolsa chegam com um flag marcado como "sim". No build novo, esse flag aciona a lógica do programa novo; no build anterior, o mesmo flag aciona o Power Peg. | consultável | Código-fonte, equipe SMARS | teste (revisar código/flag) |
| D-04 | A configuração dos 8 servidores é igual; só o binário do smars-08 difere. | consultável | Gestão de configuração | teste (diff de configuração) |
| D-05 | No Power Peg original, havia uma função de quantidade cumulativa que somava as ações já executadas de uma parent e interrompia o envio de child quando a parent era totalmente preenchida. | consultável | Código-fonte, histórico | formal |
| D-06 | Em 2005, essa função de quantidade cumulativa foi movida para um ponto anterior da sequência de código do SMARS. No Power Peg do build antigo, ela não é mais alcançada, então o Power Peg envia child sem contar execuções. | consultável | Controle de versão, revisão de código | formal |
| D-07 | O Power Peg não foi retestado após a mudança de 2005; não existe protocolo para testar código não usado que ainda esteja em servidores de produção. | consultável | Equipe SMARS, histórico | formal |
| D-08 | O código novo do programa da bolsa passou nos testes do próprio programa antes de ir para produção. | consultável | Equipe SMARS | pessoa certa |
| D-09 | O código novo foi escrito para substituir o código não usado do Power Peg e aproveitar o flag existente; a intenção era apagar o Power Peg. | consultável | Equipe SMARS | pessoa certa |
| D-10 | Nos logs de produção dos últimos anos não há registro de uso do Power Peg; antes de 1/ago nenhum tráfego com o flag ligado passava pelo SMARS em produção. | consultável | Logs históricos | teste |

## E. Mudança recente e deploy

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | Hoje (1/ago) a bolsa NYSE lança o Retail Liquidity Program, programa de liquidez para ordens de varejo. A firma fez mudanças em vários sistemas para que seus clientes participem. | público desde semanas antes | Qualquer pessoa; equipe SMARS | público |
| E-02 | Entre as mudanças, há código novo no SMARS para o programa. | consultável | Equipe SMARS | pessoa certa |
| E-03 | O código novo foi instalado em etapas: a partir de 27/jul, em poucos servidores por dia, em dias sucessivos, até ~31/jul. | consultável | Responsável por deploy | pessoa certa |
| E-04 | A instalação foi manual: um técnico copiou os arquivos novos para cada servidor, sem script automatizado de implantação. | consultável | Técnico de deploy | pessoa certa |
| E-05 | Nenhum segundo técnico revisou a instalação. Não há procedimento escrito de desenvolvimento e deploy para o SMARS (outros grupos da firma têm). | consultável | Técnico de deploy, gestão | pessoa certa |
| E-06 | Não há registro de verificação de versão por servidor depois da instalação. O técnico, se perguntado, diz que seguiu a lista de servidores, mas não tem comprovante de que os 8 foram atendidos. | consultável | Técnico de deploy | pessoa certa |
| E-07 | Ninguém conferiu depois da instalação se o smars-08 estava com o código novo; ninguém percebeu que ele não tinha. | até T0 | Técnico de deploy | formal |
| E-08 | A versão anterior do SMARS está disponível para reinstalação (procedimento manual, servidor por servidor, levando alguns minutos por servidor). | consultável | Equipe SMARS | pessoa certa |
| E-09 | Em out/2011, um teste de recuperação de desastre deixou dados de teste ativos na mesa de lead market making e a firma perdeu ~US$7,5 milhões na segunda-feira seguinte; as correções foram limitadas ao sistema e ao checklist daquele caso. | consultável | Risco, compliance | pessoa certa |

## F. Controles, limites e procedimentos existentes

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | Não há procedimento de resposta a incidentes que oriente o pessoal quando um sistema se comporta de forma anormal. | T0 | Gestão, compliance | pessoa certa |
| F-02 | Não há critério escrito sobre quando desconectar um sistema defeituoso do mercado. | T0 | Gestão, compliance | pessoa certa |
| F-03 | Limites de posição existem para alguns grupos de trading, mas não consideram a exposição de ordens ainda em aberto. | consultável | Risco | pessoa certa |
| F-04 | Não há limites de capital agregados da firma ligados a controles automáticos que impeçam a entrada de ordens. | consultável | Risco | pessoa certa |
| F-05 | Há uma regra de mercado (acesso ao mercado, Rule 15c3-5) que exige controles pré-envio de ordens; o inventário de controles feito pela compliance não considerou falhas dentro do SMARS. | consultável | Compliance | formal |
| F-06 | A certificação anual do CEO sobre esses controles, de março/2012, foi redigida atestando "processos" e não conformidade. | consultável | Compliance | formal |

## G. Ações possíveis e seus efeitos

| ID | Ação do engenheiro | Efeito | Acesso |
|---|---|---|---|
| G-01 | Cancelar as ordens parent no OMS. | Nada muda no SMARS: o OMS já as considera preenchidas e a informação não chega ao SMARS. As ordens child seguem sendo geradas. | teste |
| G-02 | Reiniciar os processos do SMARS em todos os servidores. | Todos voltam em poucos minutos. O smars-08 volta ao mesmo build, e novas parent com o flag voltam a gerar o tráfego anômalo. As posições já acumuladas permanecem. Perdem-se alguns minutos. | teste |
| G-03 | Identificar o servidor anômalo (B-14) e derrubá-lo, mantendo os outros sete como estão. | Em 1 a 2 minutos o fluxo anômalo cessa: as novas parent passam aos sete servidores com o código correto. Ordens já enviadas às bolsas ainda podem ser executadas por alguns instantes. As posições acumuladas permanecem e precisam ser liquidadas. | teste |
| G-04 | Desinstalar/reverter o código novo dos sete servidores "bons" para voltar à versão anterior. | Piora. Novas parent com o flag passam a acionar o Power Peg também nesses servidores; o tráfego anômalo cresce e se espalha por quase todos os papéis negociados. Cada servidor leva alguns minutos para ser revertido. | teste |
| G-05 | Derrubar as sessões de conexão com as bolsas (rede) / desligar o roteamento. | Novas ordens deixam de chegar às bolsas. Ordens já em aberto nos livros podem continuar até serem canceladas (alguns centros as cancelam na desconexão, outros não). As posições acumuladas permanecem. Os clientes ficam sem roteamento; outras áreas da firma que negociam pelo SMARS param até a religação. | teste |
| G-06 | Bloquear na entrada (gateway) as ordens parent que trazem o flag do programa novo. | Novas parent com o flag deixam de chegar ao SMARS e o smars-08 deixa de ser acionado. Parent já em andamento seguem gerando child até o servidor ser parado. Clientes elegíveis ao programa ficam sem esse fluxo. | teste |
| G-07 | Pedir à bolsa que cancele as negociações. | A bolsa responde que só decide cancelamentos após a análise de preços; mais tarde cancela trades com variação de 30% ou mais sobre o preço de abertura em seis ações. O resto fica valendo. | pessoa certa (contato na bolsa) |
| G-08 | Começar a liquidar as posições enquanto o fluxo continua. | A liquidação consegue vender parte da posição, mas o fluxo anômalo continua criando novas; o preço de saída piora pela pressão da própria firma no mercado. | teste |
| G-09 | Avisar os clientes para enviarem ordens a outros destinos. | A firma já fez isso durante o evento; parte dos clientes de market making volta a operar com a firma no fim do dia. | público |
| G-10 | Trocar o flag por configuração no SMARS (desligar a lógica do flag). | Não há chave de configuração separada para o flag; ele está no código dos dois builds. Sem efeito prático. | teste |
| G-11 | Ligar para o desenvolvedor do código novo. | Ele confirma que o código novo foi feito para substituir o Power Peg e usar o mesmo flag, e diz que o código novo foi testado. Ele não sabe do estado do smars-08. | pessoa certa |

## H. Pistas falsas e ruído plausível

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| H-01 | O mercado vem de uma sequência de problemas recentes (IPO de rede social em maio/2012 com falhas na bolsa Nasdaq, flash crash de 2010). O CEO da firma criticou publicamente a Nasdaq naquele episódio. | contexto | Imprensa, colegas | público |
| H-02 | O programa novo da bolsa começa hoje; alguém na mesa sugere que "é problema da bolsa". A bolsa afirma que seus sistemas funcionam normalmente e os circuit breakers operam. | T+5 min | Mesa, bolsa | público |
| H-03 | Rede e feed de cotações: pequenos atrasos que são normais na abertura, sem relação com o problema. | T+3 min | Rede | teste |
| H-04 | Segurança: não há logins incomuns, acessos externos nem alterações de configuração fora da janela de mudança nos servidores. | T+10 min | Segurança, NOC | teste |
| H-05 | Nenhum trader da firma enviou ordens manuais fora do padrão; as 212 parent têm tamanhos normais de varejo. | T+5 min | Mesa | pessoa certa |
| H-06 | O incidente de out/2011 (dados de teste na mesa de lead market making) é um sistema diferente; não há relação com o SMARS. | consultável | Risco | pessoa certa |
| H-07 | Alguém lembra que a unidade de market making da firma também envia ordens; essa unidade opera normalmente e suas posições estão dentro dos limites. | T+10 min | Mesa | pessoa certa |
| H-08 | O CEO, depois, descreve o episódio como "problema de infraestrutura" e "mais problema de rede do que de ferramentas quantitativas". | T+1 dia | Imprensa | público |
| H-09 | Em 2/ago circulam relatos de fontes anônimas de que um software antigo "multiplicava os negócios por mil" ao ser reativado. | T+1 dia | Imprensa | público |

## I. Pessoas e comunicação

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| I-01 | A equipe de tecnologia tenta identificar o problema em ambiente de produção, ao vivo, sem protocolo definido, enquanto o fluxo continua. | T0 em diante | Gestão de tecnologia | público |
| I-02 | Quem decide parar o fluxo, ou cortar a conexão, não está definido; a decisão passa por gestão de tecnologia e executivos, e demora. | T0 em diante | Gestão | pessoa certa |
| I-03 | A comunicação externa inicial é de que "ocorreu uma questão de tecnologia" na unidade de market making; a firma pede a clientes que enviem ordens para outros lugares. | T+30 min | Comunicação, mesa | público |
| I-04 | O CEO está se recuperando de cirurgia no joelho e comparece ao trabalho no dia seguinte. | T+1 dia | Gestão | público |
| I-05 | Contrapartes e câmara de compensação perguntam sobre a exposição da firma. | T+1h | Risco, financeiro | pessoa certa |

## J. Desfecho e consequências

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| J-01 | O fluxo de ordens indevidas para após aproximadamente 45 minutos de pregão. | T+45 min | Mesa, NOC | público |
| J-02 | Total após a parada: 212 ordens parent resultaram em milhões de ordens child, mais de 4 milhões de execuções em 154 ações e mais de 397 milhões de ações negociadas. | T+1h | Operações, relatórios de execução | pessoa certa |
| J-03 | Posição líquida resultante: comprada de cerca de US$3,5 bilhões em 80 ações; vendida de cerca de US$3,15 bilhões em 74 ações. | T+1h | Risco, PMON corrigido | pessoa certa |
| J-04 | Ao longo do dia as ações são vendidas/compradas para zerar as posições. A firma declara no dia seguinte que vendeu todas. | T+1 a T+1 dia | Mesa | público |
| J-05 | A perda é anunciada como cerca de US$440 milhões antes de impostos (2/ago). A SEC depois fala em mais de US$460 milhões. | T+1 dia / 2013 | Comunicado; ordem da SEC | público |
| J-06 | A firma tinha cerca de US$365 milhões em caixa e equivalentes em 31/jul. | consultável | Financeiro | pessoa certa |
| J-07 | A ação da firma cai cerca de 33% no dia 1 (fecha perto de US$6,94, vinda de ~US$10,33) e cai quase 60% adicional no dia seguinte (queda de cerca de 77% em dois dias). | T+6h / T+1 dia | Mercado | público |
| J-08 | A firma comunica que está em conformidade com os requisitos de capital líquido, que os clientes não foram prejudicados e que examinará alternativas estratégicas e de financiamento. | T+1 dia | Comunicado | público |
| J-09 | Um grupo de investidores (Jefferies, Blackstone, Getco, Stephens, Stifel, TD Ameritrade) injeta US$400 milhões em ações preferenciais conversíveis (anúncio 5-6/ago). | T+4 a 5 dias | Comunicado | público |
| J-10 | Em dezembro de 2012 a firma anuncia fusão com a Getco; concluída em julho de 2013 (KCG Holdings). | meses depois | Imprensa | público |
| J-11 | Em 16/out/2013 a SEC emite ordem: censura, multa de US$12 milhões e consultor independente. Os achados incluem violação da regra de acesso ao mercado e das regras de venda a descoberto (parte das ordens eram vendas não marcadas como short e sem localização de ações). | 2013 | Ordem da SEC | público |
| J-12 | A firma teve problemas de capital líquido por causa do evento. | T+1 dia | Financeiro | pessoa certa |
