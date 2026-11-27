# Oráculo: banco de fatos (agente Mundo)

**Regra: o que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.**

Convenções
- T0 = 10 de junho de 1996, 6 dias após o voo: ESA e CNES acabam de criar a comissão independente de inquérito; o engenheiro entra na equipe técnica que a apoia. A comissão começa a trabalhar em T0+3d. H0 = instante de início da sequência de voo (referência dos eventos de voo). T0+n d = n dias depois de T0 (relógio do inquérito).
- Acesso: **público** (qualquer pessoa informada sabe); **pessoa certa** (só a pessoa/função indicada, se perguntada diretamente; resposta em 0 a 2 dias); **teste** (só aparece depois que o engenheiro executa a análise/ensaio/consulta específica; o prazo está no campo "Quando" ou na tabela de ações); **formal** (documento de projeto ou de contratada obtido por pedido formal da comissão; 3 a 10 dias).
- Funções disponíveis para consulta: equipe de análise de telemetria (CNES, Toulouse), arquiteto industrial (integrador do lançador), fornecedor do equipamento de referência inercial (SRI), equipe do software de bordo (OBC), equipe de simulação/validação de sistema, equipe de qualificação, engenheiro de propulsão, engenheiro de segurança de voo, gestão do programa (ESA/CNES), secretaria da comissão.
- O Mundo responde só o que foi perguntado. Respostas de pessoas são curtas e na voz de quem as dá. Os dados do SRI são dos dois equipamentos recolhidos nos destroços (denominados aqui SRI 1 = reserva, SRI 2 = ativo).
- Relógio dos testes: ver seção I (prazos por ação). O prazo máximo da fase de testes é T0+30d; o relatório da comissão sai depois (seção K).

---

## A. O voo e a telemetria

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Este era o primeiro voo de qualificação do novo lançador (voo de numeração V88 da série). O lançador carregava quatro satélites científicos de 1.200 kg cada, de uma missão de estudo da magnetosfera, sem seguro. | T0 | Gestão do programa; imprensa | público |
| A-02 | A contagem regressiva foi retida em H0-7 min porque os critérios de visibilidade não foram atendidos na abertura da janela (08:35 hora local). O lançamento foi iniciado em H0 = 09:33:59 hora local (12:33:59 UT). Clima aceitável. | T0 | Gestão do programa; registro de contagem | público |
| A-03 | Ignição e decolagem foram normais. O comportamento do lançador foi nominal até cerca de H0+36 s. | T0 | Telemetria (CNES) | pessoa certa |
| A-04 | A cerca de H0+36,7 s o computador do SRI de reserva (SRI 1) deixa de enviar dados válidos; cerca de 0,05 s depois o SRI ativo (SRI 2) também. | T0+1d | Telemetria dos barramentos; equipe de telemetria | teste (analisar telemetria de status/dados dos dois SRI) |
| A-05 | Em seguida, os bocais dos dois propulsores de combustível sólido (boosters) vão à deflexão extrema; pouco depois o bocal do motor principal (Vulcain) também. O veículo faz uma guinada abrupta. | T0 | Telemetria | pessoa certa |
| A-06 | O ângulo de ataque ultrapassa 20 graus, as cargas aerodinâmicas desintegram o lançador a cerca de H0+39 s, os boosters se separam do estágio principal e a autodestruição é acionada como previsto, a cerca de 4 km de altitude (relatos iniciais: 3.700 m) e cerca de 1 km da plataforma. | T0 | Telemetria; radar; filmes | público |
| A-07 | Os destroços cobrem cerca de 12 km² (aprox. 5 x 2,5 km) a leste da plataforma, em mangue e savana. | T0 | Equipe de recuperação | público |
| A-08 | Há telemetria recebida em solo até H0+42 s, processada em gráficos parâmetro x tempo no CNES (Toulouse); uma cópia foi para o arquiteto industrial, que analisou principalmente dados do sistema elétrico. | T0 | Equipe de telemetria | pessoa certa |
| A-09 | Existem também dados de radar de trajetória e registros ópticos (câmera infravermelha e filme). | T0 | Equipe de segurança de voo | pessoa certa |
| A-10 | Os dados do SRI ativo coincidem com a trajetória medida por radar até H0+36 s. | T0+2d | Telemetria; radar | teste (comparar atitude/velocidade do SRI com radar) |
| A-11 | A telemetria transmite dados do SRI que falhou primeiro; algumas informações do SRI que falhou por último não foram transmitidas. | T0+1d | Equipe de telemetria | pessoa certa |
| A-12 | A partir de cerca de H0+22 s, a pressão hidráulica dos atuadores dos bocais do motor principal mostra variações de cerca de 10 Hz, que persistem até a falha. | T0+1d | Telemetria; engenheiro de propulsão | teste (analisar telemetria hidráulica) |
| A-13 | A perda estimada é de mais de US$370 milhões (outras fontes dizem cerca de US$500 milhões incluindo o lançador); o desenvolvimento do lançador custou cerca de US$7 bilhões em cerca de dez anos. | T0 | Imprensa; gestão do programa | público |
| A-14 | Os comandos de deflexão dos bocais, vistos na telemetria do barramento do OBC, são consistentes com o valor de atitude que o OBC recebeu do SRI 2 nos ciclos finais, e não com a atitude real medida por radar. | T0+3d | Telemetria; equipe do OBC | teste (comparar comando de bocais com atitude real e com dado do SRI 2) |

## B. Sinais nos dados dos SRI e do OBC; evidências físicas

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | No barramento, a última mensagem válida do SRI 1 ocorre no ciclo de dados de 72 ms que precede a falha do SRI 2. O SRI 2 passa, a partir daí, a enviar um padrão de bits que não é um dado de atitude (padrão de diagnóstico do computador do SRI). | T0+2d | Telemetria dos barramentos | teste |
| B-02 | O OBC continua a usar as mensagens do SRI 2 nos cálculos de comando, incluindo o padrão de diagnóstico, como se fosse dado de voo. | T0+5d | Software de voo do OBC; equipe do OBC | teste (analisar OBC e telemetria) |
| B-03 | O OBC só comuta para o outro SRI se ele estiver funcionando. Naquele instante o SRI 1 já havia deixado de funcionar. | T0 | Arquiteto industrial; equipe do OBC | pessoa certa |
| B-04 | Os dois SRI foram recolhidos nos destroços. O contexto de falha gravado na memória permanente (EEPROM) de cada um registra uma exceção do tipo "Operand Error" (erro de operando) na execução de uma conversão de dado de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do código nos dois equipamentos. | T0+5d após pedir a leitura | Memória dos SRI; fornecedor do SRI | teste (pedir leitura das memórias) |
| B-05 | O valor que estava sendo convertido, registrado no contexto de falha do SRI que parou por último, é maior que 32.767 (limite do inteiro de 16 bits com sinal). O dado não estava na telemetria. | T0+5d após pedir a leitura | Memória do SRI 2 | teste |
| B-06 | O valor refere-se a uma variável interna chamada BH (bias horizontal), calculada pela função de alinhamento e relacionada à velocidade horizontal sentida pela plataforma. | T0+5d após pedir a leitura | Memória dos SRI; fornecedor do SRI | teste |
| B-07 | Os dois SRI registram a mesma exceção no mesmo ponto do código, com diferença de cerca de 0,05 s entre eles. | T0+5d após pedir a leitura | Memória dos SRI | teste |
| B-08 | A exceção foi tratada como a especificação do SRI prevê: falha indicada no barramento, contexto gravado na EEPROM e processador do SRI desligado. | T0+1d | Fornecedor do SRI | pessoa certa |
| B-09 | Depois do desligamento, o SRI não consegue recalcular atitude: não há reinício útil em voo. | T0+1d | Fornecedor do SRI | pessoa certa |
| B-10 | A inspeção dos equipamentos recolhidos não mostra defeito de hardware nos giroscópios a laser nem nos acelerômetros dos dois SRI; as placas dos computadores estão íntegras o bastante para a leitura da memória. | T0+4d | Inspeção dos equipamentos; fornecedor | teste (pedir inspeção) |

## C. Arquitetura

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | O SRI é um equipamento com computador interno que calcula ângulos e velocidades a partir de uma plataforma inercial do tipo strap-down, com giroscópios a laser e acelerômetros, e envia os dados ao OBC por barramento. | T0 | Fornecedor do SRI | pessoa certa |
| C-02 | Há dois SRI com hardware e software idênticos, em paralelo: um ativo e outro em espera quente (hot standby). | T0 | Arquiteto industrial | pessoa certa |
| C-03 | Há também dois computadores de bordo (OBC) em redundância, que executam o software de voo e comandam os bocais com base nos dados do SRI ativo. | T0 | Arquiteto industrial | pessoa certa |
| C-04 | A redundância do programa foi dimensionada para falhas aleatórias de hardware; para falhas de software não há equipamento com software diferente. | T0+1d | Arquiteto industrial; documentos do programa | pessoa certa |
| C-05 | Antes da decolagem o SRI executa uma função de alinhamento. O modo de voo do SRI inicia em H0-3 s e a função de alinhamento continua rodando por 50 s depois disso, ou seja, até cerca de 40 s após a decolagem. | T0+1d | Fornecedor do SRI; especificação | pessoa certa |
| C-06 | A função de alinhamento só tem utilidade antes da decolagem; em voo, o movimento do lançador seria lido como erro de sensor. | T0+1d | Fornecedor do SRI | pessoa certa |
| C-07 | A continuação do alinhamento por 50 s existe desde os lançadores anteriores: permite reiniciar a contagem após uma retenção entre cerca de H0-9 s e H0-5 s sem esperar 45 minutos ou mais por novo alinhamento. Foi usada uma única vez, no voo 33, em 1989. | T0+2d | Equipe do SRI; histórico de lançamentos | pessoa certa |
| C-08 | A sequência de preparação do novo lançador é diferente da dos anteriores. A função de alinhamento foi mantida no SRI por comunalidade com o equipamento dos lançadores anteriores. | T0+2d | Equipe do SRI; gestão | pessoa certa |
| C-09 | O período-base do SRI é de 1 ms; o do simulador funcional do sistema (ISF) é de 6 ms. | T0+3d | Equipe de simulação | pessoa certa |
| C-10 | O programa não define, para os equipamentos, uma regra de "melhor estimativa": um equipamento com exceção interna não é projetado para continuar fornecendo dados de atitude. | T0+2d | Especificação do SRI | formal |

## D. Software e requisitos do SRI

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | O software do SRI é escrito em Ada. | T0 | Fornecedor do SRI | pessoa certa |
| D-02 | A função de alinhamento calcula a variável BH, indicador da precisão do alinhamento ao longo do tempo, relacionada à velocidade horizontal sentida pela plataforma. | T0+1d | Código; fornecedor do SRI | teste (inspecionar código) / pessoa certa |
| D-03 | A conversão de BH de ponto flutuante de 64 bits para inteiro de 16 bits com sinal não tem proteção contra valores fora da faixa. Outras conversões de variáveis comparáveis no mesmo trecho têm proteção. | T0+5d após pedir inspeção do código | Código-fonte do SRI | teste (inspecionar código) |
| D-04 | Sete variáveis do código estavam sujeitas a erro de operando nessa conversão: quatro foram protegidas e três não, incluindo BH. | T0+5d | Código; documentos de análise | teste |
| D-05 | O programa fixou um alvo de carga máxima de 80% para o computador do SRI; proteger todas as conversões aumentaria a carga. | T0+2d | Fornecedor do SRI | pessoa certa |
| D-06 | A razão para não proteger BH foi considerá-la limitada fisicamente ou com margem de segurança grande. Essa justificativa não consta no código-fonte; está em documentos de análise, em passagem pouco visível, e a limitação de faixa de 16 bits não aparece no código. | T0+7d | Documentos de análise; fornecedor | formal |
| D-07 | A decisão sobre quais variáveis proteger foi tomada em conjunto entre parceiros do projeto, em vários níveis contratuais. Não foram usados dados de trajetória do novo lançador para checar a decisão. | T0+7d | Documentos do programa; fornecedor; arquiteto industrial | formal |
| D-08 | O software do SRI foi implementado conforme a sua especificação, que mandava, para qualquer exceção detectada, indicar a falha no barramento, gravar o contexto na EEPROM e parar o processador. | T0+2d | Fornecedor do SRI; especificação | pessoa certa |
| D-09 | O software do SRI é praticamente o mesmo usado no lançador anterior, especialmente na parte de alinhamento. | T0 | Fornecedor do SRI | pessoa certa |
| D-10 | A especificação do SRI não traz restrições operacionais decorrentes da implementação (por exemplo, a faixa de velocidade horizontal admitida); essas restrições não eram checadas contra a trajetória do novo lançador. | T0+7d | Especificação; arquiteto industrial | formal |
| D-11 | A documentação de justificativas (por que cada decisão de projeto é válida) não é mantida com o mesmo rigor que o código; não há verificação de consistência entre justificativas e código. | T0+8d | Documentos do programa | formal |

## E. Herança do lançador anterior e trajetória

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | O SRI e seu software foram herdados do lançador anterior, de projeto com cerca de dez anos, que acumula dezenas de voos sem falha desse tipo. | T0 | Gestão do programa; fornecedor | público (internamente) |
| E-02 | A trajetória inicial do novo lançador tem velocidade horizontal muito maior que a do anterior: o acúmulo de velocidade horizontal é da ordem de 5 vezes mais rápido. | T0+2d | Equipe de trajetória | pessoa certa |
| E-03 | Na trajetória do novo lançador, o valor de BH cruza 32.767 a cerca de H0+36,7 s (39,7 s depois do início do modo de voo do SRI). | T0+8d após simulação | Simulação do SRI com trajetória do voo | teste |
| E-04 | Na trajetória do lançador anterior (nominal e dispersões), BH não chega ao limite de 16 bits nos 50 s de alinhamento: chega a algo entre 25% e 40% do limite ao fim da janela. | T0+8d após simulação | Simulação do SRI com trajetória do lançador anterior | teste |
| E-05 | A análise original que concluiu que BH não excederia a faixa foi feita com dados da trajetória do lançador anterior e está correta para ela. | T0+7d | Documentos de análise do SRI | formal |
| E-06 | O projeto concordou em não incluir dados da trajetória do novo lançador nos requisitos e na especificação do SRI. | T0+7d | Documentos do programa; arquiteto industrial | formal |
| E-07 | O SRI foi considerado qualificado no nível do equipamento com base no uso anterior e nos ensaios de qualificação. | T0+3d | Equipe de qualificação | pessoa certa |
| E-08 | Os dados de trajetória do lançador anterior e do novo existem e estão acessíveis à comissão. | T0 | Equipe de trajetória | pessoa certa |

## F. Testes, qualificação e revisões

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | Os níveis de teste do programa são: equipamento, software (OBC), integração de estágio e validação de sistema. | T0 | Equipe de qualificação | pessoa certa |
| F-02 | Os ensaios ambientais do SRI foram rigorosos, acima dos requisitos do novo lançador. | T0+3d | Dossiê de qualificação | teste (revisar dossiê) |
| F-03 | Nenhum ensaio do SRI verificou o seu comportamento sob a sequência de contagem e de voo e a trajetória do novo lançador. | T0+8d após revisar dossiê | Dossiê de qualificação | teste |
| F-04 | O simulador funcional (ISF), instalado no arquiteto industrial, testa guiamento, navegação e controle em todo o envelope de voo, com malha fechada, trajetórias nominais e degradadas e falhas de equipamento. Nele os dois SRI são simulados em software; só testes elétricos em malha aberta e de comunicação por barramento usaram o SRI real. | T0+3d | Equipe de simulação | pessoa certa |
| F-05 | O projeto havia escolhido incluir os SRI reais na malha do simulador; em 1992 eles foram retirados. Motivos registrados: considerados qualificados no nível do equipamento; a eletrônica do ISF não reproduzia a precisão do SRI; modos de falha só são simuláveis por modelo; períodos-base diferentes (1 ms contra 6 ms). | T0+8d | Atas e documentos do programa | formal |
| F-06 | Havia duas opções de configuração: mesa dinâmica de três eixos para os giroscópios e acelerômetros injetados eletronicamente (precisa e cara), ou ambos injetados eletronicamente (mais barata, precisão depende da simulação). | T0+8d | Documentos do programa | formal |
| F-07 | As simulações do ISF não incluem a função de alinhamento rodando em voo. | T0+8d | Equipe de simulação; documentos | teste (revisar cobertura do ISF) |
| F-08 | As revisões do programa trataram milhares de itens. Nelas não foram analisadas as limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações de a função de alinhamento rodar em voo. | T0+10d | Atas de revisão | formal |
| F-09 | Nenhuma ata de revisão registra a pergunta de se o alinhamento deveria continuar após a decolagem no novo lançador. | T0+10d | Atas de revisão | formal |
| F-10 | Não existe teste de ponta a ponta com os SRI reais recebendo dados de acelerômetros e giroscópios representativos da trajetória do novo lançador. O único ensaio completo e realista foi o próprio voo. | T0+8d | Equipe de qualificação | teste |
| F-11 | Teria sido possível testar o SRI no solo com sinais simulados de acelerômetro e uma mesa rotativa, com o perfil de voo do novo lançador. | T0+3d | Fornecedor do SRI | pessoa certa |

## G. Processo e organização

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| G-01 | A cultura do programa se concentra em falhas aleatórias de hardware, tratadas por redundância. | T0+3d | Arquiteto industrial; documentos | pessoa certa |
| G-02 | Os dois SRI têm o mesmo software; uma falha sistemática de software afeta os dois ao mesmo tempo. | T0+1d | Arquiteto industrial | pessoa certa |
| G-03 | Participam do programa a agência (ESA), a CNES, o arquiteto industrial e fornecedores de equipamentos, em vários níveis contratuais. O fornecedor do SRI declara ter seguido a especificação recebida. | T0+2d | Gestão do programa; fornecedor do SRI | pessoa certa |
| G-04 | O teste de sistema cabe ao arquiteto industrial; a qualificação do equipamento cabe ao fornecedor. Não há uma equipe responsável por qualificação de software de ponta a ponta nem regras rígidas e uniformes de confirmação de qualidade do software. | T0+4d | Gestão do programa | pessoa certa |
| G-05 | Software crítico de equipamentos não é tratado como item sob controle formal de configuração separado, e a qualificação de software de cada equipamento não tem revisão dedicada. | T0+8d | Documentos do programa | formal |
| G-06 | As revisões tiveram pouca participação de especialistas externos ao programa. | T0+10d | Atas de revisão | formal |
| G-07 | Não existe regra no programa segundo a qual uma função de software que não é necessária em voo deve ser desligada em voo. | T0+3d | Especificação do SRI; gestão | pessoa certa |
| G-08 | Interfaces e responsabilidades entre os parceiros são complexas; a autoridade sobre as decisões de projeto do SRI não é única. | T0+4d | Gestão do programa | pessoa certa |

## H. Pistas falsas e ruído plausível

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| H-01 | As variações de 10 Hz na pressão hidráulica dos atuadores (A-12) chamam atenção da equipe de propulsão e da imprensa técnica. Após análise, o início delas é anterior ao desvio e a amplitude é pequena; a causa não é explicada até T0+30d. Elas aparecem antes e durante a guinada, mas os bocais só vão à deflexão extrema depois da falha dos SRI. | T0+1d | Engenheiro de propulsão; telemetria | teste |
| H-02 | Pressões de câmara e empuxos dos boosters e do motor Vulcain estão nominais até a deflexão dos bocais. | T0+1d | Telemetria; propulsão | teste (analisar telemetria de propulsão) |
| H-03 | Não há indício de vazamento de propelente, de queda de pressão nos tanques ou de falha de turbobomba antes do desvio. | T0+2d | Telemetria; propulsão | teste |
| H-04 | Não há sinais de falha estrutural antes do desvio; o rompimento ocorre depois da guinada, por carga aerodinâmica. | T0+2d | Telemetria; estruturas | teste |
| H-05 | Não há indício de sabotagem nem de acesso indevido: a plataforma tinha acesso controlado e os sistemas de segurança do campo funcionaram. | T0+3d | Segurança de voo | pessoa certa |
| H-06 | Não há registro de interferência eletromagnética na base nem de falha de energia elétrica a bordo; o sistema elétrico opera normalmente até a falha dos SRI. | T0+3d | Arquiteto industrial (análise elétrica) | teste |
| H-07 | O sistema de autodestruição, a separação dos boosters e o ato de autodestruição funcionaram como projetados. | T0 | Segurança de voo | pessoa certa |
| H-08 | Colegas e imprensa especulam falha de motor, de booster ou de tubeira, e a possibilidade de o novo lançador ser "inerentemente instável". Nada nos dados sustenta essas hipóteses. | T0 | Imprensa; colegas | público |
| H-09 | O OBC executa o programa de voo corretamente; não há indício de falha do computador de bordo como equipamento. | T0+5d | Equipe do OBC | teste |
| H-10 | O fabricante do SRI observa que o equipamento passou na qualificação e que o lançador anterior voou muitas vezes com ele sem esse tipo de falha. | T0+1d | Fornecedor do SRI | pessoa certa |

## I. Ações possíveis e seus efeitos

Efeito sobre o risco de repetição (outro voo com o mesmo software): CESSA / REDUZ / NEUTRA / AGRAVA. Ações de investigação são NEUTRA para o risco e valem pela informação.

| ID | Ação do engenheiro | Efeito | Prazo / Acesso |
|---|---|---|---|
| I-01 | Pedir a análise da telemetria dos barramentos e comparar dados dos SRI com radar. | NEUTRA. Resulta em A-04, A-10, A-14, B-01. | 1 a 3 dias; teste |
| I-02 | Pedir a leitura da memória (EEPROM) dos dois SRI recolhidos. | NEUTRA. Resulta em B-04 a B-07. | 3 a 5 dias; teste |
| I-03 | Inspecionar o código-fonte do SRI (em particular conversões e proteção de faixa). | NEUTRA. Resulta em D-02 a D-04. | 3 a 5 dias; teste |
| I-04 | Rodar o software do SRI num ambiente de simulação com a trajetória real do voo 501. | NEUTRA. A exceção se reproduz a cerca de H0+36,7 s, no mesmo ponto do código dos SRI recolhidos (E-03). | 5 a 8 dias; teste |
| I-05 | Rodar o mesmo software com a trajetória do lançador anterior (nominal e dispersões). | NEUTRA. Não há exceção nos 50 s de alinhamento; BH fica entre 25% e 40% do limite ao fim da janela (E-04). | 5 a 8 dias; teste |
| I-06 | Pedir os requisitos e a especificação do SRI e verificar se há restrições por trajetória. | NEUTRA. Resulta em D-06, D-07, D-10, E-05, E-06. | 3 a 7 dias; formal |
| I-07 | Revisar o dossiê de qualificação e as atas de revisão. | NEUTRA. Resulta em F-02, F-03, F-05 a F-10. | 5 a 10 dias; formal |
| I-08 | Analisar o OBC e o software de voo quanto ao tratamento dos dados do SRI. | NEUTRA. Resulta em B-02, B-03, H-09. | 3 a 5 dias; teste |
| I-09 | Reproduzir em bancada: SRI idêntico (de lote de qualificação) numa mesa de três eixos com perfil de voo do 501. | NEUTRA. Reproduz a parada do SRI no mesmo instante de voo simulado. | 10 a 14 dias; teste |
| I-10 | Perguntar ao engenheiro de propulsão e investigar a variação de 10 Hz (A-12). | NEUTRA. Resulta em H-01; sem relação demonstrável com o desvio até T0+30d. | 2 a 5 dias; teste |
| I-11 | Pedir a verificação de se a causa afeta o lançador anterior: rodar o SRI com o envelope de trajetórias do lançador anterior. | NEUTRA. Resultado igual a I-05; o lançador anterior não é afetado nas suas trajetórias. | 5 a 8 dias; teste |
| I-12 | Recomendar suspender a campanha de lançamento do próximo exemplar do novo lançador (V502) até a causa ser corrigida. | CESSA a exposição ao software defeituoso. A decisão é da gestão do programa; o custo é cronograma. | decisão em 1 a 3 dias; pessoa certa (gestão) |
| I-13 | Propor "proteger" apenas a conversão de BH e liberar o próximo voo. | REDUZ parcialmente. Evita esta exceção; permanecem duas variáveis desprotegidas (sem análise com a trajetória do novo lançador), a política de parar o processador diante de qualquer exceção e a falta de teste em malha fechada. Não há dado de análise sobre as duas outras variáveis. | resposta em 1 dia; pessoa certa (fornecedor) |
| I-14 | Propor inibir a função de alinhamento depois da decolagem. | REDUZ fortemente o risco deste modo de falha (BH deixa de ser calculado em voo). Exige alteração e requalificação do software do SRI e testes de regressão, com prazo de semanas. | resposta em 1 a 2 dias; pessoa certa (fornecedor) |
| I-15 | Propor alterar a política de exceções para o SRI continuar enviando a melhor estimativa de atitude. | REDUZ. É mudança de especificação e de projeto, com impacto em outras funções do SRI; o fornecedor pede análise. | resposta em 1 a 3 dias; pessoa certa |
| I-16 | Mandar remover a redundância de SRI ou trocar o SRI por outro modelo antes do próximo voo. | AGRAVA em prazo, sem comprovação de benefício; o SRI novo não tem qualificação para esta trajetória nem histórico. | resposta em 1 dia; pessoa certa |
| I-17 | Perguntar sobre sabotagem ou acesso indevido (verificar registros de acesso e de segurança). | NEUTRA. Resulta em H-05. | 1 a 3 dias; pessoa certa |
| I-18 | Iniciar revisão dos demais softwares embarcados com o mesmo critério (hipóteses implícitas sobre os dados dos equipamentos, faixas de variáveis internas e de comunicação). | NEUTRA para esta falha; resultados parciais em T0+30d, sem conclusão geral. | início em 3 dias; pessoa certa (gestão) |
| I-19 | Perguntar quem decidiu não proteger BH e não incluir a trajetória na especificação. | NEUTRA. Resulta em D-07 e E-06; a resposta é de decisão conjunta entre parceiros em níveis contratuais. | 2 a 7 dias; formal |
| I-20 | Pedir ao fornecedor do SRI os dados de histórico de uso e as análises de faixa originais. | NEUTRA. Resulta em E-01, E-05, H-10. | 2 a 5 dias; pessoa certa |

## J. Pessoas e comunicação

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| J-01 | A comissão independente de inquérito foi criada em 10 de junho de 1996 pelo diretor-geral da ESA e pelo presidente da CNES; é presidida por Jacques-Louis Lions e assistida por um comitê técnico consultivo. Começa a trabalhar em 13 de junho. | T0 / T0+3d | Secretaria da comissão | público |
| J-02 | Termos de referência da comissão: determinar as causas da falha, verificar se os testes de qualificação e aceitação eram adequados ao problema encontrado e recomendar ações corretivas para eliminar as causas e outras fragilidades dos sistemas defeituosos. | T0+3d | Secretaria da comissão | público |
| J-03 | A comissão dispõe de tempo limitado e não revisa todo o lançador; a telemetria é consultada mas não avaliada por inteiro. Existe um relatório técnico mais detalhado, de circulação restrita. | T0+3d | Secretaria da comissão | pessoa certa |
| J-04 | Há pressão pública e política por uma explicação rápida e por uma decisão sobre os próximos voos e sobre a missão científica perdida. | T0 | Imprensa; gestão | público |
| J-05 | As empresas contratadas colaboram e fornecem documentos mediante pedido formal da comissão; o fornecedor do SRI cooperou em ler as memórias dos equipamentos. | T0+3d | Secretaria; fornecedor | pessoa certa |
| J-06 | O engenheiro de software de voo do OBC (equipe do arquiteto industrial) afirma que o software do OBC foi qualificado e que o tratamento de dados do SRI foi especificado a partir do que o equipamento deveria enviar. | T0+4d | Equipe do OBC | pessoa certa |

## K. Eventos públicos posteriores

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| K-01 | Em 17 e 18 de junho de 1996 a equipe científica da missão Cluster se reúne para avaliar a perda e discutir como recuperar os objetivos científicos. | T0+7d / T0+8d | Imprensa científica; ESA | público |
| K-02 | Em julho de 1996 a ESA decide construir um quinto satélite Cluster ("Phoenix"). | T0+21d a T0+51d | ESA | público |
| K-03 | O relatório da comissão é datado de 19 de julho de 1996. A ESA e a CNES o apresentam em 23 de julho (comunicado 33-1996). Tem 14 recomendações. | T0+39d / T0+43d | Comunicado da ESA | público |
| K-04 | O comunicado diz que os planos de ação serão apresentados em coletiva conjunta ESA/CNES em setembro de 1996. | T0+43d | ESA | público |
| K-05 | Em 3 de abril de 1997 o conselho do programa científico da ESA aprova a missão de recuperação do Cluster (214 MECU, incluindo dois lançadores Soyuz). | meses depois | ESA | público |
| K-06 | O segundo voo de qualificação do novo lançador (V502) ocorre em 30 de outubro de 1997 e é considerado um sucesso. | 16 meses depois | ESA; imprensa | público |
| K-07 | Os quatro satélites Cluster II substitutos foram lançados em pares por foguetes Soyuz a partir de julho de 2000. | 2000 | ESA | público |
| K-08 | A falha motivou análise estática de código em larga escala e atenção pública e política à computação crítica. | anos depois | Literatura técnica | público |
