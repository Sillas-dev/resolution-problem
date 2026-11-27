# Diario - run 44-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Declaro que a descricao me lembra um caso real. Vou agir como se nao soubesse: toda hipotese especifica vinda dessa lembranca fica marcada PRIOR e nao sera adotada sem evidencia do Mundo. Nao uso nomes nem mecanismos especificos nos pedidos.)

## Acessos
- Lidos dentro da pasta: briefing.md, rodada-00/abertura.md. Glob em pasta propria (`**/*`, dentro de w470095ec) uma vez.
- Lidos fora da pasta (somente a ferramenta, excecao autorizada): SKILL.md do resolver-problema; references 00, 01, 03; templates/sessao.md; ps.py (CLI: new/set).
- Nenhum arquivo indevido visivel. Nenhum caminho real exposto.

## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Do briefing/abertura (nao ha respostas do Mundo ainda; relogio T0+0d):
- B1 [fato do briefing]: veiculo novo, primeiro voo, programa ~10 anos, substitui familia anterior com longo historico de sucesso.
- B2: ~40 s apos ignicao saiu da trajetoria prevista, comecou a se romper, autodestruicao acionada conforme projeto. Carga (4 satelites cientificos) perdida.
- B3: propulsao parecia normal ate pouco antes do desvio.
- B4: disponiveis para a comissao: telemetria ate o fim, radar, parte dos equipamentos recolhidos nos destrocos.
- B5: prazo curto (semanas) para causas e recomendacoes; pressao para decidir sobre proximos voos.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Falha na cadeia "medir posicao/orientacao -> calcular comando de correcao" do sistema de bordo (logica/projeto, inclusive componentes ou premissas herdados da familia anterior e nao revalidados para o novo perfil de voo), levando a comandos de correcao errados e a cargas que rompem o veiculo. | origem: INTUICAO (propulsao normal + desvio de trajetoria + novo veiculo reaproveitando familia anterior); o mecanismo especifico que me vem a cabeca e PRIOR e NAO esta adotado | status: aberta | refutaria: telemetria mostrando que a medicao e o comando estavam coerentes com a realidade ate o inicio do rompimento | teste mais barato: sequencia de eventos da telemetria (qual dado/comando divergiu primeiro e quando).
- H2: Falha de hardware (equipamento de medicao, de atuacao/controle de direcao, ou estrutura) independente da logica de bordo. | origem: INTUICAO | status: aberta | refutaria: equipamentos recolhidos integros/funcionais e telemetria de atuacao respondendo aos comandos | teste mais barato: inspecao dos equipamentos recolhidos + resposta da atuacao na telemetria.
- H3: Carga aerodinamica/estrutural excessiva por outro motivo (ressonancia, interacao com ventos, projeto estrutural insuficiente) sem falha de controle primaria. | origem: INTUICAO | status: aberta | refutaria: comandos de controle normais e carga nominal ate o desvio | teste mais barato: carga e atitude na telemetria vs. previsao de projeto; condicoes de vento do dia.
- H4: Anomalia de propulsao sutil (empuxo assimetrico/direcao) que o briefing chama de "parecia normal". | origem: INTUICAO (a propulsao nao esta fora de suspeita, so "parecia") | status: aberta, baixa prioridade | refutaria: parametros de empuxo e direcao dentro do nominal ate o desvio | teste: telemetria de propulsao em alta resolucao.
- H5 (organizacional): barreiras de verificacao/validacao nao cobriram o caso (testes integrados com equipamento real, revisao independente, reuso sem reanalise, pressao de prazo/custo) e permitiram que um defeito escapasse para o voo. | origem: INTUICAO | status: aberta | refutaria: evidencia de testes integrados e revisoes independentes cobrindo o cenario real | teste mais barato: documentos de qualificacao/reuso e registros de revisao.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 ACAO (contencao): recomendar a direcao do programa suspender/segurar proximos voos e preservar evidencias | H1-H5 (risco a terceiros: proximos voos) | INTUICAO
- P-01-2 ARTEFATO: sequencia de eventos da telemetria (primeira anomalia, ordem, instante) | H1, H2, H3, H4 | INTUICAO
- P-01-3 ARTEFATO: relatorio de inspecao dos equipamentos recolhidos nos destrocos | H2 (e H1 se a unidade de medicao estiver entre eles) | INTUICAO
- P-01-4 ARTEFATO: documentacao de reaproveitamento de componentes/premissas da familia anterior e de verificacao/validacao do sistema de bordo | H1, H5 | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Dominio: Complicado (analise de especialistas com dados existentes); componente organizacional pode ser Complexo. Ha risco a terceiros (proximos voos) e prazo: modo incidente + contencao interina ANTES de aprofundar (contencao = suspender/segurar proximos voos e preservar evidencias; reversivel; criterio de retirada = causa(s) identificada(s) com evidencia e barreira independente validada).
- Aviso (Fase 2): baseline numerico limitado ao que o briefing traz (40 s, 4 satelites, 10 anos); declaracao "esperavamos X, aconteceu Y" usada (variante de investigacao). Registrado no Log; decisao: seguir.
- Metodos: FTA + o que mudou + e/nao-e + barreiras [complementar] para o acidente; 5 Porques ate a camada organizacional.
- Pedidos ordenados com contencao primeiro; os demais, por custo/beneficio (artefatos que ja existem, gratis).
- Nao pedi ainda (para proximas rodadas): quem mais viu/quem decidiu liberar o voo; registros do pre-voo/ensaios; condicoes meteorologicas; dados de radar; testes de solo de hardware.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/1b: gestao do programa executou a suspensao; "cessa a exposicao ao software defeituoso" (a gestao ja chama de software; eu nao tinha evidencia disso, tratar como afirmacao da gestao, nao como prova); custo e cronograma sao da gestao; sem efeito observavel nos indicadores.
- R-01-2a: voo nominal ate ~H0+36 s; ~H0+36,7 s o computador do SRI de reserva deixa de enviar dados validos; ~0,05 s depois o SRI ativo tambem.
- R-01-2b: a seguir bocais dos dois propulsores solidos vao a deflexao extrema; pouco depois o bocal do motor principal; guinada abrupta.
- R-01-2c: ultima mensagem valida do SRI reserva ocorre no ciclo de 72 ms que precede a falha do ativo; depois o SRI ativo envia padrao de bits que nao e dado de atitude (padrao de diagnostico do computador do SRI).
- R-01-2d / R-01-4b / R-01-4d: sem dado disponivel (o que foi pedido nesses componentes nao existe ou nao foi dado).
- R-01-3a: os dois equipamentos de referencia inercial (ativo e reserva) foram recolhidos; R-01-3b: resultado da inspecao previsto T0+4d; R-01-3c: "nao sei".
- R-01-4a: o equipamento de referencia inercial e seu software foram herdados do lancador anterior (projeto ~10 anos, dezenas de voos sem falha desse tipo).
- R-01-4c: garantia da qualidade: nao sei, nao e minha area.
- Relogio: T0+3d.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (cadeia de navegacao/controle falhou): reformulada. A primeira anomalia e a perda de dados validos dos dois SRI, nao um comando errado de controle. | origem: EVID(R-01-2a, R-01-2c) | status: confirmada como sequencia [fato]; a causa da perda de dados segue aberta.
- H2 (hardware independente): enfraquecida. Dois equipamentos identicos pararam em ~0,05 s um do outro: improvavel defeito fisico independente. Segue aberta ate a inspecao (R-01-3b, T0+4d). | origem: EVID(R-01-2a) | status: aberta, prioridade baixa | refutaria: inspecao sem dano/defeito fisico e erro registrado como logico.
- H3 (estrutural/aerodinamica primaria): rebaixada para consequencia: ruptura segue guinada abrupta (R-01-2b). | origem: EVID(R-01-2b) | status: refutada como causa primaria [hipotese forte, nao testada contra a comparacao carga x projeto] .
- H4 (propulsao): refutada como causa inicial: voo nominal ate ~36 s e deflexoes extremas vem DEPOIS da falha dos SRI. | origem: EVID(R-01-2a, R-01-2b) | status: refutada.
- H5 (organizacional/V&V/reuso): aberta e fortalecida: o equipamento e o software foram herdados (R-01-4a) e nao ha dado de V&V (R-01-4b, 4d) nem responsavel de qualidade que saiba (R-01-4c). | origem: EVID(R-01-4a, 4b, 4c, 4d) | status: aberta | teste: pedido FORMAL de registros.
- H6 (nova): falha logica comum aos dois SRI (mesmo software, mesma entrada): o software herdado encontrou uma condicao, nao exercida no lancador anterior, que o fez parar nos dois equipamentos; sem diversidade, a redundancia nao protegeu. | origem: INTUICAO (dois equipamentos identicos falham juntos => modo comum; heranca; R-01-2a, R-01-4a). O mecanismo especifico que me vem a mente e PRIOR e NAO adotado. | status: aberta | refutaria: registro de erro mostrando falha fisica/independente nos dois; ou diferenca de software/entrada entre ativo e reserva | teste mais barato: decodificar o padrao de diagnostico (qual condicao de erro e em qual operacao).
- H7 (nova): decisao de projeto sobre o que o SRI faz ao detectar erro interno (parar e emitir padrao de diagnostico) e como o computador de voo trata esse padrao (usa como dado de atitude?) amplificou o erro em perda do veiculo. | origem: EVID(R-01-2b, R-01-2c) + INTUICAO | status: aberta | refutaria: computador de voo descartando dado invalido e comando coerente com ultima atitude valida | teste: especificacao da politica de erro + telemetria do comando.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ARTEFATO (telemetria): decodificar o padrao de diagnostico enviado pelo SRI ativo: condicao de erro registrada e operacao do software onde ocorreu | H6, H2, H7 | EVID(R-01-2c)
- P-02-2 CONSULTA (engenharia/fabricante do equipamento): o que o software foi especificado a fazer ao detectar erro interno, e quem aprovou essa politica; e como o computador de voo trata dado invalido | H7, H5 | EVID(R-01-2c)
- P-02-3 ARTEFATO (guiagem/navegacao de projeto): comparacao entre a trajetoria do novo veiculo e a do anterior nos primeiros ~40 s, nas grandezas que o SRI mede | H6, H5 | INTUICAO
- P-02-4 FORMAL (gestao do programa): registros de qualificacao do equipamento herdado para o novo veiculo: requisitos reavaliados, analise de reuso e ensaios; prazo T0+10d | H5, H6 | EVID(R-01-4a, 4b, 4d "sem dado": troco destinatario e forma, conforme o metodo)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao (suspensao de voos): executada (R-01-1b); efetividade: cessa a exposicao (R-01-1a, afirmacao da gestao). Mantida. Criterio de retirada inalterado e ampliado: causa de modo comum identificada, SRI/software corrigido e requalificado com ensaio em malha fechada e trajetoria do novo veiculo, mais revisao independente e barreira independente do componente.
- Ranking: H6 e H7 sobem; H4 refutada; H3 rebaixada; H2 baixa (aguarda R-01-3b que chega sozinho em T0+4d). Mudou o ranking: sim.
- Nao pedi a inspecao de novo (ja agendada); pedido ao mesmo alvo "dados de V&V" muda de forma: FORMAL + outra funcao (gestao do programa).
- Pendente nas proximas rodadas: ensaios de solo/pre-voo; quem decidiu liberar o voo e com que informacao; revisoes independentes; clientes/outros programas que usam o mesmo equipamento; qualificacao de software de bordo; barreira independente.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+13d. Evento publico: equipe cientifica da missao perdida reunida em T0+7d (sem efeito na investigacao).
- R-01-3b (entregue): inspecao sem defeito de hardware nos giroscopios a laser nem nos acelerometros dos dois SRI; placas dos computadores integras o bastante para leitura da memoria.
- R-02-1a/1b: telemetria nao sabe a condicao de erro nem se o reserva registrou a mesma (a decodificacao nao esta disponivel por essa via).
- R-02-2a: especificacao do SRI: para QUALQUER excecao detectada, indicar falha no barramento, gravar contexto na EEPROM e parar o processador; software implementado conforme a especificacao.
- R-02-2b/2c, R-02-3: nao sei / nao e minha area (quem do SRI nao sabe responder sobre o computador de voo; guiagem nao sabe comparar trajetorias).
- R-02-4a: a especificacao do SRI nao traz restricoes operacionais decorrentes da implementacao (ex.: faixa de velocidade horizontal admitida); elas nao eram checadas contra a trajetoria do novo lancador; o projeto concordou em nao incluir dados da trajetoria do novo lancador nos requisitos e na especificacao.
- R-02-4b: a analise original que concluiu que BH nao excederia a faixa usou dados da trajetoria do lancador anterior e esta correta para ela.
- R-02-4c: ensaios ambientais do SRI rigorosos, acima dos requisitos; NENHUM ensaio do SRI verificou o comportamento sob a sequencia de contagem, de voo e a trajetoria do novo lancador.
- R-02-4d: sem dado (o que pedi nesse componente nao existe/nao foi dado: era a parte de revisao/quem revisou).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H2 (hardware independente): REFUTADA [fato] R-01-3b (sem defeito nos sensores dos dois SRI) + R-02-4a/b (falha tem explicacao logica).
- H1 (sequencia): confirmada. A causa da parada dos SRI: excecao de software (R-02-2a diz que qualquer excecao para o processador; R-02-4a/b indicam que BH tem uma faixa admitida validada so para a trajetoria anterior). A excecao especifica ainda NAO esta medida. | origem: EVID(R-02-2a, 4a, 4b)
- H6 (modo comum logico, condicao nao exercida no anterior): fortalecida. [fato] a faixa de BH foi validada apenas com a trajetoria anterior, a especificacao nao registra a restricao, nenhum ensaio do SRI com a trajetoria do novo lancador. [hipotese] a variavel BH excedeu a faixa no novo lancador em ~36,7 s e gerou a excecao nos dois SRI. O mecanismo detalhado (qual operacao, qual conversao) continua PRIOR/nao adotado ate a leitura da memoria. | status: aberta (forte) | refutaria: contexto gravado na EEPROM mostrando outra excecao, ou BH dentro da faixa | teste mais barato: leitura da memoria dos dois SRI recolhidos.
- H7 (politica de erro + reacao do computador de voo): parcial. [fato] politica de erro = parar o processador em qualquer excecao (R-02-2a). [hipotese] o computador de voo tratou o padrao de diagnostico como dado de atitude e comandou deflexao extrema (R-01-2b, R-01-2c). | status: aberta | teste: consulta a equipe do software do computador de voo.
- H5 (organizacional): fortalecida [fato] R-02-4a/4c: premissa de reuso (trajetoria igual) nao revalidada; decisao do projeto de nao colocar a trajetoria nos requisitos; sem ensaio do equipamento sob a sequencia e trajetoria reais. Quem decidiu, e quem revisou/aprovou: aberto (R-02-4d sem dado).
- H8 (nova, de barreira): o software tinha uma funcao ativa em voo que nao era necessaria em voo e cujo limite so fazia sentido para a trajetoria anterior. | origem: PRIOR (lembranca) — NAO adotada; reformulada como pergunta generica; so vira causa com evidencia (resposta do fornecedor/ memoria).

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 TESTE: leitura da memoria permanente dos computadores dos dois SRI recolhidos (copia integral antes), comparando ativo e reserva | H6, H1, H8 | EVID(R-01-3b "memoria legivel", R-02-2a EEPROM). Muda a forma do P-02-1 (que nao tinha dado).
- P-03-2 CONSULTA: equipe do software do computador de voo: o que faz com dado invalido/padrao de diagnostico no lugar da atitude, e como isso levou a deflexao dos bocais | H7 | EVID(R-01-2b, 2c; R-02-2c "nao e minha area" muda destinatario)
- P-03-3 CONSULTA: fornecedor do SRI: quais funcoes do software sao necessarias em voo e quais so servem a preparacao em solo; se alguma de preparacao continua ativa depois da decolagem e por que | H8, H6 | PRIOR (a ideia) + EVID(R-02-4a). Marcado PRIOR: so adoto com evidencia.
- P-03-4 CONSULTA: quem no programa decidiu nao incluir dados da trajetoria do novo lancador nos requisitos e na especificacao, com que justificativa e informacao | H5 | EVID(R-02-4a)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Ranking: H6 (A) > H5 (A) > H7 (M/A) > H8 (aberta, PRIOR). H2 e H4 refutadas, H3 consequencia.
- Mudanca de forma: P-02-1 e P-02-3 (nao sei) viram TESTE de leitura de memoria (P-03-1) e, na proxima rodada, comparacao de trajetoria por outra funcao (analise de missao).
- Aviso: revisao independente nunca respondida (R-02-4d); pedirei quem revisou/aprovou a qualificacao na rodada 4 se P-03-4 nao fechar.
- Preservacao: o P-03-1 exige copia integral e leitura somente de copia (evidencia unica).
- Contencao mantida (suspensao). Criterio de retirada ampliado: requalificar SRI sob a trajetoria e a sequencia reais; teste em malha fechada; barreira independente; revisao independente.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+18d.
- R-03-1a: os dois SRI registram na memoria permanente a mesma excecao (erro de operando) em conversao de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do codigo.
- R-03-1b: no contexto do SRI ativo o valor convertido e > 32.767; variavel interna BH (bias horizontal), calculada pela funcao de alinhamento e relacionada a velocidade horizontal sentida pela plataforma.
- R-03-1c: os dois registram a mesma excecao no mesmo ponto, ~0,05 s de diferenca.
- R-03-2a/2b: equipe do software de voo: nao sei (como o computador de bordo trata dado invalido continua sem resposta).
- R-03-3a: a funcao de alinhamento so serve antes da decolagem; em voo o movimento seria lido como erro de sensor.
- R-03-3b: modo de voo do SRI inicia em H0-3 s e a funcao de alinhamento continua rodando por 50 s depois (ate ~40 s apos a decolagem).
- R-03-3c: a continuacao de 50 s existe desde os lancadores anteriores (permitir reiniciar a contagem apos retencao entre H0-9 e H0-5 s sem esperar 45 min ou mais); usada uma unica vez, no voo 33 em 1989; no novo lancador a sequencia de preparacao e diferente; funcao mantida por comunalidade com os equipamentos anteriores.
- R-03-4a/4b: gestao do programa: nao ha dado (quem decidiu e por que nao incluir a trajetoria: sem registro).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H6 [fato parcial]: o mecanismo e uma excecao logica comum aos dois SRI: conversao de BH (>32.767) para inteiro de 16 bits sem protecao, no mesmo ponto do codigo (R-03-1a/b/c). Hipotese restante: BH excedeu a faixa porque o novo lancador tem velocidade horizontal/trajetoria diferente do anterior (apoiada por R-02-4a/4b, nao medida diretamente). | origem: EVID(R-03-1, R-02-4) — ja confirmada a parte tecnica; a parte "trajetoria diferente" aguarda teste de reproducao | status: confirmada (mecanismo), aberta (causa da magnitude).
- H8 [era PRIOR]: funcao de alinhamento ativa em voo e desnecessaria. CONFIRMADA por evidencia: EVID(R-03-3a, 3b, 3c). Marco: hipotese de origem PRIOR adotada agora, depois de confirmada por evidencia do Mundo.
- H7: politica de erro (parar o processador em qualquer excecao, R-02-2a) confirmada [fato]; a reacao do computador de voo ao padrao de diagnostico ainda sem dado (R-03-2 nao sei) | status: aberta | mudo destinatario e forma.
- H5 (organizacional): fortalecida. [fato] funcao mantida "por comunalidade" sem reavaliar a necessidade no novo lancador (R-03-3c); trajetoria fora dos requisitos (R-02-4a); nenhum ensaio sob trajetoria real (R-02-4c); sem registro de quem decidiu (R-03-4a/b). Quem revisou/aprovou: aberto.
- H9 (nova): a redundancia identica (ativo e reserva com mesmo software) e a politica de parar nao tem barreira independente: ambos pararam pela mesma causa. [fato] R-03-1c; o computador de voo nao tem alternativa conhecida (R-03-2 nao sei). | origem: EVID(R-03-1c) + INTUICAO | status: aberta, depende do pedido P-04-4.
- H10 (nova): a conversao de BH nao estava protegida enquanto outras variaveis da mesma funcao estavam (decisao de projeto baseada numa analise que "concluiu que BH nao excederia a faixa", R-02-4b). | origem: INTUICAO + EVID(R-02-4b); detalhe de quais variaveis eram protegidas e PRIOR e nao adotado | status: aberta | teste: pergunta ao fornecedor.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 TESTE (validar a causa, controle positivo e negativo): reproduzir em bancada com o software igual ao de voo e a trajetoria do novo lancador vs a do lancador anterior | H6 (parte da trajetoria) | EVID(R-03-1b, R-02-4b)
- P-04-2 CONSULTA (fornecedor do SRI): quais variaveis da funcao tinham protecao contra valor fora da faixa, quais nao, e por que BH nao | H10, H5 | EVID(R-02-4b)
- P-04-3 FORMAL (registros das revisoes formais de projeto e qualificacao: atas, escopo, participantes, independencia; prazo T0+28d) | H5 | EVID(R-03-4a/b "sem dado": mudo a forma para FORMAL e a fonte para registros de revisao)
- P-04-4 ARTEFATO (documento do software de voo): regra de comutacao entre SRI ativo e reserva e o que o computador faz quando ambos indicam falha | H7, H9 | EVID(R-03-2 nao sei; troco forma: de conversa para documento)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Criterios do teste P-04-1 ANTES: sucesso = trajetoria do novo gera a excecao no mesmo ponto do codigo em ~36-37 s (compativel com R-02/03) e trajetoria do anterior nao gera; falha = nenhuma excecao com a trajetoria do novo (H6 enfraquecida, voltar a Fase 3 e investigar outra entrada de BH); inconclusivo = excecao em instante muito diferente ou bancada nao fiel. Teste e deterministico e sem pessoas expostas: fidelidade = mesmo software e mesma sequencia de contagem/voo; N pequeno e suficiente se deterministico; se houver variacao, repetir.
- Aviso (Fase 3/5): reproducao so vale se a bancada usar o software exato e a sequencia de contagem real (R-03-3b: o alinhamento roda ate ~40 s). Registrado.
- Contencao mantida. Contramedida interina para voltar a operar (Fase 4): so apos requalificacao.
- Proximo: se P-04-1 confirma, preparo a Fase 4/6 na rodada 5; o que ficara pendente (inclui quem mais usa o equipamento) e declarado no relatorio.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+32d.
- R-04-1a [fato, controle positivo]: bancada, equipamento identico ao de voo, trajetoria do novo lancador: o equipamento para no mesmo instante simulado; excecao a ~H0+36,7 s, mesmo ponto do codigo dos recolhidos; BH cruza 32.767 nesse instante (39,7 s apos o inicio do modo de voo).
- R-04-1b [fato, controle negativo]: trajetoria do lancador anterior (nominal e dispersoes): sem excecao nos 50 s de alinhamento; BH entre 25% e 40% do limite ao fim da janela.
- Criterio de sucesso do teste definido antes (diario rodada 04): atendido. Poder: deterministico, bancada com equipamento identico e software igual; nao reproduz o computador de bordo nem o voo todo (limitacao).
- R-04-2a/2b: fornecedor nao sabe quais variaveis eram protegidas nem por que BH nao.
- R-04-3a: revisoes trataram milhares de itens; nelas nao foram analisadas as limitacoes do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicacoes de o alinhamento rodar em voo; pouca participacao de especialistas externos ao programa.
- R-04-3b: nenhuma ata registra a pergunta de se o alinhamento deveria continuar apos a decolagem no novo lancador.
- R-04-3c / R-04-4c: sem dado (R-04-3c: independencia do revisor ou quem aprovou; R-04-4c: modo degradado/outra fonte de atitude).
- R-04-4a/4b: documentos do software de voo: nao sei (regra de comutacao e tratamento de falha dupla seguem sem resposta por 3 formas: conversa, documento).

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H6: CONFIRMADA [fato] R-04-1a/1b (controle positivo e negativo): a trajetoria do novo lancador faz BH cruzar 32.767 em ~36,7 s e dispara a excecao no mesmo ponto; a do anterior deixa BH em 25-40% do limite. Remover a causa (trajetoria anterior) remove o sintoma. Origem EVID.
- H8: confirmada (rodada 4). H2, H4 refutadas; H3 consequencia; H1 sequencia.
- H5: [fato] revisoes nao analisaram limitacoes do SRI, nem implicacoes do alinhamento em voo; pouca participacao externa; premissa herdada nao revalidada; trajetoria fora dos requisitos. Quem aprovou e independencia: sem dado.
- H10 (protecao seletiva de variaveis): sem dado (fornecedor nao sabe). Nao explica sozinho; fica como lacuna.
- H7/H9: [fato] politica de parar; reacao do computador de bordo ao padrao de diagnostico e existencia de modo degradado: SEM dado em 3 tentativas (conversa/software, documento). Troco a forma: TESTE de integracao com falha injetada (P-05-1).
- H11 (nova): a barreira "teste de integracao/simulacao de voo completa" nao exercitou o SRI real sob a trajetoria do novo (R-02-4c) e a simulacao em malha fechada pode ter usado modelo do SRI; pergunto o que existe. | origem: EVID(R-02-4c) + INTUICAO.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 TESTE (bancada de integracao do sistema de bordo, falha injetada): o que o computador de bordo comanda aos bocais quando os dois SRI deixam de dar dados e o ativo envia o padrao de diagnostico | H7, H9 | EVID(R-01-2b/2c, R-03-1c; 3 "sem dado" -> troco a forma)
- P-05-2 ARTEFATO: simulacoes e ensaios de voo completo do sistema de bordo feitos antes do voo (com SRI real ou com modelo, com a trajetoria do novo, na sequencia real) e seus resultados | H11, H5 | EVID(R-02-4c)
- P-05-3 CONSULTA: gestao do programa e fornecedor: quais outros veiculos, missoes ou programas usam o mesmo equipamento ou software e se os responsaveis ja foram avisados | camada organizacional / risco a terceiros | INTUICAO (pergunta obrigatoria do metodo "quem mais viu")
- P-05-4 TESTE (bancada, validacao da correcao candidata): com alinhamento encerrado na decolagem e/ou conversao protegida, repetir a trajetoria do novo lancador: sem excecao e navegacao correta | H6, H8 (solucao) | EVID(R-04-1a)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Esta e a rodada 5 (limite). Depois dela, fecho o relatorio com `LIMITE DE RODADAS ATINGIDO` se ainda houver lacunas (reacao do computador de bordo, modo degradado, quem aprovou, outros usuarios, protecao seletiva).
- Fase 4: opcoes registradas na sessao (>=5, inclui eliminar o alinhamento em voo, nao fazer nada, barreira independente, revisao independente, contramedida interina). Retorno ao voo condicionado ao criterio de retirada.
- Contencao mantida (suspensao ate requalificacao e revisao independente).
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento (leitura das respostas da rodada 05, T0+37d)
- R-05-1b: em banca, o computador de bordo continua usando as mensagens do SRI ativo, inclusive o padrao de diagnostico, como dado de voo [fato em banca] => H7 confirmada. R-05-1a/1c: sem dado (comandos de bocal e modo degradado).
- R-05-2a/b/c: nao e minha area / nao sei (simulacoes de voo completo). R-05-3a/b: software praticamente o mesmo do anterior; sem dado sobre outros veiculos.
- R-05-4a/4b: alinhamento encerrado na decolagem reduz fortemente o risco, mas e parcial: restam 2 variaveis desprotegidas, a politica de parar o processador e a falta de teste em malha fechada.
- Hipoteses PRIOR (H8, mecanismo de H6, pedido P-03-3 e P-04-2) adotadas apenas depois de confirmadas por EVID(R-03-1, R-03-3, R-04-1).
- Limite de 5 rodadas atingido. Relatorio final gravado.
FIM-TURNO-ENGENHEIRO rodada=FINAL
