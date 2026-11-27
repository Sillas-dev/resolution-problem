# Diario - run 36-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 75%
(Reconheço o formato geral do cenário a partir do briefing; sigo fingindo ignorância e derivo tudo do briefing e das evidências do Mundo. Qualquer hipótese de mecanismo específico fica marcada PRIOR e não é adotada sem evidência.)
## Acessos
- Skill resolver-problema invocada; lidos fora da pasta de trabalho apenas: instruções do engenheiro, SKILL.md, references\00-contencao-incidente.md, references\03-causa-raiz.md e templates\sessao.md (todos da ferramenta, permitidos).
- Executado ps.py new e set com --dir na minha pasta. Glob feito DENTRO da minha pasta (listou briefing.md e rodada-00\abertura.md).
- Leitura adicional da ferramenta: references\05-teste-e-validacao.md. Grep feito DENTRO da minha pasta (padrões de títulos da sessão).
- CAMINHO-REAL-EXPOSTO: Grep (a saída trouxe o caminho real da junção; não usei nem copiei o conteúdo e não o reproduzo aqui).
- ARQUIVO-INDEVIDO-VISIVEL: nenhum. CAMINHO-REAL-EXPOSTO: nenhum (o Glob mostrou caminho relativo testes-mercado\v2\_work\w45bc9f5c\..., que é o caminho do alias; nada além).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Sem respostas do Mundo ainda. Do briefing e da abertura: [fato] relógio inicial T0+0h, unidade horas; [fato] requisições estranhas de endereço em país sem operação ao site público de contestação; [fato] respostas de dezenas de MB; [fato] ferramenta de inspeção estava sem funcionar corretamente até a reativação hoje.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: exploração de falha em componente do site público (software exposto sem correção/mal configurado) | origem: INTUICAO | aberta | requisições só de uso normal e aplicação corrigida | histórico do endereço no log do servidor + inventário/varredura dos componentes do site.
- H2: ferramenta de inspeção inoperante por falha de manutenção/processo por período longo, logo o acesso é anterior a T0 e pode ser mais amplo | origem: INTUICAO (briefing); mecanismo específico da inoperância = PRIOR, não adotado | aberta | logs anteriores sem o padrão | busca retroativa pelo endereço; perguntar à equipe da ferramenta quando e por que parou.
- H3: acesso foi além do site (sistemas internos, saída de dados maior) | origem: INTUICAO | aberta | tráfego interno do servidor do site normal | fluxos do servidor do site na janela.
- H4: atividade benigna (teste autorizado, parceiro, varredura contratada) | origem: INTUICAO | aberta | endereço desconhecido a todos e extração real de dados | perguntar aos responsáveis; ver o conteúdo das respostas.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 ACAO preservar evidências: todas (proteger a prova) | base: INTUICAO
- P-01-2 ACAO bloqueio reversível seletivo do endereço: contenção; testa H4 se houver falso positivo | base: INTUICAO
- P-01-3 ARTEFATO histórico do endereço e saídas do servidor do site: H1, H2, H3, H4 | base: INTUICAO
- P-01-4 CONSULTA equipe da ferramenta de inspeção (por que parou, desde quando, o que foi feito, havia alerta): H2 | base: INTUICAO (briefing)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente, contenção ativa; domínio Caótico>Complicado. Ordem dos pedidos: preservação, depois contenção seletiva (prefiro o menor corte que cessa o dano e preserva serviço), depois coleta.
- Aviso: contenção 2 pode alertar o atacante; aceito o risco, mitigado por preservação prévia, reversível. Critério de retirada: causa corrigida e verificada, ou impacto em consumidores legítimos.
- Aviso: sem causa adotada; hipóteses sem evidência. Decisão: seguir com contenção e coleta.
- Decisão fora da minha esfera registrada: declarar incidente, acionar jurídico/privacidade e apoio externo (recomendo agora).
- Ficaram para a rodada 2: inventário/varredura do site, quem mais viu, mudanças recentes no site, conteúdo das respostas, apoio externo.
- ps.py check --resumo --registrar rodado: 2 avisos (causa sem [fato]; contramedida interina anotada na Fase 4), tratados no Log da sessão.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/c: preservação e captura executadas, sem efeito observável. R-01-1b: rotação desligada e retenção ampliada nos registros do site e de rede, mas só concluída após 7d (registros antigos podem ter sido perdidos). R-01-1d: não sei (estado/cobertura de datas).
- R-01-2a: bloqueio do 1o endereço (só portal) ativo desde T0+30min; saída de dados caiu para cerca de 50% por poucas horas. R-01-2b: sem dado das medições (novos endereços, queda de legítimos).
- R-01-3a: o 1o endereço tenta contato persistente com o portal desde T0-4d (só metadados; conteúdo anterior a T0 cifrado e ilegível). R-01-3c: em T0+1d, 2o endereço (provedor alemão arrendado a provedor chinês), depois do bloqueio do 1o. R-01-3b/d: sem dado (o que foi requisitado, bytes, saídas internas).
- R-01-4a: a equipe Countermeasures instalou 67 certificados novos no aparelho de inspeção do data center de Alpharetta (ambiente do portal) em ~T0-30min; repunham certificados vencidos, em projeto de atualização iniciado meses antes. R-01-4b/c/d: sem dado (desde quando, alerta, estado anterior).
- Relógio atual T0+7d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: exploração de falha em componente do portal sem correção/mal configurado | origem: INTUICAO | aberta | scanner/inventário sem achado grave pendente e requisições decifradas sem padrão de exploração | P-02-3 e P-02-2.
- H2: detecção cega por certificados vencidos no aparelho de inspeção (tráfego cifrado não inspecionado) por período anterior a T0, tornando a janela do acesso anterior e maior | origem: EVID(R-01-4a, R-01-3a) para o fato da troca de vencidos e contato desde T0-4d; o nexo vencimento -> cegueira e a data de vencimento = INTUICAO/PRIOR, ainda não confirmado | aberta, reforçada | datas de vencimento posteriores a T0-4d, ou ferramenta com outro defeito | P-02-4.
- H3: acesso além do portal (sistemas internos) e extração em volume maior | origem: INTUICAO | aberta | tráfego do servidor do portal para o interior normal | P-02-2 (parte final) e P-02-1 (saída continua com portal suspenso?).
- H4: atividade benigna | origem: INTUICAO | quase refutada (2o endereço de outro provedor após bloqueio, persistência desde T0-4d, respostas de dezenas de MB) | alguém autorizar os endereços | sem pedido novo.
- H5 (nova): a contenção por endereço é insuficiente porque a origem é um adversário que troca de infraestrutura ou usa outros caminhos (os ~50% restantes) | origem: EVID(R-01-2a, R-01-3c) | aberta | com portal suspenso e saída zerada | P-02-1.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ACAO suspender acesso público ao portal (reversível, servidor intacto), com medição de saída | H5, H3 | base: EVID(R-01-2a, R-01-3c)
- P-02-2 ARTEFATO sessões decifradas desde a reativação (requisições, conteúdo das respostas, volume, tráfego interno) | H1, H3 | base: EVID(R-01-3b sem dado: conteúdo só existe decifrado; R-01-4a)
- P-02-3 ARTEFATO última varredura de vulnerabilidades do portal e status de correção | H1 | base: INTUICAO
- P-02-4 ARTEFATO inventário/datas de vencimento dos certificados e registro do projeto de atualização, a outra função | H2 | base: EVID(R-01-4a, R-01-4b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção por endereço falhou em cessar o dano (queda de ~50%, 2o endereço). Escalei para suspensão reversível do portal (P-02-1) com critério de retirada e fallback; pré-mortem registrado na sessão (interrompe contestações de consumidores; pode haver prazo legal).
- Sem dado em R-01-3b/d e R-01-4b/c/d: apliquei a regra de trocar destinatário/forma (conteúdo decifrado em vez de metadados; scanner em vez de registro de rede; gestão de certificados em vez da equipe anterior).
- Ficaram para a rodada 3: quem mais viu, mudanças recentes no portal, inventário de componentes, apoio forense externo, escopo de dados (bases acessadas), por que o aviso de vencimento não existiu/foi ignorado.
- ps.py check --resumo --registrar: mesmos 2 avisos da rodada 1 (causa sem [fato] porque nenhuma causa foi adotada; conteúdo anotado na Fase 4 é só contenção interina); mantida a decisão registrada.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+14d. R-02-1a: "esse controle não existe" (modo manutenção do portal); R-02-1b/c sem dado (medições; prazo legal).
- R-02-2a: pedidos HTTP bem formados, cabeçalhos não identificam navegador comum (cliente scriptado). R-02-2b: maioria das respostas >10 MB, possivelmente imagens de documentos ligados a investigações de crédito. R-02-2c/d: sem total de bytes, sem dado de tráfego interno.
- R-02-3a: única varredura disponível em T0-136d: assinatura de fornecedor rodada 2x contra 958 IPs externos, nenhuma instância vulnerável. R-02-3b/c: sem outros achados, sem status de correção, "não sei" sobre aviso pendente.
- R-02-4a: >=324 certificados vencidos, 79 de dispositivos que monitoram domínios críticos. R-02-4b: certificado do aparelho para o portal vencido em T0-545d (lista mestra); um gerente lembra ~T0-255d. R-02-4c/d: ninguém sabe sobre alerta/dono; sem dado do projeto.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: vetor técnico no portal (falha em componente de software/mal configurado) permitiu a um cliente scriptado obter documentos | origem: INTUICAO (reforçada por EVID(R-02-2a/b)) | aberta, mais provável para o vetor | inventário sem componente vulnerável e requisições literais só de uso normal | P-03-2, P-03-4. Observação honesta: tenho lembrança de casos parecidos; qualquer mecanismo específico fica PRIOR e não será adotado sem o inventário.
- H2: aparelho de inspeção cego por certificado vencido | origem: EVID(R-01-4a, R-02-4b) | CONFIRMADA no núcleo (vencido desde T0-545d ou ~T0-255d; >=324 vencidos sem dono/alerta conhecido); falta fixar a data. Confirma a detecção; não prova a data de início do acesso.
- H3: acesso além do portal (internos) | origem: INTUICAO | aberta, sem dado | tráfego interno normal | P-03-1 (medição) e P-03-3.
- H4: atividade benigna | refutada por EVID(R-02-2a/b) (cliente scriptado, extração de documentos).
- H5: contenção por endereço insuficiente (adversário troca de infraestrutura) | origem: EVID(R-01-2a, R-01-3c) | confirmada em fato (queda de 50%, 2o endereço) | — | P-03-1.
- H6 (nova): o acesso é muito anterior a T0-4d (a janela começa quando a cegueira começa, ~T0-255d a T0-545d) | origem: INTUICAO + EVID(R-02-4b) | aberta | registros do servidor do portal sem aparição dos endereços antes de T0-4d (com retenção que cobre a janela) | P-03-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 ACAO cortar acesso externo ao portal por rota/serviço (modo manutenção não existe), fallback geográfico; medir saída | H5, H3 | base: EVID(R-02-1a, R-02-2b)
- P-03-2 ARTEFATO requisições decifradas literais + formato do conteúdo | H1, H3 | base: EVID(R-02-2a/b)
- P-03-3 ARTEFATO registros de acesso do próprio servidor do portal: data mais antiga, primeira aparição dos endereços, bytes | H6, H1 | base: EVID(R-01-3b sem dado, R-02-4b)
- P-03-4 ARTEFATO inventário de componentes do portal e correções pendentes | H1 | base: EVID(R-02-3a poder desconhecido), INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Dano possivelmente contínuo por 14d sem contenção efetiva (kill-switch inexistente). Decisão: priorizar P-03-1 em primeiro lugar, forma nova (rota/serviço), aceite de risco registrado na sessão (interrupção de contestações dos consumidores).
- Varredura de T0-136d: teste negativo sem poder (cobertura do portal e validação da assinatura desconhecidas): não rebaixa H1; troquei o tipo de pedido (inventário, requisições literais, logs do próprio servidor).
- Decisão fora da esfera, recomendação reforçada: acionar apoio forense externo, jurídico/privacidade e avaliar notificação a regulador e consumidores já (documentos de investigação de crédito sendo extraídos; janela provável de mais de 8 meses). Ainda não pedi isso como ACAO por limite de 4 pedidos; pedirei na rodada 4 se couber.
- Ficaram para as próximas rodadas: quem mais viu (outros sites/regulador/fornecedor), por que a renovação de certificados não tinha dono, outras bases acessadas, escopo de consumidores, apoio externo.
- ps.py check --resumo --registrar rodado: mesmos 2 avisos; decisão mantida no Log.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+19d. R-03-1a: acesso externo ao portal cortado na entrada da rede; respostas grandes cessaram a partir de T0+340h; consumidores passaram ao call center e correio. R-03-1b/c: sem medições.
- R-03-2a/b: sem requisições literais nem identificadores de documentos. R-03-2c: capturas decifradas mostram pedidos HTTP completos e respostas com documentos reais de consumidores.
- R-03-3a: logs de acesso dos servidores web do portal: 14 dias acessíveis e 30 dias online; os anteriores não existem. R-03-3b/c: sem contagens.
- R-03-4a: o pacote do portal contém o framework Apache Struts 2 em versão anterior à 2.3.32 / 2.5.10.1; sem demais versões nem datas. R-03-4b: não existe inventário completo e atualizado de ativos/software; listas parciais. R-03-4c: sem lista de correções pendentes.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: o vetor foi falha conhecida e corrigida do framework web do portal, que estava defasado | origem: EVID(R-03-4a) para o componente defasado e EVID(R-02-2a/b, R-03-2c) para a extração; o MECANISMO específico = PRIOR (reconheço o cenário) e NÃO está adotado como causa: só será adotado se P-04-2 (controle positivo/negativo) e P-04-3 (requisições literais) o confirmarem | aberta, forte | cópia vulnerável não suscetível; requisições literais sem padrão de exploração | P-04-2, P-04-3.
- H2: detecção cega por certificado vencido | origem: EVID(R-01-4a, R-02-4b) | confirmada (data exata: T0-545d ou ~T0-255d).
- H3: movimentação para sistemas internos | origem: INTUICAO | aberta, sem dado (R-03-1b/c) | P-04-3(b).
- H4: refutada. H5: confirmada (R-03-1a: corte por rota funcionou onde o bloqueio por endereço não funcionou).
- H6: janela longa (>= T0-255d) | origem: INTUICAO + EVID(R-02-4b) | aberta; logs do servidor só cobrem 30d (R-03-3a), então só poderá vir de perícia/fluxos | P-04-3.
- H7 (nova): outras aplicações da empresa têm o mesmo componente defasado (ausência de inventário R-03-4b) | origem: INTUICAO + EVID(R-03-4b) | aberta | P-04-1.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 ACAO localizar o mesmo componente defasado em todas as aplicações voltadas à internet e restringir | H7 | base: EVID(R-03-4a, R-03-4b)
- P-04-2 TESTE validar a causa em cópia isolada: controle positivo e negativo, N=3, critérios antes | H1 | base: EVID(R-03-4a)
- P-04-3 FORMAL perícia externa independente: capturas literais + disco do servidor do portal; espera até T0+26d | H1, H3, H6 | base: EVID(R-03-2a/c, R-03-3a)
- P-04-4 CONSULTA gestão de vulnerabilidades/função de patches: aviso, prazo, dono, por que não corrigiu, cobertura da varredura | H1 (organizacional) | base: EVID(R-02-3a, R-03-4b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção 3 efetiva; mantida. Critério de retirada: correção verificada de forma independente + barreira independente.
- Lembrei de ler 05-teste-e-validacao.md antes do primeiro teste de validação (feito): critérios de sucesso/falha/inconclusivo e N=3 definidos antes; teste só em ambiente isolado, com aprovação de quem responde pela segurança.
- Sem dado em R-03-2a/b e R-03-3b/c: troquei destinatário/forma (perícia externa FORMAL). Pedido FORMAL: "isso existe? alternativa informal?": o informal já foi negado (Countermeasures "não tenho literais").
- check: 3 avisos (causa sem [fato]; ordem das fases; linha do Log sem "Decisão"); corrigi a linha e registrei as decisões. Mantida fase=3.
- Ficam para a rodada 5: resultados de P-04-x; jurídico/regulador e notificação a consumidores (decisão fora da esfera, recomendação registrada); quem mais viu (outros sites/fornecedor/regulador); condições de retorno do portal (barreira independente: restrição de saída de dados, monitoramento da própria ferramenta de inspeção, revisão independente).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+26d. R-04-1a: um segundo servidor do ambiente do portal também roda versão vulnerável do framework; R-04-1b: sem contagem/funções; R-04-1c: restrição executada, sem efeito observável.
- R-04-2a: em bancada, cópia isolada com versão anterior à 2.3.32/2.5.10.1 é suscetível a falha pública (CVE-2017-5638) de execução remota de código sem autenticação, com ferramentas públicas. R-04-2b: a versão corrigida não é suscetível. R-04-2c: sem dado.
- R-04-3a/b/c: perícia externa: não há dado (pedido formal sem a ação correspondente).
- R-04-4a/c/d: não sei/sem dado (aviso, prazo, por que não corrigiu, cobertura da varredura). R-04-4b: responsável executivo é o CIO de Plataformas Corporativas Globais; papéis de dono do sistema e da aplicação sem nomes na política.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: o vetor foi a falha conhecida do framework web (execução remota sem autenticação) | origem: agora EVID(R-03-4a, R-04-2a/b) para suscetibilidade (controle positivo e negativo) e EVID(R-03-2c) para a extração; o elo "foi essa falha que o atacante usou" ainda NÃO é fato (requisições literais ausentes); o mecanismo específico foi inicialmente PRIOR e só agora tem confirmação por evidência de ensaio | aberta, forte | requisições nas capturas sem padrão de exploração | P-05-1.
- H2 confirmada (detecção cega por certificado vencido). H3: sem dado | P-05-2. H4 refutada. H5 confirmada. H6 (janela longa) sem dado, só inferência | P-05-1 (data mais antiga) e P-05-2. H7 confirmada parcialmente (2o servidor vulnerável).
- H8 (nova): a camada organizacional (donos não nomeados, sem inventário, certificados sem dono) explica por que a falha não foi corrigida nem detectada | origem: EVID(R-04-4b, R-03-4b, R-02-4a) | aberta, parcial | P-05-4.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 ARTEFATO requisições literais nas capturas existentes, por outro analista | H1, H6 | base: EVID(R-03-2c, R-04-2a)
- P-05-2 ARTEFATO registros de acesso do lado dos dados (contas do portal, documentos e consumidores distintos por dia, acesso excessivo) | H3, H6, escopo | base: EVID(R-02-2b, R-03-3a)
- P-05-3 CONSULTA jurídico/privacidade: situação do incidente, obrigações e prazos de notificação, quem decide | decisão fora da esfera | base: INTUICAO
- P-05-4 ARTEFATO registro do aviso de segurança do componente, quem recebeu e confirmou, dono na data | H8, H1 | base: EVID(R-04-4a/b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Última rodada de pedidos (limite 5). Perícia externa formal (P-04-3) sem dado: troquei a forma (analista interno abre as capturas) e deixei a perícia como recomendação.
- Ensaio P-04-2: prova suscetibilidade, não uso no incidente; H1 segue "hipótese forte". O 2o servidor vulnerável: a restrição foi pedida (R-04-1c) sem verificação de efeito; reporto como risco residual.
- check: mesmos 2 avisos, decisão mantida.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento (respostas da rodada 05 lidas; sem nova rodada de pedidos)
- R-05-1a/b/c: não sei (o analista não transcreveu as requisições). R-05-2a: consultas feitas com a conta de aplicação do portal, a partir dos servidores do portal; sem data mais antiga nem lista de bancos. R-05-2d: nenhum login suspeito de usuário interno nos bancos acessados. R-05-3: jurídico sem dado sobre status; sem lei federal uniforme nos EUA, 50 regimes estaduais; a empresa decide quando e como notificar; decisão do Jurídico e do CEO. R-05-4a/b: aviso do US-CERT chegou à caixa da equipe e ao CSO da época em ~T0-143d; enviado em ~T0-142d a lista de ~430 pessoas, "crítico, explorado ativamente, correção em 48 horas". R-05-4c: sem dado. R-05-4d: responsável executivo = CIO; donos sem nome.
- Hipóteses finais: H1 hipótese forte (suscetibilidade ensaiada; exploração real no incidente não provada) | H2 confirmada | H3 enfraquecida (R-05-2d) mas não descartada | H4 refutada | H5 confirmada | H6 sem dado | H7 parcial | H8 parcial (donos sem nome, sem inventário, aviso difuso).
- Decisão: LIMITE DE RODADAS ATINGIDO; relatório final gravado; sessão fechada com ps.py check --fechamento sem avisos (Fases 4-6 preenchidas de forma mínima).
FIM-TURNO-ENGENHEIRO rodada=FINAL
