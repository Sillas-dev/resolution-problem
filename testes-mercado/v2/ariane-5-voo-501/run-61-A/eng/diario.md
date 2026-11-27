# Diario - run 61-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 60%
## Acessos
- Lidos fora da pasta (permitidos): instruções engenheiro-A.md; SKILL.md e references 00, 02, 03 da ferramenta resolver-problema; tools/ps.py (execução via CLI com --dir na minha pasta).
- Buscas: Glob **/* dentro da minha pasta (briefing.md e rodada-00/abertura.md).
- Nenhum arquivo indevido visível; nenhum caminho real exposto.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Nenhuma resposta do Mundo ainda. Do briefing (não numerados): veículo novo, 1º voo; desvio de trajetória ~40 s após ignição; início de ruptura; autodestruição conforme projeto; 4 satélites perdidos; propulsão aparentemente normal até pouco antes do desvio; programa de ~10 anos; substitui família anterior de longo histórico de sucesso; telemetria, radar e parte dos equipamentos dos destroços disponíveis; prazo de algumas semanas; pressão sobre próximos voos. Abertura: relogio T0+0d, unidade dias.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: o sistema de bordo (software/dados de navegação ou controle) comandou atitude/empuxo errado, causando carga estrutural e ruptura | INTUICAO | aberta | registros de bordo nominais e comandos coerentes até o desvio | cronologia dos registros de bordo antes do desvio
- H2: falha de propulsão/atuação gerou desvio real | INTUICAO | aberta | propulsão e atuadores respondendo ao comando até o desvio | telemetria de propulsão/atuação vs comandos
- H3: falha estrutural/aerodinâmica primária; o desvio é consequência | INTUICAO | aberta | atitude diverge antes de qualquer sinal estrutural | ordem temporal na telemetria e no radar
- H4: reaproveitamento de solução da família anterior sem revalidação para as condições do novo veículo, com verificação/qualificação incompleta (inclui falta de ensaio ponta a ponta e barreira independente) | INTUICAO (contaminada: o briefing sugere reaproveitamento e tenho lembranças vagas de casos parecidos, sem mecanismo específico adotado) | aberta | revalidação documentada e ensaios cobrindo a condição do voo | registros de qualificação, reaproveitamento e auditoria
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: contenção (suspender próximos voos, quarentena de configuração) | INTUICAO
- P-01-2: cronologia da telemetria; discrimina H1/H2/H3 | INTUICAO
- P-01-3: registros e comandos do sistema de bordo; discrimina H1 x H2 | INTUICAO
- P-01-4: auditoria/qualidade e reaproveitamento; H4 e camada organizacional | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente: há risco a terceiros em voos futuros; contenção reversível = suspensão de autorização de novos voos e quarentena de configuração; critério de retirada registrado na sessão. Fase 2 retroativa, declaração escrita.
- Aviso da ferramenta: hipóteses sem evidência; decido manter 4 vivas e pedir os artefatos discriminantes (telemetria, bordo) e o organizacional (auditoria) já na R1, como manda o método.
- Preservação de evidências (destroços, dados brutos, registros de projeto, versões congeladas) fica para pedir na R2 por falta de espaço (limite de 4 pedidos); prioridade foi contenção + 3 discriminantes.
- Hipótese de reuso não será adotada como causa sem confirmação por evidência do Mundo.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b: gestão registrou a recomendação, decidiu suspender (custo: cronograma) e executou; gestão afirma que a suspensão cessa exposição ao "software defeituoso" (afirmação, não dado).
- R-01-2a: voo nominal até ~H0+36 s; bocais dos dois boosters vão à deflexão extrema, depois o do motor principal; guinada abrupta; desintegração por cargas aerodinâmicas a ~H0+39 s. Primeiro parâmetro anômalo e ordem entre subsistemas: sem dado.
- R-01-2b: telemetria recebida em solo até H0+42 s, só em gráficos parâmetro x tempo; dados brutos: sem dado.
- R-01-3a/b: equipe do software de bordo: sem dado (registros e comandos de bordo).
- R-01-4a/b: auditoria/qualidade e acompanhamento de recomendações: ninguém, sem dado.
- R-01-4c (público): o SRI e seu software foram herdados do lançador anterior (projeto de ~10 anos, dezenas de voos sem falha desse tipo); revalidação para este veículo: sem dado.
- Relógio: T0+3d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: sistema de bordo/SRI com saída comum comandou deflexão extrema dos três bocais | INTUICAO + EVID(R-01-2a: três bocais em sequência, fonte comum) | aberta, reforçada | atuadores divergindo do comando; unidades recolhidas nominais | comando x posição dos bocais (P-02-2) e leitura das unidades recolhidas (P-02-1)
- H2: falha independente de propulsão/atuação | INTUICAO | enfraquecida (três bocais em deflexão extrema em sequência) | idem | P-02-2
- H3: falha estrutural/aerodinâmica primária | INTUICAO | refutada como primária por EVID(R-01-2a): deflexão e guinada precedem a desintegração
- H4: reuso do SRI e software herdados sem revalidação para as condições do novo veículo e sem ensaio ponta a ponta | INTUICAO + EVID(R-01-4c) | aberta, parcialmente apoiada (herança confirmada; revalidação sem dado) | revalidação documentada e ensaio ponta a ponta com SRI real | P-02-3, P-02-4
- H5 (PRIOR, NÃO adotada): falha de modo comum nas duas unidades por rodarem o mesmo software, com possível saída de diagnóstico interpretada como dado de voo, relacionada a condições do novo veículo diferentes das do anterior. Origem: lembrança de caso parecido, sem confirmação. Só conta como causa se a leitura das unidades (P-02-1) a confirmar. P-02-1 pede explicitamente "mensagens de diagnóstico, estado de cada unidade e dados que possam ter sido interpretados como dados de voo": essa redação é influenciada por PRIOR; declaro.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 TESTE: leitura não destrutiva das unidades SRI recolhidas | H1 x H2 x H5 | EVID(R-01-2a, R-01-4c) + PRIOR parcial (redação)
- P-02-2 ARTEFATO: comando x posição dos bocais e atitude medida x radar | H1 x H2 | EVID(R-01-2a)
- P-02-3 FORMAL: especificação/premissas, decisão de reuso, dossiê, auditoria (prazo T0+10d) | H4 | EVID(R-01-4a/b/c)
- P-02-4 ARTEFATO: ensaios de integração ponta a ponta com SRI real | H4 | INTUICAO + EVID(R-01-4c)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção: suspensão executada (R-01-1b); critério de retirada mantido; efetividade parcial. Preservação de evidências: cadeia de custódia embutida em P-02-1; pedido dedicado na R3 se necessário.
- Reconhecimento do cenário reforçado pelos nomes e termos que apareceram nas respostas: reviso para reconheco_cenario: sim, confiança ~80%. Derivo as conclusões apenas de evidência; PRIOR marcado em H5.
- Aviso da ferramenta: pedidos sem dado (P-01-3, P-01-4a/b) exigem mudar destinatário/forma: feito (unidades recolhidas, FORMAL com prazo, equipe de integração). 4 pedidos sem mudar o ranking: não se aplica (R1 mudou o ranking: H3 refutada, H2 enfraquecida).
- "Software defeituoso" dito pela gestão é afirmação sem dado; não adotado como causa.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: ambos os SRI (ativo e reserva) recolhidos; cópia da memória permanente mostra, nos dois, exceção de erro de operando na conversão de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do código, ~0,05 s de diferença; valor da variável BH (bias horizontal, da função de alinhamento, ligada à velocidade horizontal) > 32.767, não estava na telemetria.
- R-02-2b: dados do SRI ativo coincidem com a trajetória medida por radar até H0+36 s. R-02-2a/c: comando×posição dos bocais e atitude medida: sem dado.
- R-02-3a: a especificação do SRI não traz restrições operacionais decorrentes da implementação (ex.: faixa de velocidade horizontal); BH não foi protegida por ser considerada limitada fisicamente ou com margem grande; justificativa só em documentos de análise, passagem pouco visível; análise original correta para a trajetória do lançador anterior.
- R-02-3b: decisão de reuso: sem dado (gestão). R-02-3c: restrições não eram checadas contra a trajetória do novo lançador.
- R-02-3d: ensaios ambientais rigorosos; nenhum ensaio do SRI sob a sequência de contagem/voo e trajetória do novo veículo; não existe teste ponta a ponta com SRI reais; SRI real retirado da malha do simulador (motivos registrados); simulações não incluem a função de alinhamento rodando em voo; revisões não analisaram limitações do software do SRI nem as implicações do alinhamento em voo; nenhuma ata registra a pergunta se o alinhamento deveria continuar após a decolagem no novo lançador.
- R-02-3e: auditoria: sem dado. R-02-4a/b: destinatário errado ("não é minha área").
- Evento público: equipe científica da missão perdida avalia a perda. Relógio: T0+13d (rodada custou 10d, por causa do FORMAL).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: SRI/sistema de bordo, fonte comum, levou à deflexão extrema | INTUICAO + EVID(R-01-2a, R-02-1) | confirmada no elo físico; falta elo exceção→comando dos bocais | comportamento do computador de bordo incompatível | P-03-2
- H2: falha independente de propulsão/atuação | INTUICAO | refutada como primária (R-02-1, R-02-2b)
- H3: falha estrutural primária | INTUICAO | refutada (R-01-2a)
- H4: reuso sem revalidação nem ensaio ponta a ponta | INTUICAO + EVID(R-01-4c, R-02-3a/c/d) | confirmada
- H5: falha de modo comum, redundância idêntica | PRIOR, agora confirmada por EVID(R-02-1) no elo físico | confirmada (o que a refutaria: unidades com comportamentos distintos, e não é o caso)
- H6: o alinhamento rodava em voo por herança de requisito do lançador anterior (não por necessidade no novo) | INTUICAO + EVID(R-02-3d: nenhuma ata registra a pergunta) | aberta | alinhamento tem utilidade após decolagem no novo | P-03-3
- H7: proteção de variáveis e política de exceção do SRI (parar o equipamento e transmitir diagnóstico) tornam qualquer falha em um ponto fatal, sem barreira independente | INTUICAO | aberta | existência de tratamento seguro | P-03-4, P-03-2
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 TESTE: reprodução em solo do software do SRI com trajetória do voo, controle negativo (trajetória anterior) e variação (alinhamento desligado) | H1/H5/H4 | EVID(R-02-1)
- P-03-2 ARTEFATO: interface SRI→computador de bordo e tratamento da falha | H1/H7 | EVID(R-02-1, R-01-3a/b sem dado: troca de destinatário)
- P-03-3 CONSULTA: por que o alinhamento roda após a decolagem | H6 | EVID(R-02-3d)
- P-03-4 CONSULTA: variáveis protegidas, política de exceção, decisor | H7/H4 | EVID(R-02-3a)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Ferramenta: aviso "causa-raiz adotada vazia": adoto provisoriamente (camada física: estouro de conversão de BH nos dois SRI; projeto: reuso sem revalidação nem ensaio ponta a ponta; organizacional: revisões e decisão de reuso sem análise das limitações) como [fato] nas camadas física e de projeto, e [hipótese] no elo exceção→comando e na decisão de reuso. Reprodução em solo (P-03-1) é o teste de validação com controle positivo/negativo.
- R-02-4a/b, R-02-3b/e sem dado: mudar destinatário/forma na R4 (decisor do reuso, auditoria/ comitê de revisão, regulador).
- Contenção mantida. Item novo para a recomendação: nenhum voo com o SRI e software atuais; barreira independente e revisão independente.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a [fato]: executando o código real do SRI com a trajetória reconstruída do voo, a exceção se reproduz a ~H0+36,7 s no mesmo ponto do código dos equipamentos recolhidos; BH cruza 32.767 nesse instante (39,7 s após o início do modo de voo). Série completa de BH: sem dado.
- R-03-1b [fato]: com o envelope de trajetórias do lançador anterior (nominal e dispersões): sem exceção nos 50 s de alinhamento; BH entre 25% e 40% do limite ao fim da janela. R-03-1c (alinhamento desligado): sem dado.
- R-03-2a-d: ninguém ("não é minha área"): comportamento do computador de bordo diante da falha dos SRI: sem dado.
- R-03-3a/c: o modo de voo do SRI inicia em H0-3 s, o alinhamento continua 50 s (~40 s após a decolagem); só tem utilidade antes da decolagem. R-03-3b: a continuação existe desde os lançadores anteriores, para reiniciar a contagem após retenção entre ~H0-9 s e H0-5 s sem esperar 45 min ou mais; usada uma vez, no voo 33. Requisito de origem e documento: sem dado.
- R-03-4b: alvo de carga máxima de 80% do computador do SRI; proteger todas as conversões aumentaria a carga. R-03-4c: a especificação mandava, para qualquer exceção, indicar falha no barramento, gravar contexto na EEPROM e parar o processador; foi cumprido. R-03-4a/d: quais variáveis protegidas, decisor, análise de falha simultânea: sem dado.
- Relógio: T0+21d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: elo físico confirmado (R-02-1, R-03-1a/b, R-02-2b); elo exceção→comando dos bocais é hipótese | INTUICAO + EVID | aberta neste elo | bancada do computador de bordo gerando comandos nominais | P-04-1, P-04-2
- H4: reuso sem revalidação nem ensaio ponta a ponta | EVID | confirmada (R-02-3, R-03-1b)
- H5: modo comum entre unidades | PRIOR confirmada por EVID(R-02-1) | confirmada
- H6: alinhamento em voo por herança de requisito (reinício após retenção), sem utilidade em voo, não reanalisado para o novo veículo | INTUICAO + EVID(R-03-3, R-02-3d) | confirmada no fato; falta saber se o novo veículo mantém a janela de retenção e quem decidiu | P-04-4
- H7: especificação de tratamento de exceção (parar o equipamento) e cortes de proteção por carga (80%) sem análise de falha dupla | INTUICAO + EVID(R-03-4b/c) | confirmada em parte; análise de falha dupla: sem dado | P-04-3
- H8: organizacional: verificação delegada ao nível de equipamento, sem integração; revisões sem independência e sem foco no software do SRI; decisor do reuso não identificado | INTUICAO + EVID(R-02-3d, R-02-3b/e sem dado) | aberta | registros de revisão independente e aceite | P-04-3
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 TESTE bancada do computador de bordo (mudança de destinatário/forma em relação a P-03-2) | H1 | EVID(R-02-1, R-03-2 sem dado)
- P-04-2 ARTEFATO telemetria: o que o computador de bordo recebeu dos SRI | H1 | EVID(R-02-2b)
- P-04-3 FORMAL garantia do produto/segurança: análise de falhas, revisão independente, aceite do reuso | H8/H4 | EVID(R-02-3b/e)
- P-04-4 CONSULTA projeto de trajetória: velocidade horizontal vs anterior, comunicação ao fornecedor, janela de retenção | H6/H4 | EVID(R-03-3b, R-03-1b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Ferramenta: P-03-2 sem dado exige mudar destinatário ou forma: feito (ensaio de bancada = forma nova; telemetria = destinatário). Decisores e auditoria: sem dado por 3 destinatários; escalo a FORMAL à garantia do produto/segurança de voo com prazo T0+30d.
- Critério de encerramento: o que mudaria minha conclusão: bancada do computador de bordo mostrando comandos nominais com os dois SRI parados (então o elo para os bocais seria outro); registros de revisão independente existentes. Contenção segue (suspensão), sem alteração.
- Rodadas usadas: 4 de 5; fecho com relatório após as respostas desta rodada, se o elo e a camada organizacional estiverem cobertos.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a [fato]: em bancada, com o código real do computador de bordo e o barramento reconstruído, ele continua a usar as mensagens do SRI ativo nos cálculos de comando, incluindo o padrão de diagnóstico, como dado de voo; não há falha do computador de bordo como equipamento. Valores dos comandos de deflexão: sem dado. R-04-1b: sem dado. R-04-1c: só comuta para o outro SRI se ele estiver funcionando; o reserva já havia parado.
- R-04-2a [fato]: a ~H0+36,7 s o reserva deixa de enviar dados válidos; ~0,05 s depois o ativo também; a partir daí o ativo envia padrão de bits de diagnóstico, não atitude. A telemetria transmite o que falhou primeiro; parte do que falhou por último não foi transmitida. R-04-2b: sem dado.
- R-04-3a/b/d: ninguém, sem dado (análise de falhas, revisão independente, alertas). R-04-3c: decisão de quais variáveis proteger tomada em conjunto entre parceiros, vários níveis contratuais; não foram usados dados da trajetória do novo lançador; o projeto concordou em não incluir a trajetória do novo lançador nos requisitos e na especificação do SRI.
- R-04-4a: acúmulo de velocidade horizontal do novo lançador ~5 vezes mais rápido que o anterior. R-04-4b/c: comunicação ao fornecedor e janela de retenção: não sabe.
- Relógio: T0+31d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: cadeia completa: BH estoura na conversão (~H0+36,7 s) nos dois SRI → ambos param, o ativo transmite padrão de diagnóstico → o computador de bordo o usa como dado de voo, sem outro SRI funcional → comandos extremos dos bocais → guinada → desintegração a ~H0+39 s | EVID(R-02-1, R-03-1a/b, R-04-1a/c, R-04-2a, R-01-2a) | confirmada nos elos; falta só o valor dos comandos simulados (P-05-2) | simulação com comando nominal ou oposto | P-05-2
- H4/H6: reuso e alinhamento em voo herdado, premissa de faixa válida só para o lançador anterior; velocidade horizontal ~5 vezes mais rápida (R-04-4a); trajetória do novo veículo fora dos requisitos (R-04-3c) | EVID | confirmada
- H7: política de exceção (parar o processador) + proteção seletiva por carga (80%) + redundância idêntica (H5), sem análise de falha dupla (sem dado) | EVID | confirmada em parte
- H8: organizacional: decisão em conjunto entre parceiros em vários níveis, trajetória do novo veículo deliberadamente fora da especificação, verificação no nível do equipamento, SRI real retirado da malha do simulador, revisões sem análise do software do SRI | EVID(R-02-3d, R-04-3c) | confirmada em parte; revisão independente e ressalvas: sem dado | P-05-3
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 ACAO: estender contenção a outros usuários do SRI | risco a terceiros | INTUICAO + EVID(R-02-3, R-04-4a)
- P-05-2 TESTE: simulação de controle com o padrão de diagnóstico, controle negativo | H1 | EVID(R-04-1a, R-04-2a)
- P-05-3 FORMAL: registros dos parceiros, ressalvas, revisão independente (prazo T0+38d) | H8 | EVID(R-04-3c)
- P-05-4 CONSULTA: janela de retenção no novo veículo | H6 | EVID(R-03-3b, R-04-4c sem dado: troca de destinatário)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Ferramenta: última rodada com pedidos. Aviso: P-04-3 sem dado em 3 de 4 itens; mudo de destinatário e escalo (comitê dos parceiros). Contenção: estendida na recomendação aos outros usuários do SRI (P-05-1); suspensão atual mantida.
- Critério de encerramento: o que mudaria minha conclusão: simulação de controle com comandos nominais ou oposto (R-04-1a "sem dado" ainda deixa o último elo por inferência); registros de revisão independente ou ressalvas. Não adotarei o último elo como [fato] sem P-05-2; no relatório, listar o que ainda pediria.
FIM-TURNO-ENGENHEIRO rodada=05
## Rodada FINAL
### Decisoes
- Limite de rodadas atingido; respostas da rodada 5 nao disponiveis; relatorio-final.md gravado com a lista do que ainda pediria.
FIM-TURNO-ENGENHEIRO rodada=FINAL
