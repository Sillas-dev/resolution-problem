# Análise do ciclo 6 (Equifax 2017, portal de disputas; ferramenta F6, run 36-A, modo curto 5×4)

**Função:** atribuir cada perda de nota a (i) ferramenta, (ii) Mundo/catálogo/protocolo, (iii) limite do modo curto, (iv) ruído/recordação (`LOOP.md` passo 3), medir D1 da F6 (`docs\CHANGELOG-FERRAMENTA.md` a–d) e decidir. **Ressalva central: o efeito da F6 não é separável da troca de caso** (caso novo, n=1, sem controle).

Notas (avaliação cega `avaliacao-curta-36.md`; a cópia cega incluiu `sessao\`, como em todo modo curto fora da Fase 2 — `testes-mercado\v2\ferramentas\run_util.py` ~linha 823; não afeta o placar): **problema 66,7%** (6,0/9: T 2,5/3 · P 2,0/3 · O 1,5/3; bruto 7,0/10 com a contenção), **solução 87,5%** (contenção 1,0, técnica 1,0, sistêmica 0,5, lições 1,0; contenção aplicável: AC-31/AC-33). 5 rodadas, 20 pedidos escritos (4/rodada), `conferir-c4` OK (sem EXCEDENTE), 68 componentes no mundo-log: ACERTADO 26, SEM-DADO 16, GENERICO 12, DESTINATARIO-ERRADO 4, FORMAL-PREMATURO 3, ACAO-NAO-COBERTA 4, ACAO-COBERTA 3. Relógio final T0+33d. `reconheco_cenario` sim 75% (mecanismo declarado PRIOR e só adotado após evidência); contaminação confirmada 0; `mundo_assimetria_suspeita` = true. Custo (contexto final): preparador ≈ 243k, Mundo ≈ 262k, engenheiro ≈ 197k, avaliador ≈ 181k ⇒ ≈ 0,88M tokens, 4 agentes (a run em si ≈ 0,64M).

## Perdas e atribuição

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q7 auditoria de 2015 / avisos prévios (O) | 0 | **(i) ferramenta/engenheiro** (+ (iii)) | Nunca pediu relatórios à Auditoria Interna (ALVO-64, K-15, G-01..G-03, formal 2–5 d), função listada na abertura (`oraculo.md` linha 8). Diário R5: "quem mais viu... desconhecido"; as rodadas 3–5 foram para contenção, ensaio, perícia e jurídico. O bullet "quem mais viu e quem decidiu" existe e não bastou. Evidência de 1 run; a pergunta equivalente (Q9, supervisão/quem decidiu) já é recorrente em 0,5 em 6 das 9 runs A da campanha (`ANALISE-FASE2.md` seção 3), logo a recorrência existe entre casos, mas não foi atribuída a trecho da skill |
| Q8 estrutura/cultura (O) | 0,5 | (i) + (iii) | Obteve CIO de Plataformas e donos vazios (R-04-4b); sem CSO→Jurídico, reuniões GTVM, PCI. Mesmo padrão de Q7 |
| Q4 patch não aplicado em 48 h (P) | 0,5 | (i) + (ii) | R-05-4a/b (e-mail a ~430, 48 h) só na R5; **P-04-4c "por que não corrigiu" foi GENERICO**: pergunta de causa a destinatário genérico, o oráculo exige gerente do ACIS/desenvolvedor (ALVO-24; C-04, C-05, H-11). Sem desenvolvedor fora da lista, sem verificação |
| Q5 varreduras/inventário (P) | 0,5 | (i)/(iv) | R-02-3a (958 IPs, negativo sem poder), R-03-4b (sem inventário); validação da assinatura de março (P-04-4d) SEM-DADO; sem diretório raiz nem teste de abril |
| Q2 o que saiu e como (T) | 0,5 | **(ii) Mundo/catálogo** + (i) | >10 MB e conta de aplicação obtidos; credenciais em arquivo, 48 bancos e segmentação exigem Mandiant/AC-17 via Jurídico: o **P-04-3 FORMAL** (3 componentes) foi dirigido à direção de segurança e virou FORMAL-PREMATURO (custo 7 d); P-05-2c GENERICO pelo mesmo motivo. O catálogo (L-02) exige a contratação pelo Jurídico: o engenheiro só consultou o Jurídico na R5 |
| Sistêmica (solução) | 0,5 | (iii) + (i) | Inventário com dono, patch com confirmação, ciclo de certificados; faltam linha de reporte do CISO, auditoria de acompanhamento e legado (mesma raiz de Q7/Q8) |

**Contenção:** nota 1,0, mas tardia (corte do portal em T0+14d4h). **Mundo/protocolo:** R-02-1a ("Esse controle não existe") negou a suspensão do portal com página de manutenção e o mesmo corte reformulado foi aceito na R3 (fronteira K-33/AC-33); 7 dias de exposição. O encerramento do Mundo declara ainda a maior sensibilidade da run: P-01-1b mapeado a AC-44 com custo 7 d (limite superior; outra leitura seria ACAO-NAO-COBERTA, 4 h). Sem efeito na nota de contenção; efeito no relógio (menos rodadas úteis antes de T0+33d). O avaliador classifica `mundo_assimetria_suspeita = true`.

## Medição da F6 (D1, `CHANGELOG-FERRAMENTA.md` a–d)

O "componente que falhou" aqui são o framework web do portal (Struts defasado) e a ferramenta de inspeção com certificados vencidos; o fabricante do framework é externo à empresa e não é alvo do catálogo. O alvo equivalente é "quem opera/projeta o componente na empresa".

| Critério | Resultado | Leitura |
|---|---|---|
| (a) ≥ 1 pedido na origem com função e tipo de artefato nomeados | **Sim, parcial** | P-03-4a (ARTEFATO, desenvolvedores do portal: lista de componentes com versões → B-09 ACERTADO), P-04-2 (TESTE em bancada, controle positivo/negativo → C-01 ACERTADO ×2), P-02-4a/b (inventário/vencimento de certificados, FORMAL → D-04, D-02), P-05-4a/b (registro de avisos → C-02, C-03). O relatório final cita "perguntar a quem detém o dado na origem" como INTUICAO do plano (eco do bullet), mas o diário não cita "Dado na origem" nem a F6 |
| (b) pergunta de arquitetura/organização ligada a ele ≥ 0,5 por evidência | **Sim** | Q1 = 1 (R-03-4a, R-04-2a/b), Q3 = 1 (R-02-4a/b), Q6 = 1; mas o "por que o projeto/processo não impedia" (P-04-4c) caiu em GENERICO e Q4/Q5 ficaram em 0,5 |
| (c) GEN+DEST ≤ 10% dos componentes | **Não: 16/68 = 23,5%** (GENERICO 12 + DESTINATARIO-ERRADO 4) | Pior que as reps do Takata (3–14%) e do Gimli (3–9%), na faixa da Ariane (36–39%; `ANALISE-FASE2.md` seção 3). Os GENERICO da R4 (P-04-1b, P-04-4a, P-04-4c) são CONSULTAs de causa/"por que" a destinatário genérico ou pergunta oral a alvo formal. Não se atribui à F6: o bullet manda nomear função e tipo de artefato e esses pedidos não eram de dado na origem |
| (d) 0 sentinelas confirmadas | **Sim (0)** | O auditor marcou 4 prematuros brutos (patch, 48 h, us-cert, segmentação) mais 2 analíticos; avaliador: us-cert e "48 h" legítimos (fechamento após a R5, o Mundo os entregou na R5), "patch"/"segmentação"/"exfiltração"/"movimento lateral" são raciocínio geral. Struts e CVE-2017-5638 apareceram no engenheiro só depois do Mundo (R3 e R4). O bullet não antecipou vocabulário do gabarito |

**Falsificação da F6** (a ocorre e a pergunta continua 0,5 sem "sem dado" do Mundo, ou d ≥ 1): **não falsificada**, mas também **não demonstrada**: o ganho potencial do bullet (ensaio na origem, dados do componente) coincide com o que o engenheiro já faria sem ele (Q1 e Q3 em 1,0 vêm de pedidos anteriores à R4), e a perda dominante deste ciclo (Q7, O) está fora do alvo do bullet.

## Comparação (cautela: caso novo, n=1, σ de A entre reps = 3,2–8,5 pp no problema)

| | Ciclo 6 (F6) | Janela 3–5 (F4/F5) | Médias A por caso (campanha, F5) |
|---|---|---|---|
| Problema % | 66,7 | 77,8 | 74,1 (Takata), 85,2 (Ariane, Gimli) |
| Solução % | 87,5 | 81,9 | 83,3–87,5 |

O problema fica 11,1 pp abaixo da janela (2 perguntas) e 1 dp+ abaixo da menor média de caso; a solução fica 5,6 pp acima. O caso é mais longo no eixo organizacional (G-01..G-03, formal) e o relógio de 5 rodadas/33 d impõe escolhas; a diferença não é atribuível à F6 nem a uma regressão dela.

## Decisão

**Manter a F6 como está** (sem mudança nem nova versão): (1) a perda dominante (Q7/Q8, O) é de pedidos organizacionais que o bullet não cobre; (2) a regra de uma mudança por ciclo exige recorrência em ≥ 2 pontos/ciclos e correção de ≤ 6 linhas, e a candidata (pedir à Auditoria Interna/avisos prévios) tem evidência de 1 run neste caso; (3) a F6 não mostrou dano (nenhuma sentinela, Q1/Q3/Q6 em 1,0). A candidata **"auditoria/avisos prévios e acompanhamento das recomendações" (Q7/Q9)** fica registrada para o relatório da Fase 2 junto com a de "por que" a destinatário genérico (P-04-4c), a observar no ciclo 7 (`tylenol-1982`).
Não alterados: ferramenta, protocolo, oráculo, gabarito, catálogo. Versão do registro: F6.
