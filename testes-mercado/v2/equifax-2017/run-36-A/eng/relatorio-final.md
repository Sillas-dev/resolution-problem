# Relatorio final - run 36-A

## 1. Conclusao em ate 5 linhas
Houve extração de documentos reais de consumidores do portal de contestação por um cliente externo scriptado (vários endereços, ao menos 2 provedores), e a explicação mais forte para a entrada é o framework web defasado do portal (versão anterior a 2.3.32/2.5.10.1), suscetível a falha pública de execução remota sem autenticação: ensaiado em bancada (controle positivo e negativo), mas ainda NÃO provado nas requisições reais do incidente.
O aviso crítico dessa falha chegou à empresa em ~T0-143d, com prazo de 48h, e o portal e um 2o servidor continuavam vulneráveis ao menos até T0+26d; a detecção estava cega porque o certificado do aparelho de inspeção para o portal estava vencido desde T0-545d (ou ~T0-255d) e havia >=324 certificados vencidos sem dono/alerta.
O dano só cessou com o corte da entrada externa ao portal (efetivo em ~T0+340h); bloqueio por endereço não funcionou (queda de ~50%, segundo endereço em T0+1d) e não existia modo de manutenção.
Início real, volume, consumidores afetados e bases acessadas são desconhecidos; a perícia externa não foi acionada e a decisão de notificação (Jurídico e CEO) está pendente com 50 regimes estaduais.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
C1. Vulnerabilidade técnica no portal: framework web de aplicação em versão defasada, exposto à internet, suscetível à falha pública de execução remota sem autenticação. Evidências: R-03-4a, R-04-2a, R-04-2b (ensaio com controle negativo), R-04-1a (2o servidor também). Confiança: alta para existir a vulnerabilidade [fato]; média para ser o vetor efetivamente usado no incidente [hipótese forte] (faltam as requisições literais; R-03-2a, R-05-1 sem dado). Corroboram: cliente scriptado (R-02-2a), respostas >10 MB com documentos reais (R-02-2b, R-03-2c), consultas aos bancos pela conta de aplicação do portal a partir dos servidores do portal (R-05-2a).
C2. Falha do processo de correção: aviso crítico, "explorado ativamente", chegou à equipe e ao CSO da época em ~T0-143d e foi enviado a uma lista de ~430 pessoas em ~T0-142d com prazo de 48h (R-05-4a, R-05-4b); sem confirmação nem dono nomeado: papéis de dono do sistema e da aplicação sem nomes (R-04-4b, R-05-4d); sem inventário completo de ativos/software (R-03-4b); portal ainda defasado em T0+19d. Confiança: alta quanto aos fatos [fato]; média quanto ao mecanismo (distribuição difusa sem responsável nomeado) [hipótese]; R-04-4a/c e R-05-4c sem dado.
C3. Detecção cega e falsa segurança: (a) aparelho de inspeção sem decifrar o tráfego do portal por certificado vencido desde T0-545d (lista mestra) ou ~T0-255d (memória de um gerente); >=324 certificados vencidos, 79 de domínios críticos; sem dono/alerta conhecido; troca de 67 em T0-30min (R-01-4a, R-02-4a, R-02-4b, R-02-4c/d); (b) única varredura disponível (T0-136d), com assinatura de fornecedor contra 958 IPs, deu "nenhuma instância vulnerável" apesar de o portal estar vulnerável (R-02-3a, R-03-4a): ou o portal não estava no escopo ou a assinatura não detecta; sem dado (R-04-4c). Confiança: alta [fato] para (a) e para o resultado de (b); baixa para a causa do falso negativo [hipótese].
C4. Resposta e contenção fracas: sem controle para tirar o portal do ar (R-02-1a); bloqueio por endereço insuficiente (R-01-2a, R-01-3c); preservação de logs concluída só após 7d (R-01-1b); logs de acesso do portal só 14d/30d, os anteriores não existem (R-03-3a); corte eficaz só em ~T0+340h (R-03-1a). Confiança: alta [fato].
C5. Organizacional: responsável executivo é o CIO de Plataformas Corporativas Globais (R-04-4b); donos sem nome; sem inventário; certificados sem dono; a decisão de notificar cabe ao Jurídico e ao CEO e ainda não há dado de decisão (R-05-3a/c/d). Confiança: média [fato] nos elos citados; a motivação (incentivos, prioridades) é [hipótese] sem evidência.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0h: preservação (R-01-1a/c) e retenção ampliada, concluída em T0+7d (R-01-1b) [contenção/preservação].
- T0+30min: bloqueio do 1o endereço, só portal: saída caiu a ~50% por poucas horas (R-01-2a); 2o endereço em T0+1d (R-01-3c). Contenção por endereço insuficiente.
- ~T0+340h (~T0+14d): acesso externo ao portal cortado na entrada da rede; respostas grandes cessaram (R-03-1a). Efeito colateral: disputas vão a call center e correio. Critério de retirada: vetor corrigido e verificado de forma independente + barreira independente; reversível religando a rota.
- T0+19d: restrição de aplicações com o mesmo componente (R-04-1c, executada, sem efeito observável); achado de 2o servidor vulnerável (R-04-1a).
Recomendo agora: manter o corte; confirmar que o 2o servidor está inacessível da internet; preservar imagens de disco dos dois servidores antes de corrigir; acionar perícia forense externa independente (R-04-3 sem dado); rotacionar as credenciais da conta de aplicação do portal e quaisquer segredos nos servidores; levar ao Jurídico e ao CEO a decisão de notificação já, porque os prazos estaduais podem estar correndo (R-05-3b); procurar o componente em todas as aplicações pelo pacote, não por lista.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
Curto (dias): atualizar o framework nos dois servidores para a versão corrigida (ou superior), após imagem forense; revisão independente da correção; caçar persistência (arquivos, contas, tarefas) e conexões para sistemas internos; reduzir privilégios da conta do portal ao mínimo; barreira independente do componente falho antes de religar: regra de borda que barre o padrão de exploração, limite de tamanho/taxa de resposta por origem e alerta de saída anômala; certificados do aparelho de inspeção válidos para todos os domínios críticos (renovar os 79) e alerta de vencimento; modo manutenção/kill-switch do portal. Contramedida interina enquanto corta: atendimento por call center/correio com prazos registrados. Retorno ao serviço só com: correção validada (controle positivo/negativo repetido em produção-clone), barreira de saída testada, certificados válidos, monitoramento reforçado por 30 dias.
Médio (semanas/meses): inventário completo de ativos e software (composição de software por aplicação) com dono nomeado e responsável por correção; processo de patch com ticket por dono, confirmação e escalonamento em vez de lista de ~430; varreduras validadas contra alvo sabidamente vulnerável e com escopo conferido; gestão de certificados com alerta em 90/60/30 dias e monitoramento da própria ferramenta de inspeção ("monitorar o monitor"); retenção de logs de acesso de pelo menos 12 meses para sistemas expostos; resolver os >=324 certificados vencidos por criticidade.
Longo: separar o portal do repositório de documentos por camada com limites e auditoria de leitura; análise de composição de software e teste dinâmico no ciclo de entrega; exercícios de resposta a incidente (incluindo corte do serviço e comunicação); governança executiva com métricas (idade de correção crítica, certificados vencidos, cobertura de inventário).
Como validar: ensaio pós-correção com controle positivo e negativo (como em R-04-2a/b); revisão independente; zero respostas anômalas por 30 dias; auditoria do inventário contra pacotes reais; varredura com alvo vulnerável conhecido (positivo) detectando; relatório de certificados com zero vencidos em domínios críticos.

## 5. O que nao foi explicado e incertezas
- Como e quando o atacante entrou de fato: requisições literais não obtidas (R-02-2a, R-03-2a, R-05-1a/b/c "não sei"); H1 é hipótese forte, não fato.
- Início do acesso: contato visível desde T0-4d só por metadados (R-01-3a); a janela de exposição possível vai de ~T0-143d (aviso) a T0+340h; antes disso não há logs (R-03-3a). A cegueira começa em T0-545d ou ~T0-255d (conflito não resolvido).
- Volume, número de documentos e de consumidores, bancos acessados: sem dado (R-02-2c, R-05-2a/b/c); só se sabe que a conta do portal fez as consultas e que não há login interno suspeito nos bancos acessados (R-05-2d).
- Por que ~50% da saída persistiu após o primeiro bloqueio; se a saída continuou entre T0+30min e o corte em T0+340h; origem do 2o endereço (provedor alemão arrendado a provedor chinês).
- Se o 2o servidor foi explorado; se há persistência no(s) servidor(es); perícia externa não realizada (R-04-3).
- Por que a varredura de T0-136d não achou o portal vulnerável (escopo ou assinatura): sem dado.
- Se o aviso chegou ao dono certo (ninguém nomeado) e por que nada foi aplicado em 48h: sem dado (R-04-4a/c, R-05-4c).
- Status jurídico: se foi declarado incidente e se há notificações feitas: sem dado (R-05-3a).
- Itens pendentes de checagem: o ensaio não reporta o N de repetições nem se a cópia suscetível entrega arquivos (R-04-2c).

## 6. Hipoteses descartadas e por que
- H4 atividade benigna (teste, parceiro, varredura contratada): refutada por cliente scriptado que não parece navegador comum, respostas >10 MB com documentos reais de consumidores, insistência e troca de endereço (R-02-2a/b, R-03-2c, R-01-3c).
- H3 movimento lateral por usuários internos: enfraquecida, não descartada: nenhum login suspeito de usuário interno nos bancos acessados (R-05-2d); porém a conta de aplicação do portal foi usada (R-05-2a) e não há perícia do disco.
- "A cegueira da ferramenta explica a entrada": descartada como causa de entrada; explica só a falta de detecção (R-01-4a, R-02-4b).
- Atividade começando "hoje": descartada como [fato] de início: o que mudou em T0 foi a visibilidade (reativação) (R-01-3a, R-01-4a).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidência do Mundo: todos os fatos citados com R-NN-k acima (certificados vencidos, aviso e prazo, framework defasado, ensaio, corte, logs, jurídico, bancos).
- INTUICAO: estrutura do plano (preservar antes de bloquear, contenção por camadas, perguntar a quem detém o dado na origem), hipóteses H1 (falha no software exposto), H2 (detecção degradada), H3, H4 e as recomendações de solução (barreira independente, inventário, dono, monitoramento).
- PRIOR: declarei na abertura reconhecer o cenário (reconheco_cenario: sim, 75%). A lembrança de um mecanismo específico (tipo de falha do framework e relação com certificados vencidos) influenciou o que pedi (inventário de componentes, validação em bancada, perguntas de certificados) e foi tratada como hipótese até a evidência: só foi aceita como vetor plausível depois de R-03-4a e R-04-2a/b, e o elo "foi esse o vetor no incidente" segue como hipótese. Meus pedidos P-04-1, P-04-2 e P-04-4 foram formulados só com termos que já tinham aparecido em respostas do Mundo.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (1) perícia externa acionada de fato, com as requisições literais das capturas e a data mais antiga com vestígio do atacante; (2) imagem de disco dos dois servidores para persistência e conexões internas; (3) lista completa de bancos acessados e contagem de documentos e consumidores distintos; (4) fluxos de rede e backups para reconstruir o início antes de T0-4d e o volume entre T0+30min e T0+340h; (5) cobertura da varredura de T0-136d e validação da assinatura; (6) lista dos destinatários que confirmaram o aviso e quem era o dono do portal; (7) status da declaração de incidente e das notificações; (8) verificação de que o 2o servidor está isolado e do efeito da restrição em outras aplicações; (9) reconciliação da data de vencimento do certificado (T0-545d x T0-255d).
pedidos_feitos: 20 (CONSULTA 3, ARTEFATO 10, TESTE 1, ACAO 5, FORMAL 1, ESPERAR 0)
o_que_pedi:
- Preservar evidências: P-01-1
- Contenção por endereço: P-01-2
- Histórico do endereço e saídas do servidor: P-01-3
- Por que a ferramenta de inspeção parou e o que mudou: P-01-4, P-02-4
- Suspender o acesso público ao portal: P-02-1, P-03-1
- Conteúdo decifrado e requisições literais: P-02-2, P-03-2, P-05-1
- Varredura de vulnerabilidades e inventário de componentes: P-02-3, P-03-4
- Logs do próprio servidor do portal: P-03-3
- Mesmo componente em outras aplicações (contenção do risco latente): P-04-1
- Validação da causa em bancada: P-04-2
- Perícia externa: P-04-3
- Aviso, prazo e dono (camada organizacional): P-04-4, P-05-4
- Escopo e acesso do lado dos dados: P-05-2
- Situação jurídica e notificação: P-05-3
o_que_nao_pedi_e_por_que:
- Imagem de disco dos servidores como pedido próprio: coube só dentro de P-04-3 (limite de 4 por rodada e de 5 rodadas).
- Apoio externo e declaração de incidente como ACAO dedicada: ficaram como recomendação (decisão fora da minha esfera).
- Contato com outras empresas, setor ou órgãos para saber quem mais viu: não pedi (sem tempo de rodada); entra como pendência.
- Teste de religação do portal ou validação da barreira de saída: pertence ao retorno ao serviço, fora das 5 rodadas.
FIM-RELATORIO
