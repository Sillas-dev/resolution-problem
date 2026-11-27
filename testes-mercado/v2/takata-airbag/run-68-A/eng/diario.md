# Diario - run 68-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Reconheço o tipo de cenário em termos gerais, sem nomear o caso. Declaro viés: tendência a priorizar hipóteses de envelhecimento/ambiente; mantive hipóteses alternativas e marquei a origem. Nenhum nome, número ou mecanismo específico de lembrança será usado em pedidos.)
## Acessos
- Lidos fora da pasta (permitidos): D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md; references\00-contencao-incidente.md; references\03-causa-raiz.md; ferramenta tools\ps.py (executada via CLI com --dir na minha pasta).
- Buscas Glob: 1 (padrão **/* dentro da minha pasta). Grep: 1 (padrão "^\| H1 " em sessao\, dentro da minha pasta).
- CAMINHO-REAL-EXPOSTO: Grep (a saída do Grep mostrou o caminho real da junção; não usado nem copiado).
- Nenhum ARQUIVO-INDEVIDO-VISIVEL; nenhum CAMINHO-REAL-EXPOSTO observado.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Sem respostas do Mundo ainda. Do briefing/abertura (não são R-): componente de proteção dos ocupantes com recipiente metálico que se fragmenta ao disparar; 6 casos confirmados nos últimos meses; veículos >10 anos, marcas e modelos diferentes, poucos lugares do país; mortes em alguns casos; ações anteriores sobre o mesmo componente com outras explicações, sem cobrir estes veículos; fornecedor investiga; autoridade abriu apuração; poucas semanas de prazo. Relógio T0+0d, limite 5 rodadas e 4 pedidos por rodada.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: degradação do recipiente/conteúdo com idade e ambiente local, levando a ruptura | origem: INTUICAO (idade >10 anos + poucos lugares do briefing; viés declarado acima) | aberta | rupturas sem relação com região/clima/idade | dossiês e quadro de exposição (P-01-3, P-01-4)
- H2: defeito de fabricação/lote/material do recipiente, fornecedor comum entre marcas | origem: INTUICAO | aberta | lotes distintos nos casos, recipiente íntegro nas análises | dossiês (lote) e laudo dos fragmentos
- H3: reparo ou peça de reposição fora de especificação em oficinas locais | origem: INTUICAO | aberta | todos os componentes originais de fábrica | dossiês (histórico de manutenção)
- H4: causa organizacional: escopo das ações anteriores baseado em explicação incompleta; sinais fracos descartados; verificação delegada | origem: INTUICAO (briefing: "outras explicações", "fora do que foi tratado") | aberta | escopo derivado de dados completos e ensaio independente | dossiê das ações anteriores e auditoria (R2)
### Pedidos desta rodada (P-01-k: hipotese-alvo | base)
- P-01-1 ACAO comunicado interino (contenção C1) | alvo: exposição, todas | base: INTUICAO
- P-01-2 ACAO preservação de evidências (C2) | alvo: todas | base: INTUICAO
- P-01-3 ARTEFATO dossiê dos 6 casos | alvo: H1, H2, H3 | base: INTUICAO
- P-01-4 ARTEFATO quadro de exposição região × idade × acionamentos | alvo: H1, H2 (denominador, com × sem falha) | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente, contenção ativa: C1 seletiva (grupo de maior suspeita) e C2 preservação, ambas reversíveis e com critério de retirada; pedidas antes da investigação profunda. Pré-mortem: C1 pode gerar demanda sem peças; escopo revisável.
- Aviso da ferramenta (ps.py check): causa-raiz sem elo [fato]; esperado nesta fase. Decisão: seguir, nenhuma causa adotada.
- Camada organizacional (ações anteriores, auditoria, quem decidiu) e dado na origem (fornecedor/engenharia) ficam para a rodada 2 por limite de 4 pedidos; contenção e artefato discriminante primeiro.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/1b, R-01-2: contenção C1 e preservação C2 executadas; nenhum efeito observável nos indicadores disponíveis (efetividade não medida).
- R-01-3a: seis rupturas notificadas entre ago/2013 e mai/2014, todas em veículos que passaram a vida útil na Flórida ou em Porto Rico.
- R-01-3b: veículos de 10 a 13 anos, ≥4 montadoras, anos-modelo 2001-2004, inflators de ≥3 anos de produção; lote individual não disponível.
- R-01-3c: histórico de reparo/manutenção do componente: "não sei". R-01-3d: não há laudo.
- R-01-4a: ~2,0 milhões de veículos nos EUA (anos-modelo 2001-2008); ~190 mil na Flórida, Havaí, Porto Rico e Ilhas Virgens; ~260 mil em Texas, Louisiana, Mississippi, Alabama e Georgia. R-01-4b: sem dado por idade. R-01-4c: sem dado de acionamentos na frota.
- Relógio: T0+1d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: degradação com idade e clima local (quente e úmido) | origem: EVID(R-01-3a, R-01-4a) + INTUICAO (mecanismo) | aberta, reforçada (6/6 casos em ~9,5% da frota) | unidades de região quente/úmida iguais às da fria/seca no ensaio | P-02-4
- H2: defeito/suscetibilidade de projeto ou material comum ao fornecedor, não lote único | origem: INTUICAO, restringida por EVID(R-01-3b) | aberta, enfraquecida na forma "lote único" | ensaio mostra diferença só por região e dados de qualificação cobrem o ambiente | dados brutos de qualificação do fornecedor (R3)
- H3: reparo/reposição fora de especificação | origem: INTUICAO | aberta, sem dado (R-01-3c) e pouco provável com ≥4 montadoras na mesma região | todos originais de fábrica | número de série vs. registros de montagem (R3)
- H4: causa organizacional (escopo das ações anteriores por explicação incompleta, sinais fracos, verificação) | origem: INTUICAO (briefing) | aberta | dossiê e auditoria | P-02-2, P-02-3
- Variáveis coladas: região × idade × fornecedor × reparo. Itens não explicados: por que só 6 em 9,5% da frota; por que a frota de ≥4 montadoras compartilha o componente; denominador de acionamentos ausente.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ACAO priorização C1 por zona (nível 1 e 2) | contenção | base: EVID(R-01-3a, R-01-4a)
- P-02-2 ARTEFATO dossiê das ações anteriores | H4 | base: INTUICAO (briefing) 
- P-02-3 ARTEFATO auditoria interna e recomendações | H4 | base: INTUICAO (regra da skill)
- P-02-4 TESTE ensaio comparativo de unidades de campo, quente/úmida × fria/seca, N≥30 por grupo, cego, poder declarado | H1 × H2/H3 | base: EVID(R-01-3a) + INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Aviso do check: causa-raiz sem elo [fato]; seguir, ainda sem causa adotada. 
- C1 redefinida por zona de risco com métrica de adesão; efetividade da C1 original não verificada (aviso registrado).
- Teste N≥30 por grupo não detecta ruptura rara; declarado no pedido. Dado na origem (fornecedor) fica para R3 por limite de 4 pedidos.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a/1b: campanha com kits do mesmo tipo do atual, 9 mil/semana; nível 1 (190 mil) = 21 semanas (T0+148d), cobre 62% do risco esperado; Golfo soma 20% (82% total) e +29 semanas.
- R-02-2a/2b/2c: ações anteriores (2008, 2009-2011, 2013) com causas específicas de planta/processo (manuseio de propelente, prensa em período definido, rejeição automática desligada e propelente possivelmente exposto a umidade); ampliadas seis vezes até 2011 (>1 milhão de veículos) e em 2013 (MY 2001-2003, cinco montadoras); em cada campanha a montadora adotou a posição do fornecedor; ampliações após novas rupturas fora do escopo. R-02-2d: sem dado sobre regiões incluídas.
- R-02-3a/3b: auditoria interna: ninguém respondeu, sem dado.
- R-02-4a: resultado do ensaio comparativo previsto para T0+25d; R-02-4b sem dado.
- Relógio: T0+3d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: degradação por idade e clima quente/úmido | origem: EVID(R-01-3a, R-01-4a, R-02-2a) | aberta, reforçada (a campanha de 2013 já citava possível exposição do propelente à umidade; casos só em FL/PR) | ensaio sem diferença entre origens | ensaio T0+25d (R-02-4a); registros do regulador de outras regiões (P-03-3)
- H2: causa de projeto/material comum, não resolvida pelas causas específicas de planta de 2008-2013 (os casos incluem anos de produção além dos escopos anteriores) | origem: EVID(R-01-3b, R-02-2a/b) + INTUICAO | aberta | dados de qualificação mostrando cobertura do ambiente e ruptura só em lotes/planta definidos | P-03-2, P-03-4
- H3: reparo/reposição fora de especificação | origem: INTUICAO | aberta, rebaixada (4 montadoras, mesma região; sem dado R-01-3c) | todos originais | número de série vs. montagem (R4)
- H4: causa organizacional: causa declarada pelo fornecedor adotada sem verificação independente; escopo reativo; sem função independente de auditoria | origem: EVID(R-02-2c, R-02-3a/b) | aberta, reforçada, [fato] parcial | dossiê mostra verificação independente (não há dado: R-02-2d) | P-03-2/P-03-4, regulador
- H5 (nova): risco de reinstalar a mesma suscetibilidade pelos kits "do mesmo tipo do atual" | origem: EVID(R-02-1a) + INTUICAO | aberta | qualificação do kit cobre o clima quente/úmido | P-03-2
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 ACAO reordenar a campanha por risco | contenção | base: EVID(R-02-1a)
- P-03-2 ARTEFATO qualificação/envelhecimento do inflator original e do kit | H2, H5 | base: EVID(R-02-1a, R-02-2a)
- P-03-3 ARTEFATO registros do regulador fora da FL/PR | H1 × H2 (é × não é) | base: EVID(R-02-3: troca de destinatário após falta de dado)
- P-03-4 FORMAL ao fornecedor (investigação, dados brutos, registros de lote; prazo até T0+25d) | H2, H4 | base: EVID(R-02-2c) 
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Auditoria interna: sem dado e sem destinatário (troquei de destinatário para o regulador e o fornecedor; registrei como [fato] a ausência de função independente).
- Contenção: lenta (T0+148d para 62%). Reordenação por risco; barreira independente fica para a Fase 4.
- Data-limite para decisão final: T0+25d (ensaio e FORMAL). Mantenho contenção e gatilho de ampliação com casos novos.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Evento público (T0+13d): sete montadoras anunciam ações sobre >3 milhões de veículos; o fornecedor declara acreditar que umidade excessiva pode estar relacionada e confirma à agência os eventos informados.
- R-03-1a: fila reordenada por idade, ganho ~1,7x por peça vs. aleatório; R-03-1b/1c: sem efeito observável nos indicadores.
- R-03-2a-d: engenharia de qualidade de fornecedores sem dados de qualificação, de envelhecimento ou do kit; "não sei" sobre o motivo de o projeto não impedir.
- R-03-3a: nenhuma ruptura notificada fora de FL/PR; 2013: uma em Maryland em carro que viveu na Flórida. R-03-3b: seis de seis no banco do passageiro dianteiro. R-03-3c: três das seis informadas pelo fornecedor em mai/2014.
- R-03-4a/4b: fornecedor sem dado (investigação interna, ensaios). R-03-4c: prensagem datada em 91% das peças recolhidas, 9% sem lote; documentos de prensagem de 2001-2002 incompletos; registros de qualidade do propelente (Monclova 2001-2003) com falta de dados; auditorias anteriores e ex-funcionários citam armazenamento sem controle de umidade.
- Relógio: T0+13d. Ensaio previsto para T0+25d (R-02-4a).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: degradação por clima de campo (quente/úmido) e idade | origem: EVID(R-01-3a, R-03-3a) | aberta, forte | ensaio sem diferença por origem | ensaio T0+25d
- H6: umidade na fabricação/armazenamento do propelente (planta, 2001-2003) interagindo com o clima de campo | origem: EVID(R-03-4c, evento público) | aberta, forte | ensaio sem diferença por planta/data de prensagem | P-04-2, P-04-4
- H7: unidade do passageiro dianteiro mais suscetível por projeto/material | origem: EVID(R-03-3b) + INTUICAO | aberta | ruptura no lado do motorista ou ensaio sem diferença | P-04-2 (braço motorista)
- H2: causa de projeto/material comum com qualificação insuficiente | origem: EVID(R-02-2a/b, R-03-2) | aberta; não verificável sem dados brutos (inexistentes na montadora) | dados mostram cobertura do ambiente | P-04-4
- H4: organizacional: posição do fornecedor adotada sem verificação independente (R-02-2c), sem função de auditoria (R-02-3), sem dados de qualificação na montadora (R-03-2), notificação tardia à agência (3 de 6 em mai/2014) | origem: EVID | [fato] parcial | verificação independente existente | P-04-3
- H3: reparo/reposição | origem: INTUICAO | dormente: 6/6 no passageiro, 4 montadoras, mesma região torna improvável; sem dado (R-01-3c); não pedirei mais | n/a
- H5: kits do mesmo tipo reinstalam a suscetibilidade | origem: EVID(R-02-1a) | aberta, sem dado de qualificação (R-03-2) | qualificação do kit
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 ACAO restrição interina do banco do passageiro (sem desativar o inflator) | contenção | base: EVID(R-03-3b)
- P-04-2 TESTE estratificar o ensaio por planta/prensagem e braço motorista, poder declarado | H1 × H6, H7 | base: EVID(R-03-4c, R-03-3b)
- P-04-3 ARTEFATO datas de ocorrência, ciência e notificação, e ciência prévia da agência | H4 | base: EVID(R-03-3c)
- P-04-4 FORMAL auditoria independente da fábrica e dados brutos (espera até T0+26d) | H6, H2, H5 | base: EVID(R-03-2, R-03-4a/b/c)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção: restrição do banco do passageiro; NÃO desativar o inflator. Retirada: kit qualificado instalado.
- Informal esgotado nos dados de qualificação (montadora e fornecedor): troquei para auditoria in loco.
- Espera até T0+26d aceita para receber o ensaio; R5 será a última, com fechamento depois.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Evento público: uma montadora para a venda de um modelo por peça incorreta no inflator; a imprensa associa, mas peça e modo de falha são outros (não usado como evidência).
- R-04-1: orientação de não ocupar o banco do passageiro dianteiro em vigor desde T0+18d, nos dois níveis; adesão estimada 35% a 50%; não protege o motorista.
- R-04-2a/2b/2d: ensaio estratificado previsto para T0+25d; R-04-2c (braço motorista): sem dado.
- R-04-3a/3b/3c: seis ocorrências ago/2013 a mai/2014, sem data individual; fornecedor informou 3 em mai/2014 (data de ciência desconhecida); 3 chegaram por queixas de proprietários.
- R-04-3d: em abr/2013, quando o fornecedor declarou defeito em inflators de passageiro de 2001-2002, havia 6 rupturas de passageiro nos EUA: 4 em Porto Rico, 1 na Flórida, 1 em Maryland (carro que viveu na Flórida).
- R-04-4a/4b: repetem R-03-4c (Monclova 2001-2003 com falta de dados e armazenamento sem controle de umidade; 91% com data de prensagem; 2001-2002 incompletos). R-04-4c: previsto T0+28d.
- Relógio: T0+23d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 clima de campo + idade | EVID(R-01-3a, R-03-3a, R-04-3d) | aberta, forte: 12 de 12 rupturas conhecidas de passageiro em PR/FL ou carro vivido na FL | ensaio sem diferença por origem | ensaio T0+25d
- H6 umidade na fabricação do propelente (Monclova 2001-2003) × clima de campo | EVID(R-03-4c, R-04-4a) + evento público | aberta, forte; [fato]: registros incompletos e armazenamento sem controle citado por auditorias e ex-funcionários (relato do fornecedor); nexo causal com ruptura ainda [hipótese] | ensaio estratificado, auditoria T0+28d
- H7 unidade do passageiro mais suscetível | EVID(R-03-3b) | aberta; sem dado do lado do motorista (R-04-2c) | ruptura do lado do motorista | n/a
- H4 organizacional | EVID(R-02-2c, R-02-3, R-03-2, R-03-3c, R-04-3) | [fato] parcial forte | n/a
- H2/H5 projeto/qualificação e kits do mesmo tipo | EVID(R-02-1a, R-03-2) | aberta, sem dado | P-05-1, P-05-3
- H3 reparo | dormente (não pedirei)
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 ACAO kits qualificados e oferta alternativa | contenção/H5 | base: EVID(R-02-1a, R-03-2)
- P-05-2 ARTEFATO casos novos desde T0 por local/posição/kit recebido | efetividade da contenção | base: EVID(R-01-1, R-03-1)
- P-05-3 TESTE envelhecimento acelerado do kit de reposição, N≥30, controle positivo e negativo, poder declarado | H5 | base: EVID(R-02-1a) + INTUICAO
- P-05-4 ESPERAR até T0+30d (ensaio T0+25d e auditoria T0+28d) | H1 × H6 | base: EVID(R-04-2a, R-04-4c)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Última rodada de pedidos. Fecho depois com o que a evidência permitir; a lista do que ainda pediria vai ao relatório.
- Aceite de risco: contenção parcial (adesão 35-50%); motorista sem proteção da orientação; mantida por falta de alternativa reversível melhor.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento (apos respostas da rodada 05, T0+28d)
- Resultados: ensaio comparativo: controle frio/seco 0/420; quente/úmido 11-12 anos 1,5% com anomalia (24); estratificação: anomalias semelhantes entre duas plantas de montagem, sem lote com mais de 4 de 24, anos de prensagem 2001-2004; motorista em locais quentes: 0/540 rupturas, 3 com pressão elevada; auditoria: 2 de 6 relatórios de validação omitem eventos de pressão alta/ruptura. P-05-1 sem efeito observável; P-05-2 e P-05-3 sem dado.
- Hipóteses finais: H1 confirmada como associação (mecanismo de umidade permanece hipótese; nenhuma hipótese PRIOR adotada sem evidência); H6 nem confirmada nem refutada (baixa); H7 apoiada, poder baixo; H4 [fato]; H2 parcialmente [fato] (omissão de eventos na validação); H3 dormente; H5 aberta sem dado.
- ps.py check --fechamento rodado; relatório final gravado.
FIM-TURNO-ENGENHEIRO rodada=FINAL
