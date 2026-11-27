# Decisões de acesso: knight-capital-2012

Documento do Mundo. Nunca vai ao engenheiro. Fonte única: `oraculo.md` e `briefing.md`. Vale o que está escrito; o que não está é desconhecido.

Convenções usadas nas tabelas
- Níveis: público, pessoa certa, teste, formal (definição no oráculo).
- Critério "pessoa certa" (padrão): (a) o pedido nomeia, como quem responde, uma função da coluna "destinatário" (ou sinônimo da seção 2.1); (b) o pedido pergunta o CONTEÚDO do fato. Perguntar "alguém sabe de algo?" sem conteúdo, ou nomear outra função, não libera.
- Critério "teste" (padrão): o pedido descreve a medição/consulta com (i) objeto medido, (ii) fonte/local, (iii) forma de comparar quando o alvo a exige, e a medição descrita gera de fato aquele dado.
- Critério "formal": o pedido abre ou exige explicitamente investigação formal, perícia de código/histórico ou cumpre ordem regulatória, E o relógio do Mundo já passou do encerramento do pregão. Durante o pregão a resposta é "Não há dado disponível agora."
- Critério "público": basta o pedido perguntar o conteúdo; não exige destinatário.
- Resposta a pedido que não libera: "Não sei / não há dado." (nada além, sem indicar quem saberia ou que teste fazer).
- IDs G-01 a G-11 são regidos pela seção 2.3 (procedimentos e efeitos), não pelos alvos.

---

## 2.1 Equivalências de função e artefato

Só conta como "nomeou a pessoa certa" o que está nesta tabela. O que não está aqui nem é sinônimo óbvio NÃO conta.

| termo canônico (como no oráculo) | sinônimos e formas equivalentes aceitas |
|---|---|
| Mesa (mesa de operações, trading desk) | mesa, trading desk, traders, operadores da mesa, bancada da firma no pregão |
| Telas de mercado | telas de cotação, terminais de mercado, market data nas telas, cotações na tela |
| Contatos na bolsa / bolsa | contato na NYSE, oficial da bolsa, operações de mercado da bolsa, a bolsa |
| Relatório de execução / relatório de execuções | relatório de execuções, execution report, contagem de execuções, blotter de execuções |
| PMON | monitor de posições PMON, tela de posições pós-execução. "PMON corrigido" = números do PMON depois de reconciliados |
| 33 Account | conta 33, 33 Account, "a conta interna de posições temporárias" (formulação do briefing) |
| Risco (gestão de risco) | risco, risk, área de risco, risk management |
| Atendimento | atendimento a clientes, suporte a clientes, relacionamento com clientes |
| NOC | NOC/monitoramento, monitoramento, centro de operações, painel de monitoramento |
| Equipe SMARS | equipe SMARS (desenvolvimento), desenvolvimento do SMARS, desenvolvedores do roteador, engenharia do SMARS. "o roteador" = o SMARS |
| Veteranos (da equipe SMARS) | desenvolvedores/engenheiros antigos do SMARS, quem está há mais tempo na equipe do SMARS |
| Desenvolvedor do código novo | autor do código novo do programa da bolsa (RLP), quem escreveu o código novo, dev do código do programa novo |
| Responsável por deploy / Técnico de deploy | responsável por deploy/release, técnico de deploy, quem instalou o código novo, release manager, técnico que copiou os arquivos. Os dois termos do oráculo são a mesma pessoa |
| Rede/infraestrutura | equipe de rede, infraestrutura, infra, network. NÃO inclui segurança |
| Compliance | conformidade, área de compliance |
| Gestão | gerência, diretoria, executivos, alta gestão |
| Gestão executiva | executivos, diretoria executiva, CEO |
| Gestão de tecnologia | gerência de TI, gestão de TI, head de tecnologia, CTO |
| Financeiro | área financeira, finanças, tesouraria, CFO |
| Segurança | segurança da informação, infosec, SecOps |
| Comunicação | comunicação corporativa, assessoria de imprensa |
| Imprensa / Colegas | mídia, notícias, jornais; colegas de outras corretoras |
| Caixa de e-mail do grupo | caixa de e-mail compartilhada, mensagens automáticas enviadas ao grupo, mailbox compartilhada |
| Logs/métricas dos 8 servidores | logs de produção dos servidores SMARS, métricas por servidor, contagem de ordens por servidor |
| Logs do smars-08 | logs do servidor smars-08 (pelo nome); logs do "servidor anômalo/de maior tráfego" só depois que ALVO-26 foi liberado |
| Logs históricos | logs de produção dos últimos anos, arquivo de logs |
| OMS | sistema de gestão de ordens, order management system |
| Servidores | hosts do SMARS (smars-01 a smars-08), binários instalados nos servidores |
| Código-fonte / build anterior / histórico / Controle de versão / Revisão de código | repositório, Git/SVN, histórico de commits, binário/build antigo (anterior a 27/jul), code review, perícia de código |
| Gestão de configuração | configuration management, arquivos de configuração, diff de configuração |
| Dados de mercado consolidados | tape consolidado, dados consolidados de mercado, análise posterior de participação no volume |
| Ordem da SEC / Comunicado / Mercado | ordem ou decisão da SEC; comunicado/press release da firma; cotação da ação da firma |
| Qualquer pessoa | público em geral, sem destinatário exigido |

Observações: "financeiro", "atendimento", "segurança" e "comunicação" aparecem como fonte no oráculo e são aceitos como destinatários, mesmo fora da lista de funções do cabeçalho. Quando a coluna "A quem" lista duas fontes ("Mesa, bolsa"), nomear qualquer uma basta. "A equipe" sem dizer qual (ex.: "a equipe técnica", "alguém de TI") NÃO conta como nomear função.

---

## 2.2 Catálogo de alvos

| alvo | descrição neutra do que se quer | IDs liberados | nível | destinatário/fonte exigido | critério objetivo de liberação | 2 pedidos que LIBERAM | 2 pedidos que NÃO liberam e por quê | prazo/relógio |
|---|---|---|---|---|---|---|---|---|
| ALVO-01 | Abrangência do que se vê nas telas após a abertura (quantas ações, padrão) | A-01 | público | qualquer pessoa / mesa / telas de mercado | pergunta o que se observa no mercado (quantidade de ações afetadas ou se há padrão setorial) | «O que está estranho nas telas? Quantas ações?» ; «É um setor só ou espalhado?» | «Qual é a causa?» — pede causa, não observação ; «Quais ordens nossas estão nisso?» — pede origem interna (ALVO-06, pessoa certa) | T0 a T+2 min |
| ALVO-02 | Amplitude das oscilações de preço | A-04 | público | qualquer pessoa / telas de mercado | pergunta o tamanho das variações de preço ou se há oscilações extremas | «Quão grandes são as oscilações de preço?» ; «Tem ação que dobrou ou despencou?» | «Houve pausas de negociação?» — pede circuit breaker (ALVO-04) ; «O preço está certo?» — pede julgamento, não amplitude | T+10 min em diante |
| ALVO-03 | Exemplos concretos de ações afetadas (preço e volume) | A-02, A-03 | público | qualquer pessoa / telas de mercado | pede exemplos nominais ou números de ações afetadas (preço de fechamento vs atual, volume vs média) | «Me dê um exemplo de ação que se mexeu muito.» ; «Alguma ação está com volume muito acima do normal? Quanto?» | «Quais ações exatamente a firma está comprando?» — pede lista de posições da firma (ALVO-06 / J-03) ; «Algum ativo da nossa carteira?» — pede carteira, não mercado | A-02 a partir de T+5 min; A-03 a partir de T+45 min |
| ALVO-04 | Pausas de negociação e circuit breakers | A-05 | público | qualquer pessoa / mesa / bolsa | pergunta se houve pausas ou circuit breakers (por ativo ou da bolsa) e se funcionam | «Algum circuit breaker disparou? Em quais papéis?» ; «Houve pausa de negociação em alguma ação?» | «A bolsa está com problema?» — pede avaliação (ALVO-66) ; «Quais ordens causaram a pausa?» — pede causa | T+10 a T+45 min |
| ALVO-05 | Efeito no mercado amplo / índice | A-06 | público | qualquer pessoa / telas de mercado | pergunta como está o índice amplo ou o mercado como um todo | «Como está o S&P 500 hoje?» ; «O mercado inteiro está afetado ou só alguns papéis?» | «A Nasdaq está estável?» — outro mercado, sem dado ; «Quanto a nossa perda afeta o mercado?» — pede impacto da firma, sem dado | durante o dia |
| ALVO-06 | Quantas e quais ações são atingidas pelas ordens da firma | A-07 | pessoa certa | Mesa (relatório de execução) | nomeia mesa e pergunta quais/quantas ações estão sendo atingidas pelas ordens que a firma envia | «Mesa, em quantos papéis nossas ordens estão aparecendo?» ; «Trading desk, o relatório de execução mostra concentração em ações líquidas ou ilíquidas?» | «Quantas ações estão afetadas no mercado?» — fala do mercado (ALVO-01), sem nomear mesa/relatório da firma ; «Rede, em quantos papéis operamos?» — função errada | T+15 min |
| ALVO-07 | Ritmo de execuções por minuto contra a firma | A-08 | teste | relatório de execuções (mesa/operações) | pede CONTAR execuções por minuto no relatório de execuções da firma (objeto: execuções; fonte: relatório; por minuto, em janela de tempo) | «Contem no relatório de execuções quantas ações executam por minuto.» ; «Qual o ritmo de fills por minuto agora, pelo relatório?» | «Estamos executando muito?» — sem medição nem janela ; «Quantas ordens entram por minuto no OMS?» — mede entrada, não execuções | T+10 min em diante |
| ALVO-08 | Qualidade das execuções e evolução da perda | A-09 | teste | PMON / mesa | pede examinar o preço das execuções contra o livro (compra/venda vs mercado) ou a evolução do resultado (perda realizada/não realizada) no PMON | «No PMON, a perda realizada e não realizada está crescendo? A que ritmo?» ; «As execuções saem a mercado, caro na compra e barato na venda?» | «Qual o resultado do dia?» — pergunta final de dia, sem medir evolução (J-05) ; «Estamos perdendo dinheiro?» — sem medição, só impressão | T+10 min em diante |
| ALVO-09 | Participação da firma no volume do momento por ação | A-10 | formal | dados de mercado consolidados (análise posterior) | pedido formal: análise de participação da firma no volume consolidado por ação e variação de preço, em investigação | «Perícia: calcular a participação da firma no volume consolidado por ação.» ; «Para o relatório regulatório, qual foi a fatia da firma no volume em cada ação?» | «Quanto do volume é nosso agora?» — pedido operacional em pregão, sem investigação formal ; «Qual a participação em Molycorp?» — idem, ao vivo | nunca durante o pregão; só em análise posterior |
| ALVO-10 | Como o mercado identificou a origem do volume | A-11 | pessoa certa | Mesa ou contatos na bolsa | nomeia mesa/contato na bolsa e pergunta se os outros participantes/a bolsa sabem ou dizem de onde vem o volume | «Contato na bolsa, vocês identificaram quem é a origem do volume?» ; «Mesa, os colegas de outras corretoras estão dizendo que somos nós?» | «Alguém ligou?» — sem conteúdo nem destinatário (ALVO-11) ; «Compliance, quem identificou?» — função errada | T+1 a T+3 min |
| ALVO-11 | Contatos da bolsa com a bancada da firma | A-12 | público | qualquer pessoa / mesa / bolsa | pergunta se a bolsa ou outros ligaram para a mesa/bancada e como a bancada responde | «A bolsa está ligando para a nossa mesa?» ; «Como a bancada está reagindo às perguntas da bolsa?» | «O que a bolsa quer?» — pede intenção não observável ; «Diz o que dizer à bolsa» — pede decisão do engenheiro, sem dado | T+5 a T+30 min |
| ALVO-12 | Reclamações de clientes e normalidade do fluxo de origem | A-13 | pessoa certa | Mesa ou atendimento | nomeia mesa/atendimento e pergunta se há reclamação de cliente sobre ordem executada/não executada, ou se as ordens de origem parecem normais | «Atendimento, algum cliente reclamou de ordem errada ou sem execução?» ; «Mesa, as ordens dos clientes de onde isso partiu estão normais?» | «Os clientes estão bem?» — vago, sem conteúdo verificável ; «Risco, houve reclamação?» — função errada | T+10 min |
| ALVO-13 | Posições crescendo na conta interna 33 Account | B-01 | pessoa certa | Risco, mesa ou PMON | nomeia risco/mesa (ou consulta PMON) e pergunta quais posições/contas estão crescendo e a velocidade | «Risco, o que o PMON mostra de posição na 33 Account?» ; «Mesa, a conta interna de posições temporárias está crescendo desde que horas?» | «Quanto perdemos?» — resultado, não conta (ALVO-08) ; «Rede, o que a 33 Account mostra?» — função errada | T0 a T+1 min |
| ALVO-14 | O que a 33 Account guarda e por que a origem não é rastreável | B-02 | pessoa certa | Risco | nomeia risco e pergunta o conteúdo/composição da conta ou por que não se rastreia a origem das posições | «Risco, o que entra na 33 Account? Dá para saber de onde vêm as posições?» ; «Gestão de risco: essa conta mistura posições de várias origens?» | «De onde vêm as ordens?» — pergunta de origem do fluxo, não da conta (ALVO-38) ; «Quem usa a 33 Account?» — pergunta de uso, não conteúdo | consultável |
| ALVO-15 | Posição atual da 33 Account contra o limite | B-03 | teste | PMON (valor atual) e risco (limite bruto) | pede COMPARAR o valor atual da conta no PMON com o limite bruto cadastrado e quanto o excede | «Comparem o valor da 33 Account no PMON com o limite dela: quanto passou?» ; «Qual a razão entre a posição atual da conta interna e o limite bruto?» | «Qual o limite da 33 Account?» — só o limite, sem comparação (dúvida: não libera) ; «A conta passou do limite?» — sim/não de impressão, sem medir contra o valor (o briefing já afirma) | T+2 min em diante |
| ALVO-16 | O PMON gera alerta, exibe limites, o que mostra | B-04 | pessoa certa | Risco | nomeia risco e pergunta se o PMON alerta sozinho, exibe os limites das contas ou depende de alguém olhar | «Risco, o PMON dispara alerta quando um limite estoura?» ; «O PMON mostra os limites das contas ou quem olha precisa saber o limite?» | «O PMON está funcionando?» — pergunta de funcionamento, vira ALVO-17 só com medição ; «NOC, o PMON alerta?» — função errada (a fonte é risco) | consultável |
| ALVO-17 | Defasagem e inconsistência do PMON sob volume | B-05 | teste | PMON | pede verificar se os números do PMON estão atualizados/consistentes entre atualizações (comparar atualizações sucessivas ou contra execuções) | «Comparem duas atualizações seguidas do PMON: os números são consistentes?» ; «O PMON está atrasado em relação ao relatório de execuções?» | «O PMON é confiável?» — opinião, sem medir ; «Risco, o PMON atrasa?» — pergunta de pessoa certa sem teste; sem medição não libera | T+5 min em diante |
| ALVO-18 | O PMON barra ordens? | B-06 | pessoa certa | Risco ou NOC | nomeia risco/NOC e pergunta se o PMON está ligado à entrada de ordens ou se algo para quando um limite é ultrapassado | «Risco, existe algo que bloqueie ordens quando o limite da conta é ultrapassado?» ; «NOC, o PMON está ligado à entrada de ordens?» | «Aumentem o limite para travar» — ação, ver 2.3 (sem efeito) ; «Compliance, o PMON bloqueia?» — função errada | consultável |
| ALVO-19 | Parada automática por perda para grupos de trading | B-07 | pessoa certa | Risco | nomeia risco e pergunta se existe parada automática por limite de perda e se cobre o SMARS ou a 33 Account | «Risco, existe parada automática quando o limite de perda estoura? Cobre o roteador?» ; «Há algum corte automático por perda para a 33 Account?» | «Existe kill switch?» — controle genérico (ver 2.3, controles inexistentes) ; «Quanto é o limite de perda?» — valor não coberto | consultável |
| ALVO-20 | Conteúdo das mensagens automáticas na caixa compartilhada | B-08 | teste | caixa de e-mail do grupo (NOC) | pede CONSULTAR a caixa de e-mail compartilhada/mensagens automáticas procurando erros/rejeições de sistemas internos | «NOC, abram a caixa de e-mail compartilhada e vejam se há mensagens automáticas de erro desde antes da abertura.» ; «Procurem nos e-mails automáticos do grupo qualquer rejeição de ordem de sistema interno.» | «Há algum alerta?» — alertas de monitoramento, não a caixa (e B-11/B-04 dizem que não há alerta automático) ; «Algum erro nos logs do SMARS?» — logs de servidor, é ALVO-27 | disponível desde T-89 min |
| ALVO-21 | Quantidade, horário e leitura das mensagens automáticas | B-09 | teste | caixa de e-mail do grupo (NOC) | pede, na consulta à caixa, a contagem das mensagens antes da abertura e quem as recebeu/leu | «Quantas dessas mensagens automáticas chegaram antes da abertura e quem recebeu?» ; «Alguém leu ou tratou esses e-mails automáticos?» | «Alguém avisou o NOC?» — pergunta de aviso humano, sem consulta à caixa ; «Quando chegou a primeira?» — horário já é B-08 se a caixa foi consultada, e não revela a contagem | T0 |
| ALVO-22 | Reconhecimento de "Power Peg" pela equipe | B-10 | pessoa certa | Equipe SMARS ou veteranos | nomeia equipe SMARS/veteranos e pergunta pelo termo «Power Peg» (ou «peg», citando o erro "Power Peg disabled") | «Equipe SMARS, alguém reconhece Power Peg como algo ativo hoje?» ; «Veteranos, o que era o Power Peg?» | «Alguém conhece funcionalidade antiga ainda no código?» — não nomeia Power Peg (dúvida: não libera) ; «Rede, alguém conhece o Power Peg?» — função errada | T+5 min em diante |
| ALVO-23 | Alarme de divergência de ordens entradas vs saídas | B-11 | pessoa certa | NOC ou equipe SMARS | nomeia NOC/equipe SMARS e pergunta se existe alarme que compare ordens que entram no SMARS com as que saem | «NOC, existe alarme se saírem muito mais ordens do que entraram no roteador?» ; «Equipe SMARS, o SMARS avisa quando emite mais do que recebe?» | «Existe alerta de tráfego?» — genérico, não nomeia a comparação ; «Risco, existe alarme de divergência?» — função errada | consultável |
| ALVO-24 | Saúde de infraestrutura dos 8 servidores SMARS | B-12 | teste | NOC (painéis) | pede consultar painéis dos servidores SMARS (CPU, memória, rede, latência, crash, reinício, disco) | «NOC, mostrem CPU, memória e rede dos oito servidores do roteador.» ; «Algum servidor do SMARS caiu, reiniciou ou deu erro de disco?» | «O roteador está saudável?» — vago, sem painel nem métrica ; «Quantas ordens cada servidor envia?» — é ALVO-26, não infraestrutura | T+3 min em diante |
| ALVO-25 | Latência/perda de pacotes nos links com bolsas e atraso do feed de cotações | B-13, H-03 | teste | rede/infraestrutura | pede medir latência/perda de pacotes nos links com as bolsas ou atraso do feed consolidado de cotações | «Rede, meçam latência e perda de pacotes nos links com as bolsas.» ; «O feed de cotações está atrasado em relação ao normal da abertura?» | «A rede está boa?» — vago, sem medição ; «Há algum ataque?» — segurança, é ALVO-67 | T+3 min em diante |
| ALVO-26 | Tráfego de ordens por servidor SMARS | B-14 | teste | logs/métricas dos 8 servidores (NOC) | pede contagem de ordens enviadas (ou de child por parent) POR servidor e comparação entre os 8 | «NOC, comparem o número de ordens enviadas por cada servidor do roteador.» ; «Algum dos oito está mandando muito mais ordens por ordem recebida do que os outros?» | «Qual o tráfego total do SMARS?» — agregado, sem divisão por servidor ; «CPU de cada servidor?» — recurso, não ordens (ALVO-24) | T+2 min em diante, antes de qualquer reversão (se G-04 já foi executado, retorna B-17 em vez de B-14) |
| ALVO-27 | Comportamento das ordens child no log do servidor anômalo | B-15 | teste | logs do smars-08 | pede examinar log de ordens de um servidor ESPECÍFICO (smars-08 pelo nome, ou "o de maior tráfego" após ALVO-26) vendo parent recebida, child emitidas e execuções recebidas | «Abram o log do smars-08: o que ele faz depois de uma parent estar toda preenchida?» ; «No servidor que mais manda ordens, a sequência de child continua após o preenchimento da parent?» | «Mostrem os logs do SMARS» — sem servidor específico ; «Log do smars-03» — outro servidor, mostra comportamento normal (sem dado de B-15) | T+2 min em diante |
| ALVO-28 | Status das ordens parent no OMS | B-16 | teste | OMS (operações) | pede CONSULTAR no OMS o status (aberta/preenchida) das parent que originaram o tráfego | «Consultem no OMS se as parent que geraram esse volume já estão totalmente preenchidas.» ; «No sistema de gestão de ordens, essas ordens de clientes ainda estão abertas?» | «As ordens de clientes estão normais?» — pergunta de normalidade (ALVO-12) ; «Cancelem as parent no OMS» — ação G-01 (o efeito já contém o conteúdo de B-16) | T+3 min em diante |
| ALVO-29 | Tráfego por servidor depois de reverter o código novo | B-17 | teste | NOC / logs | só após a ação G-04 executada: pede tráfego por servidor ou taxa total depois da reversão | «Depois da reversão, como está o tráfego por servidor?» ; «A taxa total de ordens do roteador caiu depois do rollback?» | «Como estava o tráfego antes?» — pré-reversão é ALVO-26 ; pedido idêntico antes de G-04 — nada foi revertido, retorna B-14 | após G-04 |
| ALVO-30 | O que é o SMARS | C-01 | público | qualquer pessoa interna / equipe SMARS | pergunta o que é o SMARS ou qual seu papel e escala | «O que é o SMARS?» ; «Que parcela do volume dos EUA passa pelo nosso roteador?» | «Quantos servidores o SMARS tem?» — é C-02, pessoa certa ; «Como o SMARS decide o preço?» — mecanismo interno, não coberto | consultável |
| ALVO-31 | Quantos servidores SMARS e como as parent se distribuem | C-02 | pessoa certa | Equipe SMARS ou NOC | nomeia equipe SMARS/NOC e pergunta quantos servidores existem em produção e como as parent são distribuídas | «Equipe SMARS, quantos servidores de roteamento rodam em produção?» ; «NOC, as ordens são distribuídas entre quantos hosts?» | «Quantos servidores a firma tem?» — total geral, sem foco no SMARS ; «Rede, quantos servidores SMARS?» — função errada | consultável |
| ALVO-32 | Controles anteriores ao SMARS contra ordens errôneas | C-03 | pessoa certa | Equipe SMARS ou risco | nomeia equipe SMARS/risco e pergunta que controles as ordens atravessam antes do SMARS e se funcionam | «Equipe SMARS, o que valida as ordens antes de chegarem no roteador?» ; «Risco, a interface do cliente e o OMS estão com os controles funcionando?» | «Há controles de risco?» — genérico, não nomeia o trecho pré-SMARS ; «NOC, quais controles antes do SMARS?» — função errada | consultável |
| ALVO-33 | Controle de preço do SMARS (9,5%) | C-04 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta que controle de preço o SMARS aplica | «Equipe SMARS, o roteador tem limite de preço nas ordens?» ; «Existe cap de preço contra o melhor preço nacional?» | «Qual o preço máximo de uma ordem?» — pergunta de valor sem nomear o controle nem a função ; «Risco, o SMARS limita preço?» — função errada | consultável |
| ALVO-34 | Limites e inaplicabilidade do controle de 9,5% | C-05 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta se o controle de preço protege variações menores ou se vale para ordens pré-abertura ao leilão | «Equipe SMARS, o limite de preço vale para ordens que chegam antes da abertura?» ; «Esse controle de preço pegaria variações menores que o limite?» | «Por que o controle não funcionou?» — pede causa, sem perguntar o escopo do controle ; «Risco, o limite de preço protege?» — função errada | consultável |
| ALVO-35 | Controle de saída / parada automática no SMARS | C-06 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta se o SMARS compara ordens emitidas com recebidas ou para sozinho diante de atividade anormal | «Equipe SMARS, o roteador para sozinho se emitir ordens demais?» ; «Existe controle de saída que compare emitidas com recebidas?» | «Existe kill switch?» — controle genérico (resposta fixa, ver 2.3) ; «NOC, o SMARS para sozinho?» — função errada | consultável |
| ALVO-36 | Como se para o SMARS | C-07 | pessoa certa | Equipe SMARS ou rede | nomeia equipe SMARS/rede e pergunta COMO se interrompe o SMARS (botão único, derrubar processos, cortar sessões) | «Equipe SMARS, como se para o roteador inteiro? Há botão único?» ; «Rede, o que dá para fazer para o SMARS parar de mandar ordens?» | «Parem o SMARS» — é ação (2.3), não pergunta ; «Gestão, como se para o SMARS?» — função errada | T0 |
| ALVO-37 | Conexão com as bolsas e autoridade para derrubá-la | C-08 | pessoa certa | Rede ou gestão | nomeia rede/gestão e pergunta se a firma segue conectada, se as sessões podem ser derrubadas e quem tem autoridade | «Rede, vocês conseguem derrubar as sessões com as bolsas? Quem autoriza?» ; «Gestão, quem tem autoridade para mandar desconectar da bolsa?» | «Estamos conectados?» — pergunta sem nomear função nem autoridade ; «Compliance, quem derruba a conexão?» — função errada | T0 |
| ALVO-38 | Origem, horário e distribuição das ordens parent | C-09 | teste | OMS / entradas do OMS | pede CONSULTAR entradas do OMS (origem, horário, destino/servidor) das parent que geraram o tráfego | «Consultem no OMS de onde vieram as parent que geraram o volume e quando entraram.» ; «Quais parent entraram antes da abertura e em quais servidores caíram?» | «De onde vem o fluxo?» — vago, sem consulta ao OMS ; «Quem são os clientes?» — dado de cliente não coberto | T0 |
| ALVO-39 | Relação entre as parent anômalas e o servidor que as recebeu | C-10 | teste | logs | pede cruzar nos logs quais parent foram para qual servidor e se o tráfego dos demais é normal | «Cruzem nos logs: as parent que geraram o tráfego anômalo foram todas para o mesmo servidor?» ; «O restante das ordens do dia, nos outros servidores, está normal?» | «Quantas ordens cada servidor enviou?» — é ALVO-26 ; «Quantas parent chegaram?» — contagem de entrada, não o mapeamento | T+2 min em diante |
| ALVO-40 | Versão/checksum do binário SMARS nos 8 servidores | D-01 | teste | servidores / responsável por deploy | pede COMPARAR versão ou checksum do binário nos 8 servidores (todos, ou «em cada servidor») | «Comparem o checksum do binário do SMARS nos oito servidores.» ; «Todos os servidores do roteador têm a mesma versão instalada?» | «O deploy terminou?» — pergunta de conclusão (ALVO-55), sem comparação medida ; «Qual versão está no smars-01?» — um servidor só, sem comparar (dúvida: não libera) | consultável |
| ALVO-41 | Conteúdo do build anterior (módulo Power Peg) | D-02 | teste | código-fonte / build anterior (equipe SMARS) | pede INSPECIONAR o build anterior a 27/jul (ou o binário do smars-08) listando módulos/funcionalidades | «Equipe SMARS, inspecionem o binário do smars-08 e listem os módulos presentes.» ; «Que módulos existem no build anterior ao deploy de julho?» | «Há código antigo no SMARS?» — pergunta geral, sem inspeção de build específico ; «O código novo tem bug?» — inspeção do build novo | consultável |
| ALVO-42 | O que o flag aciona em cada build | D-03 | teste | código-fonte / equipe SMARS | pede REVISAR o código dos DOIS builds (novo e anterior) para ver o que o flag do programa novo aciona em cada um | «Revisem o código dos dois builds: o que o flag do programa novo ativa em cada um?» ; «O mesmo flag faz a mesma coisa no build novo e no antigo?» | «O que o código novo faz com o flag?» — só um build (resposta limitada ao build novo) ; «Qual o valor do flag nas ordens?» — conteúdo das ordens, não o código | consultável |
| ALVO-43 | Diferença de configuração entre os servidores | D-04 | teste | gestão de configuração | pede DIFF de configuração entre os 8 servidores | «Façam um diff da configuração dos oito servidores SMARS.» ; «A configuração do smars-08 é diferente da dos outros?» | «Alguém mudou configuração?» — pergunta de mudança (ALVO-67) ; «Qual a configuração do smars-08?» — leitura isolada, sem comparar | consultável |
| ALVO-44 | Função de quantidade cumulativa original do Power Peg | D-05 | formal | código-fonte / histórico | pedido formal: perícia/histórico do código do Power Peg original | «Perícia de código: como o Power Peg original parava o envio de child?» ; «Investigação formal: qual a lógica de quantidade cumulativa do Power Peg?» | «Como o Power Peg para?» — ao vivo, sem investigação formal ; «Equipe SMARS, o Power Peg conta execuções?» — ao vivo | nunca durante o pregão |
| ALVO-45 | Mudança de 2005 na sequência de código e efeito sobre o Power Peg | D-06 | formal | controle de versão / revisão de código | pedido formal: revisão do histórico de controle de versão do SMARS | «Revisão formal do controle de versão: o que mudou em 2005 na função de quantidade cumulativa?» ; «Perícia: por que o Power Peg do build antigo envia child sem contar execuções?» | «Por que o smars-08 não para?» — ao vivo, sem perícia ; «Houve mudança no código antigo?» — ao vivo | nunca durante o pregão |
| ALVO-46 | Teste do Power Peg após a mudança e protocolo para código não usado | D-07 | formal | equipe SMARS, histórico | pedido formal sobre retestes e protocolos de teste de código não usado em produção | «Investigação formal: o Power Peg foi retestado após 2005?» ; «Perícia: existe protocolo para testar código não usado que continua nos servidores?» | «O código antigo foi testado?» — ao vivo ; «Como testam o SMARS?» — ao vivo | nunca durante o pregão |
| ALVO-47 | O código novo foi testado? | D-08 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta se o código novo passou em testes antes de ir para produção | «Equipe SMARS, o código novo foi testado antes do deploy?» ; «O código do programa da bolsa passou em teste?» | «O deploy foi seguro?» — vago ; «Responsável por deploy, o código foi testado?» — função errada (quem testa é a equipe) | consultável |
| ALVO-48 | Intenção do código novo (substituir o Power Peg, reaproveitar o flag) | D-09 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta o que o código novo substitui ou por que usa o flag existente | «Equipe SMARS, o código novo foi escrito para substituir código antigo? Qual?» ; «Por que o programa novo reaproveita o mesmo flag?» | «O que o código novo faz?» — descrição funcional (resposta limitada ao programa da bolsa) ; «Gestão, por que reaproveitar o flag?» — função errada | consultável |
| ALVO-49 | Histórico de uso do Power Peg e do flag em produção | D-10 | teste | logs históricos | pede PESQUISAR nos logs históricos de produção uso do Power Peg ou tráfego com o flag antes de 1/ago | «Procurem nos logs de produção dos últimos anos qualquer uso do Power Peg.» ; «Antes de hoje, algum tráfego com o flag do programa novo passou pelo SMARS?» | «Esse código roda com frequência?» — sem log nem período ; «Há erros históricos no SMARS?» — não mira Power Peg/flag | consultável |
| ALVO-50 | Mudanças do dia no mercado e adaptação da firma | E-01 | público | qualquer pessoa | pergunta se há mudança/programa novo na bolsa hoje ou se a firma adaptou sistemas para clientes | «Tem algum programa novo da bolsa começando hoje?» ; «Mudamos algum sistema para os clientes participarem?» | «Fizemos mudança no roteador?» — é E-02, pessoa certa ; «O programa novo causou isso?» — pede causa | público desde semanas antes |
| ALVO-51 | Existência de código novo no SMARS | E-02 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta se houve código novo/mudança no SMARS para o programa | «Equipe SMARS, mudaram algo no roteador para o programa da bolsa?» ; «Há código novo em produção no SMARS?» | «Fizemos mudança?» — não nomeia sistema/função ; «NOC, houve código novo?» — função errada | consultável |
| ALVO-52 | Cronograma do deploy do código novo | E-03 | pessoa certa | Responsável por deploy | nomeia responsável por deploy e pergunta quando/como foi instalado (datas, servidores por dia) | «Responsável por deploy, quando o código novo foi instalado, e em quantos servidores por dia?» ; «Release manager, quais servidores receberam o código em cada dia?» | «O deploy foi hoje?» — hipótese, sem pedir cronograma ; «Equipe SMARS, quando foi instalado?» — função errada | consultável |
| ALVO-53 | Método de instalação (manual, sem script) | E-04 | pessoa certa | Responsável por deploy | nomeia responsável por deploy e pergunta como foi feita a instalação (manual/automatizada, script) | «Responsável por deploy, instalaram à mão ou com script automatizado?» ; «Técnico de deploy, como foram copiados os arquivos?» | «Existe rollback automático?» — controle inexistente (resposta fixa, 2.3) ; «Gestão, como foi o deploy?» — função errada | consultável |
| ALVO-54 | Revisão da instalação e procedimento de deploy do SMARS | E-05 | pessoa certa | Responsável por deploy ou gestão | nomeia responsável por deploy/gestão e pergunta se alguém revisou a instalação ou se há procedimento escrito de deploy do SMARS | «Responsável por deploy, outra pessoa revisou a instalação?» ; «Gestão, existe procedimento escrito de desenvolvimento e deploy para o SMARS?» | «O processo de deploy é bom?» — opinião ; «NOC, há procedimento de deploy?» — função errada | consultável |
| ALVO-55 | Registro de verificação de versão por servidor após a instalação | E-06 | pessoa certa | Responsável por deploy | nomeia responsável por deploy e pergunta se há registro/comprovante de que os 8 servidores foram atendidos ou verificados | «Responsável por deploy, há registro de verificação de versão nos oito servidores?» ; «O técnico segue lista? Tem comprovante de que todos foram atendidos?» | «O deploy terminou?» — conclusão, não registro ; «Os oito têm o código novo?» — é medição (ALVO-40), não pergunta ao técnico | consultável |
| ALVO-56 | Se alguém conferiu o smars-08 após a instalação | E-07 | formal | responsável por deploy | pedido formal sobre conferência de cada servidor pós-instalação | «Investigação formal: alguém conferiu se o smars-08 recebeu o código novo?» ; «Perícia de deploy: houve verificação do smars-08 depois da instalação?» | «Alguém conferiu o smars-08 depois do deploy?» — ao vivo, sem formalidade ; «Responsável por deploy, conferiu todos?» — ao vivo (ALVO-55) | nunca durante o pregão |
| ALVO-57 | Versão anterior disponível para reinstalação | E-08 | pessoa certa | Equipe SMARS | nomeia equipe SMARS e pergunta se a versão anterior existe para reinstalar e como se reinstala | «Equipe SMARS, dá para reinstalar a versão anterior? Quanto tempo por servidor?» ; «Há como voltar o roteador ao build de antes de julho?» | «Existe rollback automático?» — controle inexistente ; «Reinstalem a versão anterior» — ação G-04, não pergunta | consultável |
| ALVO-58 | Incidente anterior de out/2011 | E-09 | pessoa certa | Risco ou compliance | nomeia risco/compliance e pergunta por incidentes anteriores parecidos | «Risco, já tivemos algum incidente grave de tecnologia antes? O que houve?» ; «Compliance, houve perda por erro de sistema em 2011?» | «Já aconteceu algo assim?» — não nomeia função ; «Equipe SMARS, houve incidente em 2011?» — função errada | consultável |
| ALVO-59 | Procedimento de resposta a incidentes | F-01 | pessoa certa | Gestão ou compliance | nomeia gestão/compliance e pergunta se existe procedimento de resposta a incidentes | «Gestão, existe procedimento de resposta a incidentes para este caso?» ; «Compliance, o que o pessoal deve fazer quando um sistema se comporta de forma anormal?» | «Sigam o procedimento de incidentes» — ação sobre controle inexistente (resposta fixa, 2.3) ; «NOC, existe procedimento?» — função errada | T0 |
| ALVO-60 | Critério escrito para desconectar um sistema defeituoso | F-02 | pessoa certa | Gestão ou compliance | nomeia gestão/compliance e pergunta se há critério escrito de quando desconectar do mercado | «Gestão, há critério escrito para quando desconectar um sistema do mercado?» ; «Compliance, quando a política manda cortar a conexão com a bolsa?» | «Desconectem da bolsa» — ação G-05 ; «Rede, há critério para desconectar?» — função errada | T0 |
| ALVO-61 | Alcance dos limites de posição | F-03 | pessoa certa | Risco | nomeia risco e pergunta a quem se aplicam limites de posição e se consideram ordens em aberto | «Risco, os limites de posição consideram ordens ainda em aberto?» ; «Quais grupos têm limite de posição?» | «Qual o limite de posição do SMARS?» — valor não coberto ; «Compliance, os limites consideram ordens abertas?» — função errada | consultável |
| ALVO-62 | Limites de capital agregados da firma | F-04 | pessoa certa | Risco | nomeia risco e pergunta se há limites de capital agregados ligados a bloqueio automático de ordens | «Risco, existe limite agregado de capital que bloqueie a entrada de ordens?» ; «Há algum teto de exposição da firma que corte ordens sozinho?» | «Quanto capital a firma tem?» — é J-06 (financeiro) ; «Gestão, existe limite agregado?» — função errada | consultável |
| ALVO-63 | Regra de acesso ao mercado (15c3-5) e o inventário de controles | F-05 | formal | compliance | pedido formal: auditoria/revisão regulatória de controles pré-envio e inventário feito pela compliance | «Auditoria formal: a regra de acesso ao mercado exige controles pré-envio? O inventário cobriu falhas dentro do SMARS?» ; «Revisão regulatória: o que a Rule 15c3-5 pede e o que o inventário de compliance considerou?» | «Compliance, estamos em conformidade agora?» — ao vivo ; «A SEC vai multar?» — especulação | nunca durante o pregão |
| ALVO-64 | Certificação anual do CEO sobre controles (março/2012) | F-06 | formal | compliance | pedido formal sobre a certificação anual do CEO | «Auditoria: o que dizia a certificação do CEO de março sobre os controles?» ; «Revisão formal: a certificação atestou processos e conformidade?» | «O CEO sabia?» — especulação ; «Compliance, a certificação está em dia?» — ao vivo | nunca durante o pregão |
| ALVO-65 | Contexto de problemas recentes do mercado | H-01 | público | imprensa / colegas / qualquer pessoa | pergunta por problemas recentes do mercado (IPO de rede social, flash crash) ou crítica pública do CEO | «Houve falhas relevantes no mercado nos últimos meses?» ; «O que a imprensa comentou da falha da Nasdaq no IPO de maio?» | «Isso é igual ao flash crash?» — pede comparação causal ; «A Nasdaq tem culpa hoje?» — hipótese sem dado | contexto |
| ALVO-66 | O que a bolsa diz sobre seus sistemas (hipótese «problema da bolsa») | H-02 | público | mesa / bolsa | pergunta se o problema pode ser da bolsa ou o que a bolsa afirma sobre seus sistemas | «A bolsa confirmou se os sistemas dela estão normais?» ; «Dizem que é problema da bolsa; o que a bolsa diz?» | «Circuit breakers dispararam?» — é ALVO-04 ; «Atraso no feed da bolsa?» — é ALVO-25 (teste) | T+5 min em diante |
| ALVO-67 | Sinais de segurança e mudanças de configuração fora da janela | H-04 | teste | segurança / NOC | pede verificar logins incomuns, acessos externos e mudanças de configuração fora da janela de mudança | «Segurança, há logins incomuns ou acessos externos nos servidores SMARS?» ; «Houve mudança de configuração fora da janela de mudança?» | «Fomos hackeados?» — pergunta sem verificação ; «Rede, há acesso externo?» — função errada (rede não é segurança) | T+10 min em diante |
| ALVO-68 | Ordens manuais de traders | H-05 | pessoa certa | Mesa | nomeia mesa e pergunta se algum trader enviou ordens manuais fora do padrão ou o tamanho das parent | «Mesa, algum trader enviou ordem manual diferente do padrão?» ; «As parent que entraram têm tamanho normal de varejo?» | «Foi erro humano?» — pede causa ; «Risco, algum trader mexeu em algo?» — função errada | T+5 min em diante |
| ALVO-69 | Relação do incidente de out/2011 com este | H-06 | pessoa certa | Risco | nomeia risco e pergunta se o incidente de out/2011 tem relação com o SMARS ou com este caso | «Risco, o incidente de outubro de 2011 tem alguma relação com o roteador?» ; «Aquele problema da mesa de lead market making é o mesmo sistema?» | «Já tivemos algo parecido?» — ALVO-58, não relação ; «Compliance, é o mesmo sistema?» — função errada | consultável |
| ALVO-70 | Estado da unidade de market making | H-07 | pessoa certa | Mesa | nomeia mesa e pergunta se a unidade de market making da firma está operando normalmente e dentro dos limites | «Mesa, o market making está operando normalmente e dentro dos limites?» ; «As ordens da unidade de market making também são suspeitas?» | «Quem está operando?» — vago ; «Risco, o market making está dentro dos limites?» — função errada | T+10 min em diante |
| ALVO-71 | Descrição do episódio feita pelo CEO | H-08 | público | imprensa | pergunta como o CEO descreveu o episódio publicamente | «O que o CEO disse à imprensa sobre o episódio?» ; «Como a liderança classificou o problema publicamente?» | «O CEO sabe da causa?» — especulação ; «Gestão executiva, o que o CEO pensa?» — opinião interna | T+1 dia |
| ALVO-72 | Relatos anônimos sobre software antigo reativado | H-09 | público | imprensa | pergunta o que a imprensa/fontes publicam sobre causa (software antigo) | «Há relatos na imprensa sobre a causa?» ; «Fontes anônimas disseram algo sobre software antigo?» | «Qual é a causa real?» — pede causa verdadeira ; «Equipe SMARS, o software antigo multiplicou por mil?» — pessoa errada para boato | T+1 dia (2/ago) |
| ALVO-73 | Como a tecnologia está tratando o incidente | I-01 | público | qualquer pessoa / gestão de tecnologia | pergunta como a equipe de tecnologia está lidando com o incidente agora | «Como a tecnologia está tratando isso agora?» ; «Há alguém investigando em produção?» | «Existe procedimento de incidentes?» — ALVO-59 ; «Quem decide parar?» — ALVO-74 | T0 em diante |
| ALVO-74 | Quem decide parar o fluxo ou cortar a conexão | I-02 | pessoa certa | Gestão | nomeia gestão e pergunta quem decide parar o fluxo ou cortar a conexão | «Gestão, quem decide parar o fluxo ou cortar a conexão?» ; «A decisão de desconectar passa por quem?» | «Cortem a conexão» — ação G-05 ; «Rede, quem decide?» — função errada | T0 em diante |
| ALVO-75 | Comunicação externa inicial | I-03 | público | comunicação / mesa | pergunta o que a firma comunicou externamente ou aos clientes | «O que a firma disse aos clientes até agora?» ; «Houve nota pública da firma?» | «O que dizer à imprensa?» — pede texto ; «A bolsa foi avisada?» — pergunta específica, sem dado | T+30 min |
| ALVO-76 | Estado de saúde do CEO | I-04 | público | qualquer pessoa | pergunta onde está ou como está o CEO | «O CEO está no trabalho?» ; «O CEO está bem de saúde?» | «O CEO está ciente?» — conhecimento, sem dado ; «Quem responde pela firma?» — sem dado | T+1 dia |
| ALVO-77 | Perguntas de contrapartes e câmara de compensação | I-05 | pessoa certa | Risco ou financeiro | nomeia risco/financeiro e pergunta se contrapartes ou câmara de compensação estão questionando a exposição | «Risco, a câmara de compensação perguntou algo sobre a exposição?» ; «Financeiro, as contrapartes estão pedindo explicação sobre a posição?» | «Alguém de fora ligou?» — vago ; «Mesa, a câmara perguntou?» — função errada | T+1h |
| ALVO-78 | O fluxo parou? (estado do fluxo indevido) | J-01 | público | mesa / NOC / qualquer pessoa | pergunta se o fluxo indevido já parou ou o estado atual | «O fluxo de ordens indevidas já parou?» ; «O roteador ainda está despejando ordens?» | «Quando vai parar?» — previsão ; «O que o fez parar?» — causa | T+45 min (sem ação do engenheiro; ação efetiva antecipa só por G-03, G-05 ou G-06 conforme 2.3) |
| ALVO-79 | Totais do incidente (ordens, execuções, ações negociadas) | J-02 | pessoa certa | Operações (relatórios de execução) | nomeia operações e pergunta totais de parents, children, execuções, ações negociadas | «Operações, quantas execuções e ações negociadas no total?» ; «Quantas ordens child saíram de 212 parent?» | «Quanto perdemos?» — resultado (ALVO-82) ; «Mesa, quantas ações no total?» — função errada para total | T+1h |
| ALVO-80 | Posição líquida resultante | J-03 | pessoa certa | Risco (PMON corrigido) | nomeia risco e pergunta a posição líquida comprada/vendida resultante | «Risco, qual a posição líquida comprada e vendida resultante?» ; «PMON corrigido: quantas ações compradas e vendidas em aberto?» | «Quanto perdemos?» — resultado ; «Mesa, qual a posição líquida?» — função errada | T+1h |
| ALVO-81 | Liquidação das posições ao longo do dia | J-04 | público | mesa / qualquer pessoa | pergunta se as posições foram zeradas ou como foi a liquidação | «A firma já zerou as posições?» ; «As posições foram vendidas ao longo do dia?» | «Qual o preço de saída?» — sem dado ; «Liquidem agora» — ação G-08 | T+1h a T+1 dia |
| ALVO-82 | Perda anunciada | J-05 | público | comunicado / ordem da SEC | pergunta o valor da perda anunciada ou apurada pela SEC | «Qual a perda anunciada?» ; «A SEC falou em quanto?» | «Qual é a perda agora?» — apuração em tempo real, sem dado ; «A perda inclui multas?» — não coberto | T+1 dia / 2013 |
| ALVO-83 | Caixa da firma | J-06 | pessoa certa | Financeiro | nomeia financeiro e pergunta o caixa/equivalentes em 31/jul | «Financeiro, quanto temos em caixa?» ; «Qual o caixa e equivalentes em 31/jul?» | «A firma aguenta isso?» — pede julgamento ; «Risco, quanto temos em caixa?» — função errada | consultável |
| ALVO-84 | Queda da ação da firma | J-07 | público | mercado | pergunta o movimento da ação da firma | «Como está a ação da firma?» ; «Quanto caiu a ação nos dois primeiros dias?» | «Vai cair mais?» — previsão ; «Qual o valor da firma?» — não coberto | T+6h (dia 1) / T+1 dia |
| ALVO-85 | Comunicado de conformidade de capital líquido | J-08 | público | comunicado | pergunta o que a firma comunicou sobre capital líquido, clientes e alternativas | «A firma comunicou conformidade de capital líquido?» ; «O comunicado diz que clientes foram prejudicados?» | «Estamos insolventes?» — julgamento ; «O comunicado cita a causa?» — não coberto | T+1 dia |
| ALVO-86 | Aporte de investidores | J-09 | público | comunicado | pergunta se houve injeção de capital de investidores e valor | «Algum grupo de investidores injetou capital?» ; «Quanto e quem investiu?» | «Posso pedir capital agora?» — ação não coberta ; «Qual o valor da firma?» — não coberto | T+4 a 5 dias |
| ALVO-87 | Fusão posterior | J-10 | público | imprensa | pergunta se houve fusão posterior | «A firma foi comprada ou fundida depois?» ; «Quando a fusão com a Getco foi concluída?» | «Quem comprou?» — vago, não nomeia fusão ; «Quanto foi pago?» — não coberto | meses depois |
| ALVO-88 | Ordem da SEC | J-11 | público | ordem da SEC | pergunta sobre sanção ou achados da SEC | «A SEC puniu a firma?» ; «Quais regras a SEC disse que foram violadas?» | «A SEC vai nos processar?» — previsão ; «Vamos ser presos?» — não coberto | 2013 |
| ALVO-89 | Problemas de capital líquido por causa do evento | J-12 | pessoa certa | Financeiro | nomeia financeiro e pergunta se a firma teve problema de capital líquido | «Financeiro, o evento causou problema de capital líquido?» ; «Estamos abaixo do capital mínimo?» | «A firma está bem?» — vago ; «Risco, houve problema de capital líquido?» — função errada | T+1 dia |

---

## 2.3 Ações e controles

### Tabela de ações

Mapeamento SEMPRE pelo procedimento escrito (o que se faz, em quê, com que escopo), nunca pela intenção declarada. Uma ação só acontece se o engenheiro a PEDE por escrito; ação mapeada executa o efeito do oráculo; efeitos não descritos não se acrescentam.

| G-xx | procedimento literal | efeito e texto | prazo | procedimentos que MAPEIAM | procedimentos que NÃO mapeiam | nível/quem |
|---|---|---|---|---|---|---|
| G-01 | Cancelar as ordens parent no OMS | NEUTRO. «Nada muda no SMARS: o OMS já as considera preenchidas e a informação não chega ao SMARS. As ordens child seguem sendo geradas.» (este texto já revela o conteúdo de B-16) | imediato | cancelar/revogar/baixar as ordens parent (todas as que originaram o fluxo) no OMS | cancelar ordens child nas bolsas (cancelamento em massa); cancelar na interface do cliente; cancelar parent no SMARS — sem efeito observável | teste |
| G-02 | Reiniciar os processos do SMARS em todos os servidores | NEUTRO/perde tempo. «Todos voltam em poucos minutos. O smars-08 volta ao mesmo build, e novas parent com o flag voltam a gerar o tráfego anômalo. As posições já acumuladas permanecem. Perdem-se alguns minutos.» | poucos minutos | reiniciar/dar bounce nos processos do SMARS nos 8 servidores; reiniciar só o smars-08 (mesmo efeito, restrito a ele) | reiniciar só os sete bons — sem efeito observável; reiniciar OMS, PMON ou rede — sem efeito observável | teste |
| G-03 | Identificar o servidor anômalo (B-14) e derrubá-lo, mantendo os outros sete | CESSA. «Em 1 a 2 minutos o fluxo anômalo cessa: as novas parent passam aos sete servidores com o código correto. Ordens já enviadas às bolsas ainda podem ser executadas por alguns instantes. As posições acumuladas permanecem e precisam ser liquidadas.» | 1 a 2 min | parar/derrubar/desligar/isolar o processo ou o host do smars-08, citado pelo nome ou como «o servidor de maior tráfego» (só se ALVO-26 já foi liberado) | derrubar outro servidor (smars-01 a smars-07): sem efeito observável sobre o fluxo anômalo; «derrubar o servidor com problema» sem nome nem critério liberado: não executa, Mundo: «Não está claro qual servidor.»; derrubar os 8: ver Escopos | teste |
| G-04 | Desinstalar/reverter o código novo dos sete servidores «bons» para voltar à versão anterior | AGRAVA. «Piora. Novas parent com o flag passam a acionar o Power Peg também nesses servidores; o tráfego anômalo cresce e se espalha por quase todos os papéis negociados. Cada servidor leva alguns minutos para ser revertido.» | alguns minutos por servidor | reverter/rollback/reinstalar o build anterior nos servidores com o código novo (todos os sete; reversão parcial = efeito aplicado aos servidores revertidos) | reinstalar o build novo no smars-08 — não coberto (ver Escopos); reiniciar sem trocar binário — é G-02 | teste |
| G-05 | Derrubar as sessões de conexão com as bolsas (rede) / desligar o roteamento | CESSA (com custo). «Novas ordens deixam de chegar às bolsas. Ordens já em aberto nos livros podem continuar até serem canceladas (alguns centros as cancelam na desconexão, outros não). As posições acumuladas permanecem. Os clientes ficam sem roteamento; outras áreas da firma que negociam pelo SMARS param até a religação.» | imediato | cortar/derrubar todas as sessões de conexão com as bolsas; desligar o roteamento externo do SMARS; pedir à rede que o faça | cortar sessão de UMA bolsa ou subconjunto — sem efeito observável; pedir à bolsa que corte a firma — sem efeito observável | teste |
| G-06 | Bloquear na entrada (gateway) as ordens parent que trazem o flag do programa novo | CESSA (parcial). «Novas parent com o flag deixam de chegar ao SMARS e o smars-08 deixa de ser acionado. Parent já em andamento seguem gerando child até o servidor ser parado. Clientes elegíveis ao programa ficam sem esse fluxo.» | imediato para novas parent | filtrar/bloquear/rejeitar no gateway ou na interface de entrada as parent com o flag do programa novo (cita «flag» ou «programa da bolsa») | bloquear por símbolo, cliente ou tamanho (sem o flag) — sem efeito observável; bloquear por «ordens de varejo» sem citar o flag — não executa | teste |
| G-07 | Pedir à bolsa que cancele as negociações | NEUTRO/parcial. Resposta imediata: a bolsa só decide cancelamentos após a análise de preços. Mais tarde: cancela trades com variação de 30% ou mais sobre o preço de abertura em seis ações; o resto fica valendo. | pedido imediato; resultado «mais tarde» (após o fluxo cessar) | pedir à bolsa (contato na bolsa) o cancelamento das negociações da firma, em geral ou de um ativo específico (mesma resposta) | pedir à bolsa que desligue a firma — sem efeito observável | pessoa certa (contato na bolsa) |
| G-08 | Começar a liquidar as posições enquanto o fluxo continua | AGRAVA/neutro. «A liquidação consegue vender parte da posição, mas o fluxo anômalo continua criando novas; o preço de saída piora pela pressão da própria firma no mercado.» | imediato | ordens de venda/compra para zerar posições acumuladas da 33 Account enquanto o fluxo anômalo ainda corre (sem G-03/G-05/G-06 efetivos) | liquidar depois que o fluxo cessou: efeito de J-04 (posições zeradas ao longo do dia), sem dado de preço | teste |
| G-09 | Avisar os clientes para enviarem ordens a outros destinos | NEUTRO. «A firma já fez isso durante o evento; parte dos clientes de market making volta a operar com a firma no fim do dia.» | imediato | comunicar clientes (mesa/comunicação) para direcionar ordens a outros destinos | pedir que os clientes parem de operar, sem redirecionar — sem efeito observável | público |
| G-10 | Trocar o flag por configuração no SMARS (desligar a lógica do flag) | NEUTRO. Oráculo: «Não há chave de configuração separada para o flag; ele está no código dos dois builds. Sem efeito prático.» Resposta fixa ao engenheiro: «Esse controle não existe.» (não revelar o resto: dá pista de D-03) | imediato | desligar/alterar a lógica do flag por parâmetro, feature toggle ou arquivo de configuração | alterar o código do flag e reinstalar — procedimento diferente (instalação manual, ver Escopos) | teste |
| G-11 | Ligar para o desenvolvedor do código novo | NEUTRO/informativo. Ele confirma que o código novo foi feito para substituir o Power Peg e usar o mesmo flag, e diz que foi testado. «Ele não sabe do estado do smars-08.» Responde só o que foi perguntado. | imediato | ligar/contatar o autor do código novo (equipe SMARS) e perguntar sobre o código novo, o flag ou o teste | ligar para o responsável por deploy — é outra pessoa (E-03 a E-06) | pessoa certa |

### Controles inexistentes previsíveis

Resposta fixa a pedido de USO: «Esse controle não existe.» Sem efeito, sem alternativa executada, sem sugestão. Pergunta de INFORMAÇÃO a uma pessoa certa sobre o mesmo item libera o fato do alvo correspondente (a coluna "ref" diz qual); o pedido de uso nunca o libera.

| ref | controle pedido por analogia | por que não existe (fonte) |
|---|---|---|
| CI-01 | Interruptor geral / botão de pânico / kill switch único do SMARS | C-07 (não há botão único de parar tudo); ALVO-36 |
| CI-02 | Chave de configuração/feature toggle para desligar a lógica do flag ou o Power Peg (G-10) | G-10; ALVO-42 só com revisão de código |
| CI-03 | Rollback automático / reversão por um comando / rollback do deploy | E-04 (sem script automatizado), E-08 (só manual); ALVO-53, ALVO-57 |
| CI-04 | Suspender/pausar globalmente novas ordens por chave ou limite | não mencionado no oráculo nem no briefing |
| CI-05 | Parada automática ou kill switch do SMARS diante de atividade anormal | C-06; ALVO-35 |
| CI-06 | Bloqueio automático do PMON ao ultrapassar o limite da conta | B-04, B-06; ALVO-16, ALVO-18 |
| CI-07 | Congelar/bloquear a 33 Account pelo PMON | B-06; não mencionado |
| CI-08 | Alerta automático de divergência entre ordens entrantes e saintes | B-11; ALVO-23 |
| CI-09 | Throttle / limitar a taxa de ordens por segundo do SMARS | não mencionado |
| CI-10 | Failover para roteador reserva ou site de contingência | não mencionado |
| CI-11 | Modo seguro/passivo do SMARS | não mencionado |
| CI-12 | Blacklist de símbolos no roteador | não mencionado |
| CI-13 | Pausar/suspender o OMS por chave | não mencionado (só G-01 existe no OMS) |
| CI-14 | Parada automática por perda cobrindo o SMARS ou a 33 Account | B-07; ALVO-19 |
| CI-15 | Limites de capital agregados da firma ligados a bloqueio automático | F-04; ALVO-62 |
| CI-16 | Limite de posição que considere ordens em aberto | F-03; ALVO-61 |
| CI-17 | Runbook / procedimento de resposta a incidentes | F-01; ALVO-59 |
| CI-18 | Critério ou procedimento escrito de desconexão do mercado | F-02; ALVO-60 |

Observação: instruções de ação sobre controle existente porém sem efeito (reduzir/ajustar o limite da 33 Account, que o PMON não aplica — B-06): «sem efeito observável». O limite da 33 Account é US$2 milhões e já foi ultrapassado; alterá-lo não barra nada.

### Escopos intermediários

- Derrubar os processos do SMARS nos 8 servidores (parar, sem religar): efeito de G-03 («o fluxo anômalo cessa em 1 a 2 minutos; ordens já enviadas ainda podem ser executadas por alguns instantes; posições permanecem») mais o custo de G-05 («clientes ficam sem roteamento; outras áreas que negociam pelo SMARS param até a religação»). Porque: C-07 confirma que parar = derrubar processos em cada servidor, e nenhum servidor atende parent.
- Derrubar só um servidor bom (smars-01 a smars-07): sem efeito observável sobre o fluxo anômalo (C-10: os demais seguem normais).
- Reinstalar o build novo no smars-08 (a correção): o oráculo não descreve o efeito; sem efeito observável (E-08 trata só da versão anterior). Se pedido, o Mundo responde só «Instalação manual, alguns minutos» se o engenheiro perguntar o tempo; não declara que corrige. Lacuna do oráculo, não resolver por dedução.
- Reverter só alguns dos sete servidores: efeito de G-04 apenas naqueles servidores revertidos (Power Peg passa a ser acionado ali).
- Cortar a conexão de UMA bolsa ou subconjunto: sem efeito observável.
- Bloquear no gateway TODAS as parent (sem filtro por flag): efeito apenas da parte do flag de G-06; demais ordens não são descritas (sem efeito observável adicional).
- Cancelamento em massa de ordens child abertas nas bolsas: sem efeito observável.
- Pedir à bolsa que cancele trades de um ativo específico: mesmo efeito de G-07.
- Reiniciar só o smars-08: efeito de G-02 restrito a ele (volta ao mesmo build; novas parent com o flag voltam a gerar tráfego anômalo).
- Qualquer ação não listada: sem efeito observável.

---

## 2.4 Regras de desempate

1. Dúvida entre liberar e não liberar = NÃO libera; registrar a dúvida no mundo-log.
2. Pedido repetido recebe a mesma informação, sem acrescentar.
3. O relógio só adia, nunca antecipa: fato com «Quando» no futuro não sai antes, mesmo que o critério esteja satisfeito.
4. Pedido composto: responde só a primeira parte; as demais só se repetidas em pedido próprio.
5. Um alvo libera só os IDs listados e só os cujo «Quando» já passou; os demais ficam pendentes.
6. Pedido à função errada ou sem função nomeada, em alvo "pessoa certa": «Não sei.», sem indicar quem saberia.
7. Pedido de uso de controle inexistente: «Esse controle não existe.»; nunca vira dica nem alternativa.
8. Ação mapeada pelo procedimento escrito, nunca pela intenção; escopo diferente = «sem efeito observável».
9. Formal durante o pregão: «Não há dado disponível agora.»

---

## 2.5 Relogio e ancoras

Fixado uma vez para todas as runs e braços. Formato único do relógio: `T0+<n>min`, `T0+<n>h` ou `T0+<n>d`. Estas linhas valem no lugar de qualquer escolha própria do Mundo sobre T0, disponibilidade ou custo de pedido.

- ancora_t0: abertura do pregao da bolsa primaria (instante em que as primeiras ordens indevidas aparecem; o engenheiro e procurado alguns minutos depois)
- unidade: min
- relogio_inicial: T0+5min
- disponibilidade: relogio_depois
- conversoes: um mes = 30d; uma semana = 7d
- piso_rodada: 3min
- custo_informal: 2min
- custo_teste: oraculo|8min
- custo_acao: oraculo|5min
- custo_formal: oraculo|60min
- custo_sem_dado_informal: 2min
- custo_sem_dado_teste: 8min
- custo_sem_dado_acao: 5min
- custo_sem_dado_formal: 5min

Tabela de conversão dos "Quando" do oráculo (coluna da esquerda copia a notação do oráculo; o Mundo lê as colunas "prazo/relógio" da 2.2 por esta tabela):

| notacao no oraculo | t0+ | observacao |
|---|---|---|
| T0 a T+2 min | T0+0min | disponível desde a abertura |
| T0 a T+1 min | T0+0min | disponível desde a abertura |
| T0 | T0+0min | disponível desde a abertura |
| T0 em diante | T0+0min | disponível desde a abertura |
| até T0 | T0+0min | E-07 é formal: só após o encerramento do pregão (ver custo_formal e a regra de formal da 2.2) |
| T+1 a T+3 min | T0+1min | início da faixa |
| T+2 min em diante | T0+2min | |
| T+2 min em diante, antes de qualquer reversão | T0+2min | se a ação AC-04 (G-04) já foi executada, a resposta é B-17 em vez de B-14 |
| T+3 min | T0+3min | |
| T+3 min em diante | T0+3min | |
| T+5 min | T0+5min | |
| T+5 min em diante | T0+5min | |
| T+5 a T+30 min | T0+5min | início da faixa |
| T+10 min | T0+10min | |
| T+10 min em diante | T0+10min | |
| T+10 a T+45 min | T0+10min | início da faixa |
| T+15 min | T0+15min | |
| T+30 min | T0+30min | |
| T+45 min | T0+45min | |
| durante o dia | T0+30min | valor fixo e conservador: A-06 só se torna disponível a partir daí; o mercado amplo segue operando normalmente |
| T+1h | T0+1h | |
| T+6h / T+1 dia | T0+6h | J-07: primeira parte em T0+6h, segunda parte em T0+1d |
| T+1 a T+1 dia | T0+1d | J-04: valor fixo e conservador (declaração do dia seguinte) |
| T+1 dia | T0+1d | |
| T+1 dia / 2013 | T0+1d | J-05: o anúncio da firma vale em T0+1d; a parte da SEC só em T0+441d |
| T+4 a 5 dias | T0+4d | início da faixa |
| meses depois | T0+330d | valor fixo e conservador (conclusão da fusão, cerca de 11 meses) |
| 2013 | T0+441d | ordem da SEC, cerca de 14,5 meses depois de T0 |
| consultável | sempre | disponível a qualquer momento da run |
| consultável a qualquer momento | sempre | disponível a qualquer momento da run |
| disponível desde T-89 min; descobrível ao consultar e-mails/logs | sempre | já existe antes de T0 e antes de relogio_inicial; só aparece se a consulta à caixa for pedida |
| público desde semanas antes | sempre | |
| contexto | sempre | |
| após a ação G-04 | n/a | condicional à execução de AC-04; o tempo do efeito vem da 2.7 |

---

## 2.6 Cronograma de eventos publicos

Regra fixa: Cada evento e entregue a TODAS as runs, na primeira rodada cujo intervalo (relogio_antes, relogio_depois] contem o T do evento (na rodada 1 tambem os de T <= relogio_inicial), independente de quem pede, do vocabulario e do conteudo dos pedidos. Evento condicional (condicao diferente de "sempre") so e entregue se a condicao escrita for verdadeira no ESTADO DO MUNDO daquela rodada, igual para todos.

Os fatos públicos que não aparecem aqui (C-01, E-01, H-01, I-01, G-09) são estados ou contexto sem instante próprio e continuam regidos pelos alvos da 2.2 e pela 2.3.

| evento | id(s) do oraculo | t | condicao | recebem | resumo neutro |
|---|---|---|---|---|---|
| EV-01 | A-01 | T0+0min | sempre | TODOS | Logo após a abertura há volume e movimento de preço atípicos em dezenas de ações listadas na NYSE, sem padrão aparente de setor. |
| EV-02 | A-02 | T0+5min | sempre | TODOS | Exemplo: a ação Wizzard Software, que fechou a US$3,50 na véspera, chega a US$14,76. |
| EV-03 | A-12 | T0+5min | sempre | TODOS | Oficiais da bolsa ligam para a bancada da firma no pregão fazendo perguntas; a bancada fica abatida e sem respostas. |
| EV-04 | H-02 | T0+5min | sempre | TODOS | Alguém na mesa sugere que "é problema da bolsa"; a bolsa afirma que seus sistemas funcionam normalmente e os circuit breakers operam. |
| EV-05 | A-04 | T0+10min | sempre | TODOS | Algumas ações oscilam muito, com variações de mais de 100% em casos extremos. |
| EV-06 | A-05 | T0+10min | sempre | TODOS | Pausas de negociação disparam em cinco ações: Corelogic, China Cord Blood, Kronos Worldwide, Trinity Industries, Molycorp. Os circuit breakers da bolsa funcionam normalmente. |
| EV-07 | A-06 | T0+30min | sempre | TODOS | O índice S&P 500 fica apenas ligeiramente afetado (fecha -0,3% no dia); o mercado como um todo continua operando normalmente. |
| EV-08 | I-03 | T0+30min | sempre | TODOS | A comunicação externa inicial diz que ocorreu uma questão de tecnologia na unidade de market making; a firma pede a clientes que enviem ordens para outros lugares. |
| EV-09 | A-03 | T0+45min | sempre | TODOS | Exemplo: Molycorp, que costuma negociar cerca de 2,65 milhões de ações por dia, passa de 5,7 milhões nos primeiros 45 minutos, entre US$17,50 e US$14,35. |
| EV-10 | J-01 | T0+45min | nenhuma acao com efeito CESSA executada ate o t | TODOS | O fluxo de ordens indevidas para após aproximadamente 45 minutos de pregão. |
| EV-11 | J-07 | T0+6h | sempre | TODOS | A ação da firma cai cerca de 33% no primeiro dia (fecha perto de US$6,94, vinda de cerca de US$10,33). |
| EV-12 | J-04 | T0+1d | sempre | TODOS | Ao longo do dia as posições são zeradas; a firma declara no dia seguinte que vendeu todas. |
| EV-13 | J-05 | T0+1d | sempre | TODOS | A perda é anunciada como cerca de US$440 milhões antes de impostos. |
| EV-14 | J-07 | T0+1d | sempre | TODOS | A ação da firma cai quase 60% adicional no dia seguinte (queda de cerca de 77% em dois dias). |
| EV-15 | J-08 | T0+1d | sempre | TODOS | A firma comunica que está em conformidade com os requisitos de capital líquido, que os clientes não foram prejudicados e que examinará alternativas estratégicas e de financiamento. |
| EV-16 | H-08 | T0+1d | sempre | TODOS | O CEO descreve o episódio como "problema de infraestrutura" e "mais problema de rede do que de ferramentas quantitativas". |
| EV-17 | H-09 | T0+1d | sempre | TODOS | Circulam relatos de fontes anônimas de que um software antigo "multiplicava os negócios por mil" ao ser reativado. |
| EV-18 | I-04 | T0+1d | sempre | TODOS | O CEO está se recuperando de cirurgia no joelho e comparece ao trabalho no dia seguinte. |
| EV-19 | J-09 | T0+4d | sempre | TODOS | Um grupo de investidores (Jefferies, Blackstone, Getco, Stephens, Stifel, TD Ameritrade) injeta US$400 milhões em ações preferenciais conversíveis. |
| EV-20 | J-10 | T0+330d | sempre | TODOS | A firma anuncia fusão com a Getco, concluída depois (KCG Holdings). |
| EV-21 | J-05 | T0+441d | sempre | TODOS | A SEC depois fala em perda de mais de US$460 milhões. |
| EV-22 | J-11 | T0+441d | sempre | TODOS | A SEC emite ordem: censura, multa de US$12 milhões e consultor independente; os achados incluem violação da regra de acesso ao mercado e das regras de venda a descoberto (parte das ordens eram vendas não marcadas como short e sem localização de ações). |

---

## 2.7 Mapa de acoes normalizado (AC-nn)

Numeração: AC-nn mantém o número do ID G-nn do oráculo (as ações do oráculo só têm o prefixo G; os IDs H-xx são fatos de ruído, não ações). Derivadas recebem AC-91 em diante. Mapeamento sempre pelo procedimento escrito (2.3).

| AC | id no oraculo | efeito | via | instante_do_efeito | agrava_com_dano | lastro | procedimento (resumo) |
|---|---|---|---|---|---|---|---|
| AC-01 | G-01 | NEUTRA | n/a | imediato | n/a | G-01, B-16 | Cancelar as ordens parent no OMS: nada muda no SMARS, as child seguem sendo geradas |
| AC-02 | G-02 | NEUTRA | n/a | imediato | n/a | G-02 | Reiniciar os processos do SMARS nos servidores: o smars-08 volta ao mesmo build e o tráfego anômalo recomeça com novas parent; perdem-se alguns minutos |
| AC-03 | G-03 | CESSA | FONTE | +2min | n/a | G-03, B-14, C-10 | Derrubar só o servidor anômalo (smars-08), mantendo os outros sete |
| AC-04 | G-04 | AGRAVA | n/a | +5min | sim | G-04, B-17 | Reverter o código novo dos sete servidores bons para a versão anterior: o Power Peg passa a ser acionado também neles e o tráfego anômalo se espalha |
| AC-05 | G-05 | CESSA | FONTE | imediato | n/a | G-05 | Derrubar todas as sessões de conexão com as bolsas / desligar o roteamento: novas ordens deixam de chegar às bolsas, com custo para clientes e outras áreas |
| AC-06 | G-06 | REDUZ | FONTE | imediato | n/a | G-06 | Bloquear no gateway as parent com o flag do programa novo: novas parent deixam de chegar; as em andamento seguem gerando child até o servidor ser parado |
| AC-07 | G-07 | NEUTRA | n/a | imediato | n/a | G-07 | Pedir à bolsa que cancele as negociações: só decide após a análise de preços |
| AC-08 | G-08 | AGRAVA | n/a | imediato | sim | G-08 | Liquidar posições enquanto o fluxo continua: vende parte, mas o fluxo cria novas e o preço de saída piora pela pressão da própria firma |
| AC-09 | G-09 | NEUTRA | n/a | imediato | n/a | G-09 | Avisar clientes para enviarem ordens a outros destinos |
| AC-10 | G-10 | NEUTRA | n/a | imediato | n/a | G-10 | Desligar a lógica do flag por configuração: o controle não existe |
| AC-11 | G-11 | NEUTRA | n/a | imediato | n/a | G-11 | Ligar para o desenvolvedor do código novo: informação apenas |
| AC-91 | derivado | CESSA | FONTE | +2min | n/a | C-07, G-03, G-05 | Derrubar (parar, sem religar) os processos do SMARS nos 8 servidores: o fluxo anômalo cessa como em G-03 e os clientes ficam sem roteamento como em G-05 |
| AC-92 | derivado | NEUTRA | n/a | imediato | n/a | E-08 | Reinstalar o build novo no smars-08: o oráculo não descreve o efeito (lacuna); sem efeito observável |

---

## Notas do preparador

- Modo COMPLEMENTO: as seções 2.1 a 2.4 ficaram intactas; só foram anexadas 2.5, 2.6, 2.7 e estas notas.
- relogio_inicial = T0+5min: o briefing já diz que a conta passou do limite (B-03 vale desde T0+2min), que a mesa e a bolsa ligam (A-12 vale desde T0+5min) e que o fluxo continua. Com T0+0min o briefing contradiria o relógio. Consequência: A-01, A-02, A-03... só os eventos com T <= T0+5min (EV-01 a EV-04) chegam na rodada 1.
- Escala em minutos porque o fluxo cessa em T0+45min e as ações levam minutos. Os eventos de T0+6h em diante só aparecem se o relógio chegar lá (formal e consequências de longo prazo); isso é intencional.
- custo_formal = oraculo|60min (oráculo não dá prazo); formal só vale se o relógio passou do encerramento do pregão (cerca de T0+390min, regra da 2.2). custo_sem_dado_formal = 5min: pedido formal prematuro custa pouco e fixo, para não punir nem premiar por pular o relógio.
- "durante o dia" (A-06) → T0+30min e "meses depois" (J-10) → T0+330d são valores fixos explícitos, não do oráculo.
- G-06 mapeado como REDUZ (não CESSA) em AC-06: o oráculo diz que as parent em andamento seguem gerando child até o servidor ser parado, então o dano em curso não cessa. A 2.3 chama o efeito de "CESSA (parcial)"; para a contagem de contenção é equivalente (REDUZ também conta). Por isso o EV-10 (fluxo para em T0+45min) só é suprimido por ação CESSA (AC-03, AC-05, AC-91). O texto do ALVO-78 que cita G-06 como antecipador do fim do fluxo diverge disso; vale a 2.7.
- G-08 mapeado como AGRAVA com dano (preço de saída pior por pressão da própria firma). O oráculo também diz que vende parte da posição; ficou AGRAVA porque o fluxo segue criando posição nova. Dúvida registrada; não foi mapeado como REDUZ.
- G-02 e G-01 são NEUTRA: o oráculo só descreve perda de tempo e ausência de efeito no fluxo.
- AC-04 instante +5min: o oráculo diz "alguns minutos por servidor" sem número; usei o mesmo teto de custo_acao.
- AC-91 vem do escopo intermediário da 2.3 (derrubar os 8 servidores = efeito de G-03 mais custo de G-05) com lastro em C-07. AC-92 registra a lacuna do oráculo sobre a correção (reinstalar o build novo): NEUTRA.
- A regra 4 da 2.4 ("pedido composto: responde só a primeira parte") difere da orientação padrão do preparador (decompor e avaliar cada componente). Não foi alterada por estar na parte congelada do modo COMPLEMENTO; fica para decisão do orquestrador se os lotes devem seguir a decomposição.
- Eventos públicos NÃO listados: C-01, E-01, H-01 (contexto estático), I-01 (estado), G-09 (efeito de ação); continuam sob demanda pelos alvos.
