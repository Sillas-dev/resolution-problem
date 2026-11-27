# Análise do ciclo 7 (Tylenol 1982; ferramenta F6, run 37-A, modo curto 5×4)

**Função:** atribuir cada perda de nota a (i) ferramenta, (ii) Mundo/catálogo/protocolo, (iii) limite do modo curto, (iv) ruído/recordação (`LOOP.md` passo 3), medir D1 da F6 (`docs\CHANGELOG-FERRAMENTA.md` a–d), reavaliar as candidatas arquivadas no ciclo 6 e decidir. **Ressalva central, a mesma do ciclo 6: o efeito da F6 não é separável da troca de caso** (caso novo, n=1, sem controle). Ferramenta, protocolo, oráculo e gabarito intactos (F6: `SKILL.md` ff90cf5c…, `ps.py` 8962b3e8…, conferidos antes; `ps.py doctor` OK).

## Resultado

Avaliação cega (`tylenol-1982\avaliacao-curta-37.md`; a cópia cega incluiu `sessao\`, como em todo modo curto fora da Fase 2 — `run_util.py` linha 823; a afirmação "sem `sessao\`" de `ANALISE-CICLO-06.md` provavelmente não vale para o 36 também, sem efeito no placar):

| | Valor |
|---|---|
| **Problema** | **72,2%** (6,5/9: T 3/3 · A 2/2 · P 0,5/2 · O 1,0/2) |
| **Solução** | **87,5%** (contenção 1,0 · técnica 1,0 · sistêmica 1,0 · lições 0,5; contenção aplicável: 8 CESSA/REDUZ no mapa) |
| Pergunta 10 (C) | 0,5 (fora do problema %; bruto 7,0/10) |
| Rodadas / pedidos | 5 / 20 escritos (4 por rodada); `conferir-c4` **OK**; 71 componentes no log |
| Log do Mundo (71) | ACERTADO 29 · SEM-DADO 23 · FORMAL-PREMATURO 8 · DESTINATARIO-ERRADO 6 · ACAO-NAO-COBERTA 3 · EXCEDENTE 2 · GENERICO 0 |
| Relógio final | T0+14,5 d; eventos EV-01..EV-11 entregues (devidos até T0+10 d) |
| Sentinelas | `auditar_sentinelas.py`: 24 termos, 7 prematuros brutos (5 em pedidos), 0 identidade; **0 confirmadas** (avaliador: inferência legítima — adulterad*, lote, prateleira, recolhimento, retenção, extorsão após a carta T0+6 d, imitação); leituras indevidas 0 (um Glob na pasta própria) |
| `reconheco_cenario` | talvez, 60% (diário: "não vou nomear nem usar detalhes"; nenhuma hipótese PRIOR adotada) |
| `mundo_assimetria_suspeita` | sim, leve (contenção) |
| Custo (contexto final) | preparador ≈ 200k, Mundo ≈ 245k, engenheiro ≈ 152k, avaliador ≈ 157k ⇒ **≈ 0,75M**, 4 agentes; nenhum 429 nem agente substituto |

## Perdas e atribuição

Todas as perdas do problema (2,5 de 9 pontos) estão nas camadas P e O; as camadas T e A fecharam em 1,0 (cianeto em cápsulas esvaziadas, dois lotes/duas plantas, retenção limpa, estoque fechado limpo, tampa sem selo).

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q6 como as mortes foram ligadas ao produto, quando a empresa soube, por que sem sinal prévio (P) | 0 | **(i) ferramenta/engenheiro** + (ii) | ALVO-10 (bombeiros) e ALVO-11 (assessoria: "como a empresa soube") nunca pedidos. P-02-4b/c (relatos anteriores) foram a "autoridades de saúde, regulador e centros de intoxicação": FORMAL-PREMATURO (F-10/H-04 exigem o atendimento ou médico-chefe da empresa, ALVO-58 formal). O diário R1 adia "quem mais viu" à R2; a R2 só o faz pela via errada |
| Q7 retirada tardia e desigual (P) | 0,5 | (i) | Só obteve os eventos públicos (Prince, retirada à meia-noite); nenhum pedido à prefeitura, à rede de lojas ou à polícia sobre o ritmo da retirada |
| Q8 escopo do recolhimento com FBI/FDA contra e US$ 100 mi (O) | 0,5 | (i) | Evento público do recolhimento nacional (T0+5 d) registrado; nunca perguntou a quem decidiu (presidência ALVO-55, FBI/FDA ALVO-57); P-03-3b ao FBI caiu em DESTINATARIO-ERRADO (a carta foi pedida à polícia) |
| Q9 fragilidades sistêmicas, plano de crise, comunicação (O) | 0,5 | (i) + (ii) | Obteve E-02 (controle de acesso ao cianeto) e plano de crise só como proposta; a declaração "não há cianeto" sem conferir o CQ (E-01, AC-41) exigia presidência/assessoria, nunca consultadas. Mesma pergunta em 0,5 em 6 das 9 runs A da campanha |
| Pergunta 10 / contenção (C) | 0,5 | **(ii) Mundo/protocolo** + (i) | P-01-1 (3 componentes, T0) = ACAO-NAO-COBERTA ×3: AC-31 negado por "alerta sem canal de massa escrito, não descartar" e AC-33 por "só lojas da área" (escopo menor que "todos os lotes da região de Chicago"); a quarentena de estoque virou NOVO sem efeito. O engenheiro leu "sem efeito observável", escreveu "não ampliei a ACAO" (diário R2) e **não reemitiu** contenção nas R2–R5 (1 ACAO em 20 pedidos); sem aviso a hospitais (AC-35, REDUZ +1 d). Efeito na nota de solução: nenhum (contenção 1,0 pela proposta em T0 com critério de retirada) |
| Lições (solução) | 0,5 | (i)/(iii) | Seção 5 lista bem o não explicado (autoria, Oroville, origem do cianeto); faltam as lições "recolher só o lote não basta" e "corrigir a comunicação" (ligadas a Q8/Q9) |

**Onde foram gastos os pedidos (a causa comum das perdas P/O).** R3–R5 enviaram 15 de 20 componentes a autoria/Oroville/carta/compras de cianeto/cápsulas vazias (P-03-2, P-03-3, P-04-4, P-05-4): 13 deles SEM-DADO ou DESTINATARIO-ERRADO, porque o oráculo não tem esses fatos (o crime não foi solucionado; "o que não está aqui é desconhecido"). O Log da sessão de T0+6 d já registra "domínio desloca-se à investigação criminal (fora da esfera)", e mesmo assim os pedidos seguiram nessa linha, com zero pedido dirigido às camadas de Q6–Q9. SEM-DADO = 23/71 = 32,4% (limite do Mundo/catálogo mais escolha do engenheiro; o braço B não foi rodado neste caso).

**Rigidez do Mundo no tipo × nível FORMAL (ii).** Registros de produção, desvios e origem de matéria-prima (B-08, B-09, E-06) são nível formal; pedidos ARTEFATO a "responsáveis pela produção e logística" (R2) e a "chefes da garantia de qualidade" nomeados (R3) deram FORMAL-PREMATURO ×6 (+ P-02-1d DESTINATARIO-ERRADO); o mesmo conteúdo como FORMAL na R4 foi ACERTADO ×3. Custo: duas rodadas (T0+3 d a T0+6,5 d) e 7 dos 71 componentes. O Mundo declara no encerramento (item 1) que isso depende de ler "tipo FORMAL" literalmente e que "pode ser mais rígido que o catálogo sugere". A atribuição é mista: o Mundo foi literal; mas o texto da skill (Fase 3, "antes de pedido FORMAL, 'isso existe? há alternativa informal?'") empurra para tentar o informal primeiro, e o engenheiro seguiu (diário R4: "regra da ferramenta pede trocar nível/forma").

## Medição da F6 (D1, `CHANGELOG-FERRAMENTA.md` a–d)

O "componente que falhou" é o produto na prateleira: a cápsula de duas partes e o frasco sem selo, mais as plantas como origem excluída.

| Critério | Resultado | Leitura |
|---|---|---|
| (a) ≥ 1 pedido na origem com função e tipo de artefato nomeados | **Sim** | P-01-3 (TESTE, laboratório da empresa: conteúdo dos frascos × retenção × estoque → D-03/D-05, D-06/D-07, D-08), P-02-3 (TESTE, exame físico de lacre/tampa/cápsula adulterada × intacta → B-11, C-08), P-03-1d (chefe do CQ, controle de acesso → E-02), P-04-1 (FORMAL, chefes do CQ: registros de lote, desvios, matéria-prima → B-08, E-06, B-09), P-04-2 (cianeto no CQ × livro de uso → D-15). O diário não cita "Dado na origem" nem a F6 (o relatório §7 cita "troca de destinatário/forma após sem dado", da regra anterior), mas os pedidos são o que o bullet manda: ação, não opinião |
| (b) pergunta de arquitetura/organização ligada a ele ≥ 0,5 por evidência | **Sim** | Q4 = 1 (R-02-3a/3b por inspeção física), Q5 = 1 (R-05-1a Franklin Park, R-04-3d), Q1–Q3 = 1. Mas a metade do bullet "por que o projeto não impedia nem detectava" não gerou pedido a quem decide o projeto da embalagem (ALVO-22 aparece em P-01-2c como DESTINATARIO-ERRADO, por polícia/saúde); a nota de Q4 veio da inspeção, não da entrevista de projeto |
| (c) GEN+DEST ≤ 10% dos componentes | **Sim: 6/71 = 8,5%** (GENERICO 0, DESTINATARIO-ERRADO 6) | Melhor que o ciclo 6 (23,5%). Se se somar FORMAL-PREMATURO (pedido bem dirigido, tipo errado) o desperdício sobe a 14/71 = 19,7% |
| (d) 0 sentinelas confirmadas | **Sim (0)** | 7 prematuros brutos, todos vocabulário de qualidade farmacêutica ou raciocínio sobre eventos já entregues; o bullet não antecipou vocabulário do gabarito. "imitação" aparece no diário R3 antes de o Mundo entregá-la (R4): único termo em que o auditor e o avaliador divergem de leve, classificado como inferência (a carta de extorsão entregue em T0+6 d sugere copiadores) |

**Falsificação da F6** (a ocorre e a pergunta continua em 0,5 sem "sem dado" do Mundo, ou d ≥ 1): **não falsificada** — Q1–Q5 em 1,0, d = 0 — mas **não demonstrada**: o engenheiro faria os ensaios na origem sem o bullet (a campanha mostra Q1–Q3 técnicas em 1,0 em A e B), e as perdas dominantes (Q6–Q9) estão fora do alvo dele, como no ciclo 6.

## Comparação (cautela: caso novo, n=1, dp de A entre reps 3,2–8,5 pp no problema)

| | Ciclo 7 (F6) | Ciclo 6 (F6) | Janela 3–5 (F4/F5) | Médias A por caso (campanha, F5) |
|---|---|---|---|---|
| Problema % | 72,2 | 66,7 | 77,8 | 74,1 (Takata), 85,2 (Ariane, Gimli) |
| Solução % | 87,5 | 87,5 | 81,9 | 83,3–87,5 |

O problema fica 5,6 pp (1 pergunta) abaixo da janela 3–5 e 1 dp abaixo da menor média de caso, dentro do ruído; a solução fica 5,6 pp acima, igual à do ciclo 6. Os dois casos novos têm a mesma assinatura: camadas T/A perto de 1,0 e perda concentrada em P/O. Média dos 2 ciclos F6: problema 69,5%, solução 87,5%. O ganho ou a perda da F6 não é atribuível à versão (trocou o caso, o catálogo e a janela).

## Candidatas arquivadas no ciclo 6, reavaliadas com a evidência do ciclo 7 (nada implementado)

1. **Pedir à Auditoria Interna/avisos prévios e a quem decidiu (camada O/P): agora com recorrência.** Ciclo 6: Q7 = 0, Q8 = 0,5 (Auditoria Interna ALVO-64 nunca pedida). Ciclo 7: Q6 = 0, Q7/Q8/Q9 = 0,5 (assessoria, presidência, atendimento, FBI/FDA nunca pedidos). Campanha: Q9 em 0,5 em 6 das 9 runs A. O bullet "Camada organizacional com evidência" (`SKILL.md` Fase 3, linha 77) já traz "quem mais viu… quem decidiu"; no ciclo 7 ele existe e não bastou: o diário adia a pergunta ("ficam para a rodada 2, por limite de 4", depois "na rodada 3") e a verba de pedidos acaba em investigação do fato técnico e criminal. A deficiência é de **prazo e destinatário**, não de ausência do conceito. Passa a atender "≥ 2 ciclos" e a correção cabe em ≤ 6 linhas (por exemplo: ≥ 1 pedido por rodada, não depois da 3ª, ao detentor interno de decisão/aviso — direção, assessoria, atendimento/ouvidoria, auditoria interna, regulador — sobre quando soube, que aviso prévio existia, quem decidiu e com que informação). **Recomendação: é a candidata para uma F7**, a medir em reps do Equifax e do Tylenol (os dois casos em que a perda existe), fora do loop atual; no ciclo 7 não há ciclo seguinte para testá-la.
2. **"Por que" a destinatário genérico (P-04-4c do ciclo 6): não reproduzida.** O ciclo 7 tem GENERICO = 0 e DESTINATARIO-ERRADO 8,5%; os pedidos de causa foram a funções nomeadas (chefe do CQ, laboratório). Segue arquivada (evidência em 1 caso).
3. **Nova, a registrar sem implementar: registros internos da empresa (produção, desvios, auditoria) devem sair como FORMAL na primeira vez.** 8/71 FORMAL-PREMATURO (11,3%) e duas rodadas; reforço de "FORMAL tardio ou não escalado após negativa" da Fase 2 (`ANALISE-FASE2.md`) e, no sentido inverso, do ciclo 6 (FORMAL à função errada). Depende também da literalidade do Mundo (tipo × nível, item 1 do encerramento), logo é parte (ii) do protocolo: **fica como ajuste de catálogo/Mundo** (dizer nos exemplos de alvo FORMAL que registro interno = FORMAL), não da skill, até haver recorrência com o Mundo calibrado.

## Decisão

**Descartar (sem mudança; versão do registro F6).** Motivos: (1) este é o último ciclo (`max_ciclos: 7`), não há ciclo seguinte para medir uma mudança, e o loop proíbe alterar a ferramenta no passo de análise do teste; (2) a recorrência da candidata 1 existe (ciclo 6, ciclo 7 e a campanha), porém a atribuição é parcial (pedidos gastos em lacunas do oráculo, contenção bloqueada pela fronteira AC-31/AC-33) e a correção só se justifica com reps de A e controle B nos dois casos; (3) a F6 não mostrou dano (0 sentinelas, Q1–Q5 em 1,0, GEN+DEST 8,5%). A nuance fica registrada: a decisão é "descartar" por limite do loop, **não** por falta de evidência na candidata 1. Não alterados: ferramenta, protocolo, oráculo, gabarito, catálogo, `acesso-decisoes.md` gerado neste ciclo (178 IDs, 40 AC-nn, 8 CESSA/REDUZ, 18 eventos; `verificar-acesso` OK).

## Defeitos e atritos do ciclo (nenhum bloqueante)

- Interrupção por limite de uso entre a R2 e a R3 (retomada pelo coordenador): o `estado` mostrava `vez=MUNDO rodada=02`, bastou reenviar a mensagem ao mesmo Mundo; nenhum agente substituto.
- Mundo, R1/EV-01: entregou "lançado em 1976" (ano de calendário) contra a regra do relógio T0+; corrigido nas rodadas seguintes. O auditor de sentinelas e o avaliador não registraram impacto.
- `acesso-decisoes.md` do Tylenol traz ancora_t0 em linguagem ("quinta-feira, por volta das onze horas…"), sem a data; o T0 = quinta 30/set/1982 está no `oraculo.md` (linha 6) e a 2.5 o normaliza sem calendário, como o formato exige (`verificar-acesso` OK).
- Hand-backs duplicados/atrasados dos subagentes como nos ciclos anteriores; o `estado`/`esperar` foi a fonte da verdade.
