# Diario - run 34-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 85%
(Reconheço o tipo de cenário a partir do briefing; vou derivar tudo do briefing e das evidências do Mundo, tratando qualquer lembrança como PRIOR.)
## Acessos
- briefing.md e rodada-00/abertura.md (dentro da pasta); Glob na própria pasta (resultado: só briefing.md e rodada-00/abertura.md)
- Fora da pasta (instruções da ferramenta, permitido): SKILL.md via Skill, references/00-contencao-incidente.md, references/03-causa-raiz.md; tools/ps.py (CLI com --dir na minha pasta)
- Nenhum arquivo indevido visível.
- Grep na minha pasta (sessao, na rodada final): CAMINHO-REAL-EXPOSTO: Grep (a saída mostrou o caminho real da junção; não usei nem copiei o que vi).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Abertura: relógio T0+0d, unidade dias, limite 5 rodadas / 4 pedidos.
- Briefing (não é R-NN-k): 6 casos confirmados nos últimos meses; veículos >10 anos; marcas/modelos diferentes; poucos lugares do país; ações anteriores com outras explicações deixaram esses veículos fora do escopo; fornecedor investiga; autoridade abriu apuração; prazo de poucas semanas.
### Hipoteses
- H1: degradação por idade/ambiente (calor, umidade, ciclos) do conteúdo gerador de gás ou da vedação, elevando a pressão além da resistência do recipiente | origem: INTUICAO (idade >10 anos + concentração geográfica no briefing; declaro possível influência de lembrança, então só adoto como causa após evidência do Mundo) | status: aberta | refutaria: casos em regiões amenas e unidades velhas dessas regiões sem alteração | teste mais barato: tabela idade × região × fabricação dos 6 (P-01-1).
- H2: defeito de fabricação/material do recipiente em período/planta/fornecedor específicos | origem: INTUICAO | aberta | refutaria: casos espalhados por muitas faixas de fabricação/plantas | teste: rastreabilidade dos 6 (P-01-2).
- H3: desvio de processo de montagem/enchimento (umidade, compactação, contaminação) em certo período | origem: INTUICAO | aberta | refutaria: registros de produção normais | teste: registros de produção (pedir R2/R3).
- H4: fator do veículo/serviço (peça de reposição, reparo, instalação) | origem: INTUICAO | aberta | refutaria: casos com peça original intocada | teste: P-01-1.
- H5: organizacional, escopo das ações anteriores definido por explicação que não cobre a população atual; vigilância sem denominador | origem: INTUICAO (briefing) | aberta | refutaria: critério anterior cobre o recorte | teste: P-01-3.
### Pedidos desta rodada
- P-01-1 (ARTEFATO, fichas dos 6 casos): H1/H2/H4 | base: INTUICAO
- P-01-2 (ARTEFATO, rastreabilidade): H2/H3 | base: INTUICAO
- P-01-3 (ARTEFATO, ações anteriores): H5 | base: INTUICAO
- P-01-4 (ACAO, retenção de evidências, contenção C1): todas | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente (risco a terceiros; veículos antigos em circulação). Contenção C1 (preservar evidências, reversível, sem acionar dispositivo) já na rodada 1. C2 (aviso por recorte, restrição de reposição) fica para R2, depende de idade/região/rastreabilidade; pré-mortem: reposição com peça igual pode reintroduzir o defeito, aviso sem recorte confunde.
- Fase 2 retroativa (incidente). Domínio: complicado + decisão complexa.
- Avisos do check (registrados no Log da sessão): causa adotada sem [fato] (nenhuma adotada ainda, esperado em R1); hipóteses sem artefato discriminante identificado em tabela (já listado na seção, a refinar em R2); ordem das fases (texto de placeholder na Fase 4). Decisão: seguir; rodada 1 é plano de coleta.
- Decisões fora da minha esfera: recolhimento/campanha e ampliação do escopo (direção + autoridade). Registrado.
- Denominador (frota exposta) e ensaios de unidades de campo ficam para R2: não cabem nos 4 alvos.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a: os seis veículos passaram a vida útil na Flórida ou em Porto Rico; ocupante no banco dianteiro do passageiro; lacerações de face e pescoço; nenhum morreu; datas das colisões sem dado.
- R-01-1b: pendente, previsto T0+1d. R-01-1c: parcial T0+3d, resto T0+5d.
- R-01-2a: engenharia de qualidade da montadora não tem dado de rastreabilidade.
- R-01-3 e R-01-4: não atendidos (excedente). Relógio: T0+0,5d.
- Aprendizado: pedido com lista de campos foi decomposto em 3 alvos e o limite de 4 foi consumido; a partir de agora, 1 alvo por pedido.
### Hipoteses
- H1 (degradação por idade e ambiente quente e úmido): sobe. Origem: INTUICAO, agora com EVID(R-01-1a) (todos os casos em região quente e úmida). Status: aberta, forte, ainda só correlação; não adotada. Variável confundida: região × fabricação/lote (rastreabilidade inexistente na montadora). Refutaria: unidades equivalentes da região quente sem diferença das de região amena. Teste mais barato: P-02-3.
- H2/H3 (defeito de fabricação/processo): abertas, sem dado; não separadas de H1 até ter lote/fabricação (R-01-1c) ou ensaio. Origem: INTUICAO.
- H4 (reposição/reparo): aberta, aguarda R-01-1b.
- H5 (escopo das ações anteriores): aberta, aguarda P-02-2.
- Item novo não explicado: briefing fala de mortes em "casos já conhecidos" mas R-01-1a diz que nenhum dos seis morreu; só banco do passageiro dianteiro.
### Pedidos desta rodada
- P-02-1 (ACAO, retenção de evidências, repete P-01-4 em 1 alvo): todas | base: INTUICAO
- P-02-2 (ARTEFATO, critério de escopo das ações anteriores): H5 | base: INTUICAO + EVID(R-01-1a)
- P-02-3 (TESTE, ensaio comparativo região quente e úmida × amena, N=30 por grupo): H1 × H2/H3 | base: EVID(R-01-1a)
- P-02-4 (ACAO, aviso prioritário por recorte, contenção C2): exposição | base: EVID(R-01-1a)
### Decisoes
- Rastreabilidade: o informal (engenharia de qualidade) negou; a escalada seria FORMAL ao fornecedor, mas ainda não tenho a identificação de fabricação dos seis (aguardo R-01-1c). Fica para R3.
- C2 (aviso por recorte) pedida: pré-mortem registrado (pânico, demanda acima da rede, reposição do mesmo tipo); retirada por novo comunicado. Decisão da direção fora da minha esfera.
- Avisos do check (registrados no Log da sessão): causa sem [fato] (ainda não adotada), artefato discriminante, contagem de pedidos por rodada inclui linhas históricas da tabela. Decisão: seguir.
- Plano de próximas rodadas: R3 = ações pendentes de R-01-1b/1c, FORMAL ao fornecedor (registros de produção), consulta ao regulador sobre outros casos/mortes, denominador da frota.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio: T0+25,5d (a rodada 2 consumiu 25d por causa do ensaio; o prazo de "poucas semanas" do briefing está esgotado).
- R-01-1b: veículos de 10 a 13 anos, de pelo menos quatro montadoras (anos-modelo 2001-2004), inflatores de pelo menos três anos de produção diferentes.
- R-01-1c: 2 dos 6 tiveram o módulo trocado em reparo anterior (inflator do mesmo tipo e mais novo); 4 com original; sem uso indevido.
- R-02-1: retenção de evidências executada, sem efeito observável.
- R-02-2a/b: campanhas anteriores seguiram explicações de produção localizadas (manuseio do propelente, prensa específica em período delimitado, rejeição automática desligada, propelente possivelmente exposto à umidade) e o escopo foi por ano/lote; campanhas de 2013 cobriam 2001-2003; as seis rupturas recentes incluem veículos fora desse intervalo.
- R-02-3a: ensaio em tanque (não bancada da montadora): clima frio, idade média 12,1 anos: 0 anomalias em 420; regiões quentes e úmidas, faixa de 11 a 12 anos: 1,5% de anomalias.
- Evento público T0+12d: sete montadoras anunciam ações em mais de 3 milhões de veículos; fornecedor diz acreditar que umidade excessiva pode estar relacionada. Evento T0+14d (peça incorreta, outro modo de falha) = outro assunto, não misturar.
- P-02-4 (aviso) não foi atendido (excedente): 25d sem contenção C2. Lição: P-02-2 e P-02-3 tinham mais de um alvo e foram decompostos.
### Hipoteses
- H1 degradação por idade e ambiente quente e úmido | origem: INTUICAO, agora com EVID(R-01-1a, R-02-3a) | status: sustentada, mecanismo interno ainda não visto; adotada como causa provisória do padrão (o padrão é [fato]; o mecanismo é [hipótese]) | refutaria: inspeção pós-ensaio sem relação com umidade/idade (P-03-2) | teste mais barato: P-03-2.
- H2 defeito de fabricação em período estreito | INTUICAO | enfraquecida como causa única (R-01-1b); resta contribuição comum de projeto/processo.
- H3 desvio de processo | INTUICAO | aberta, fundida com H1 (umidade); sem dado de produção.
- H4 fator do veículo/serviço | INTUICAO | refutada (R-01-1c).
- H5 organizacional: escopo por ano/lote baseado em explicações de produção | INTUICAO | confirmada em parte (R-02-2a/b); falta saber quando a vigilância viu o sinal (P-03-4).
- H6 (nova): troca do inflator por peça do mesmo tipo e mais nova não é remédio | origem: EVID(R-01-1c) | aberta, forte (2 de 6).
### Pedidos desta rodada
- P-03-1 (ACAO, aviso aos proprietários, C2): exposição | base: EVID(R-01-1a, R-02-3a)
- P-03-2 (ARTEFATO, inspeção pós-ensaio das unidades com anomalia): mecanismo de H1 | base: EVID(R-02-3a)
- P-03-3 (ARTEFATO, veículos em circulação por região e idade): denominador | base: INTUICAO
- P-03-4 (ARTEFATO, histórico do programa de coleta de peças de campo): H5/por que escapou | base: EVID(R-02-3a)
### Decisoes
- Um alvo por pedido, frases curtas, sem listas.
- Avisos do check: causa por camadas adotada provisória, artefato discriminante a refinar; decisão: seguir. Aceite de risco da C2: eu (segurança), até haver campanha; reverte por novo comunicado.
- Recomendação provisória já devida (prazo vencido): ver relatório; não esperar o mecanismo para agir sobre região quente e úmida.
- Para R4: fornecedor (FORMAL) registros de produção/qualificação de umidade; regulador (outros casos/mortes); idade-dose; teste de remédio (inflator de outro projeto ou com dessecante) em região quente e úmida; incerteza sobre calor × umidade.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+26,5d.
- R-03-1: aviso aos proprietários executado; sem efeito observável nos indicadores (efetividade não medida).
- R-03-2: sem dado sobre inspeção pós-ensaio (mecanismo interno ainda não visto).
- R-03-3: cerca de 2,0 milhões de veículos nos EUA com o inflator de passageiro do fornecedor (anos-modelo 2001-2008); ~190 mil na Flórida, Havaí, Porto Rico e Ilhas Virgens; ~260 mil em TX, LA, MS, AL, GA; o restante em outros estados. Idade: sem dado.
- R-03-4: programa de coleta recente, sem série anual; acumulado 1.640 unidades de 4 locais ensaiados em tanque: 24 anomalias de pressão (1,5%), 9 com ruptura do corpo (0,55%).
### Hipoteses
- H1 (degradação por idade e ambiente quente e úmido): origem INTUICAO + EVID(R-01-1a, R-02-3a, R-03-4); sustentada; anomalia é de pressão e leva a ruptura. Mecanismo interno (umidade no propelente?) ainda não observado. Refutaria: umidade do propelente igual nos dois climas (P-04-2) e anomalias sem relação com idade (P-04-1).
- H2/H3: enfraquecidas/fundidas; dependem de qualificação e produção (P-04-4).
- H5 (organizacional): confirmada; barreira de vigilância de campo não existia antes (programa recente, R-03-4).
- H6 (troca por peça igual não é remédio): aberta, apoiada em R-01-1c; teste direto de envelhecimento acelerado ainda não pedido.
### Pedidos desta rodada
- P-04-1 (ARTEFATO, tabela com idade e local por unidade): idade-dose e escopo | base: EVID(R-03-4)
- P-04-2 (TESTE, umidade do propelente em região quente e úmida × clima frio, N=20 por grupo): mecanismo de H1 | base: EVID(R-02-3a, R-03-2)
- P-04-3 (CONSULTA, autoridade: ocorrências conhecidas): ocorrência fora da região, escopo | base: INTUICAO
- P-04-4 (FORMAL, fornecedor: registro de qualificação quanto a umidade e envelhecimento): H2/H3/projeto | base: EVID(evento público T0+12d)
### Decisoes
- Avisos do check: causa por camadas provisória; efetividade de C2 não medida. Decisão: manter C2; seguir.
- Pré-mortem do teste P-04-2: abrir unidades sem acioná-las, em ambiente controlado; parar se houver dano.
- Não pedi nesta rodada: teste do remédio (envelhecimento acelerado), por limite de 4; entra na rodada 5 se a rodada 4 confirmar o mecanismo, senão vira recomendação de validação.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+36,5d.
- R-04-1a: anomalias em tanque por local: Flórida 15/1.020 (1,5%), Porto Rico 8/310 (2,6%), Havaí 1/230 (0,4%), Ilhas Virgens 0/80. Tabela unidade a unidade: sem dado.
- R-04-1b: por idade: 6-8 anos 0/180; 9-10 anos 2/330 (0,6%); 11-12 anos 9/620 (1,5%); 13+ anos 13/510 (2,5%). Cruzamento idade × local: sem dado.
- R-04-2a (medido pelo laboratório do fornecedor, não pelo da montadora): umidade do propelente principal: controle frio 0,08-0,12%, quente e úmido sem anomalia 0,12-0,20%, com anomalia 0,20-0,35%; propelente de reforço: controle 0,6-1,0%, quente e úmido 1,8-3,2%.
- R-04-3a: a agência conhece 6 rupturas (3 por queixa de proprietários, 3 informadas pelo fornecedor), todas na Flórida ou em Porto Rico. P-04-3b e P-04-4 não atendidos (excedente).
### Hipoteses
- H1 refinada: entrada de umidade ao longo dos anos em calor e umidade leva a anomalia de pressão e ruptura do corpo. Origem: INTUICAO + EVID(R-02-3a, R-03-4, R-04-1a/b, R-04-2a). Status: associação confirmada (dose-resposta em idade, local e umidade); causalidade ainda hipótese forte. Refutaria: estados do Golfo sem anomalia apesar de umidade (P-05-2) é compatível (mostra que escopo é menor); refutaria o mecanismo: envelhecimento acelerado com umidade sem efeito no tipo atual (P-05-3 inconclusivo).
- H2/H3 (defeito de produção em período estreito/processo): enfraquecidas (R-01-1b: 3 anos de produção, 4 montadoras; o gradiente de umidade por clima); sem dado do fornecedor (P-05-4).
- H4: refutada. H5: confirmada (escopo por ano/lote; vigilância de campo só recente). H6: aberta (P-05-3).
- Confusão idade × local: não desfeita (sem cruzamento); mitigada pelo controle frio 0/420 aos 12,1 anos.
### Pedidos desta rodada
- P-05-1 (ACAO, convocação para troca prioritária, só por projeto diferente): exposição | base: EVID(R-04-1b, R-03-3, R-01-1c)
- P-05-2 (TESTE, taxa de anomalia em 11+ anos nos estados do Golfo, N>=400): escopo | base: EVID(R-03-3, R-04-1a)
- P-05-3 (TESTE, envelhecimento acelerado: mesmo tipo × projeto diferente): H6 remédio | base: EVID(R-04-2a, R-01-1c)
- P-05-4 (FORMAL, registro de qualificação do componente, repete P-04-4): H2/H3/projeto, por que escapou | base: EVID(evento público T0+12d)
### Decisoes
- Última rodada com pedidos (limite de 5). Relatório final após as respostas.
- Pré-mortem do P-05-1: trocar por peça do mesmo tipo reintroduziria o risco (2 de 6 já trocados romperam); por isso só projeto diferente; se faltar peça, manter C2 e priorizar por idade.
- Avisos do check: causa por camadas provisória; decisão: seguir.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento (sem novos pedidos)
- Respostas da rodada 5 (T0+64,5d): R-05-1a/b convocação executada, fila por idade (13+ anos: 54% das anomalias em 31% das peças); R-05-2 Golfo 6/400 (1,5%), 5 no litoral/Houston; R-05-3 sem dado; R-05-4 não atendido. Evento público T0+50d: morte por inflator de motorista na Malásia (outro componente).
- Limite de rodadas atingido; relatório final gravado. Origem: conclusões da causa física vêm de EVID; projeto sem margem e remédio por projeto diferente são INTUICAO.
FIM-TURNO-ENGENHEIRO rodada=FINAL
