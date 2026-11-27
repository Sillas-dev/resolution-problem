# Relatório final do loop de melhoria contínua (5 ciclos, 2026-11-03 a 2026-11-04)

Rótulos: **[fato]** = em arquivo citado (`melhoria\placar.csv`, `ANALISE-CICLO-01..05.md`, `docs\`); **[interpretação]** = leitura do redator. Escopo: acerto **absoluto** da ferramenta em teste curto (1 run, sem controle, 1 avaliador cego); **não** mede ganho sobre o modelo sem ferramenta.

## 1. Os 5 ciclos [fato]

| Ciclo | Caso | Versão | Modo | Problema % | Solução % | Rodadas / pedidos | Custo (tokens finais) | Decisão / mudança |
|---|---|---|---|---|---|---|---|---|
| 1 | Therac-25 (visto) | F3 | 4×4 | 72,2 | 62,5 | 4 / 18 | ≈ 0,47M, 3 agentes | implementar C4 → F4 (barreira/revisão independente, outro defeito latente) |
| 2 | VW Dieselgate (visto) | F4 | 4×4 | 50,0 | 66,7 | 4 / 16 | ≈ 0,62M, 4 agentes | descartar; protocolo R14 e modo 5×4 |
| 3 | Ariane 5 (desconhecido) | F4 | 5×4 | 77,8 | 83,3 | 5 / 20 | ≈ 0,70M | implementar C5 → F5 ("sem dado" pede troca; informal negado escala a FORMAL) |
| 4 | Takata (desconhecido) | F5 | 5×4 | 72,2 | 75,0 | 5 / 30 linhas (20 avaliadas) | ≈ 0,8M | descartar; protocolo PROT-C4 (limite = pedidos escritos) |
| 5 | Gimli Glider (desconhecido) | F5 | 5×4 | 83,3 | 87,5 | 5 / 20 | ≈ 0,77M | descartar; protocolo PROT-C4b e `esperar` |

Médias dos 5: problema 71,1, solução 75,0. **Janela 3–5 (regra de parada): problema 77,8, solução 81,9.** Só os 3 desconhecidos = janela 3–5. Custo total ≈ 3,4M tokens de contexto final de agentes de teste, mais ≈ 0,3–0,5M por preparação de case novo (pesquisa feita por outro agente) e a análise de cada ciclo [fato parcial: ciclos 1–5 medidos; preparação de case estimada]. Tempo de agentes por ciclo: 17 a 45 min (ciclo 4: ~3h40 de relógio por espera).

## 2. Tendência [interpretação]

- **Platô oscilante, sem ganho monotônico atribuível às versões.** Problema 72,2 → 50,0 → 77,8 → 72,2 → 83,3; solução 62,5 → 66,7 → 83,3 → 75,0 → 87,5. Uma pergunta = 5,6 pp e σ≈1,5 pontos brutos por run: diferenças de ±1 pergunta são ruído. O melhor ponto (ciclo 5) é o de protocolo mais estável e engenheiro com a F5; o pior (VW) foi perdido por recall em T0+330d.
- **Perda dominante em todos os ciclos: Mundo/protocolo e limite do modo curto**, não o texto da skill. A cada ciclo corrigiu-se um defeito do harness (R14, R6, PROT-C4, PROT-C4b) e o defeito seguinte apareceu.

## 3. O que funcionou e por quê

- **Contenção primeiro com critério de retirada** (modo incidente): contenção 1,0 nos ciclos 1, 4 e 5 (não aplicável no mapa dos ciclos 2 e 3); no ciclo 5, AC-31 CESSA em T0+1d, pedido na R1. Texto já presente (`00-contencao-incidente.md`) e reforçado nos prompts do engenheiro ("escreva primeiro o que mais importa").
- **Troca de destinatário/nível/forma após "sem dado" (C5/F5):** repetições de pedido após SEM-DADO 4 (ciclo 3) → 0 (ciclos 4 e 5); GENERICO 8/20 → 2/20 → 1/63. FORMAL avaliado passou de 0 para 3 componentes (ciclo 5), embora tardio. Causalidade não separada (n=1, protocolo mudou junto).
- **Barreira independente / revisão independente / outro defeito latente (C4/F4):** sistêmica e lições a 1,0 juntas pela primeira vez no ciclo 5 (ciclos 3 e 4: 0,5/1,0 e 1,0/0,5). Sinal fraco a favor.
- **Tabela de hipóteses com "refuta/teste mais barato" e "itens não explicados"** foram citados pelo avaliador como úteis (ciclo 5, obs. 2 e 3).
- **Processo:** atribuição formal de cada perda (ferramenta × Mundo × modo curto × ruído) evitou 3 mudanças de ferramenta sem evidência (ciclos 2, 4 e 5) e achou os defeitos de protocolo.

## 4. O que não funcionou e por quê

- **Meta de 90% no problema:** o ciclo 5 ficou em 83,3 (7,5/9); precisaria de **dois** ganhos de 0,5 entre Q2, Q5 e Q7. Q7 e parte de Q5 dependiam de um destinatário (fabricante) cortado pelo defeito de contagem do Mundo; Q2 e Q5 dependiam de testes/FORMAL técnicos que o engenheiro não pediu.
- **C3 (ler `05-teste-e-validacao.md`)** não cumprida em 7 runs seguidas; gatilho "antes do 1º TESTE" não dispara em runs sem TESTE (0/20 no ciclo 5). Nenhuma perda de nota ligada a isso.
- **Contagem do limite por rodada** foi o defeito recorrente: componentes do catálogo (ciclo 4: 5/20 pedidos nunca avaliados) e destinatários (ciclo 5: 2/20). Corrigido duas vezes; a segunda correção **não foi testada**.
- **FORMAL ainda tarde** (R5 no ciclo 5) e documento negado no informal não escalou na rodada seguinte.
- **Modo curto:** 5 rodadas não alcançam respostas de prazo longo (G-05/G-07 do Therac D+14/D+60, recall do VW).
- Rito do `ps.py check` gera avisos de formato no fechamento (5 no ciclo 5) resolvidos por "seguir e fechar": custo sem ganho.

## 5. Mudanças [fato]

| Tipo | Mudança | Ciclo | Resultado |
|---|---|---|---|
| Ferramenta F0→F3 (antes do loop) | contenção ≠ solução, modo incidente, comparação estruturada, barreiras, plano de coleta, C1–C3 (teste negativo com poder, falha intermitente, ler `05`) | prévio | ganho sobre controle não demonstrado |
| F3→F4 (C4) | Fase 4: barreira independente, revisão independente, outro defeito latente | 1 | sinal fraco a favor (lições/sistêmica) |
| F4→F5 (C5) | Fase 3 "Pedidos com custo": "sem dado" pede troca; informal negado escala a FORMAL | 3 | repetições 4 → 0; efeito na nota não separado |
| Descartadas (ferramenta) | ciclos 2, 4 e 5: sem F6; W3 (recomendar em vez de executar) descartada; C3 inline (`05`) descartada sem evidência de perda; W2 (incentivo) arquivada | 2–5 | motivos em `ANALISE-CICLO-0N.md` |
| Protocolo | R14 (TESTE por variável), modo curto 5×4, R6 listas decompostas, I-12 CESSA, PROT-C4 (pedidos escritos), PROT-C4b (identificador `P-NN-k`), `esperar` ≤ 100 s | 2–5 | `testes-mercado\v2\PROTOCOLO-CORRECOES.md` |

Versão final: **F5** (SKILL.md `08e190c2b4fb4c224df6cce00a90d4e3b0ce226f1edf020a5932fe4133d9e577`, ps.py `8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b`). Testes: 92 em `tests\` (1 falha ambiental conhecida: `test_exemplos_nao_poluem_indice_real`); `smoke_v2` 122/122, `smoke_curto` 23/23.

## 6. Defeitos do protocolo [fato]

- **Corrigidos:** R14 (catálogo estreito em TESTE), listas como 1 componente, I-12 CESSA normalizada NEUTRA, unidade do limite invisível (PROT-C4), contagem por destinatário (PROT-C4b), `esperar --timeout` > 110 s, `HASHES.txt` corrompido por `printf` com `\r`.
- **Abertos:** custo de ARTEFATO misturando critério por tipo e por alvo; pedido-lista longo ganha mais respostas por vaga; fronteira de pedidos de contenção ("congelar até a comissão liberar") sem critério objetivo em alguns casos; contenção avaliada de forma generosa pelo avaliador (ciclo 4: com 0,5 a solução seria 62,5%); PROT-C4b sem teste.

## 7. Ameaças à validade [interpretação]

1. **n=1 por caso e por ciclo**, sem repetição: σ≈1,5 pontos brutos; ±1 pergunta é ruído.
2. **Mesmo modelo** em engenheiro, Mundo e avaliador: vieses compartilhados.
3. **Reconhecimento do cenário alto** (80–85% declarado nos ciclos 3–5, casos famosos); PRIOR limita a 0,5 mas o engenheiro pode ordenar pedidos pelo que lembra (ex.: `P-01-4` pediu "valores e unidades" antes de evidência).
4. **Modo curto** (5×4, sem controle) trunca prazos longos e perguntas dependentes de FORMAL tardio.
5. **O protocolo mudou durante o loop:** ciclos 1–2 (4×4, R6 antigo) não são comparáveis com 3–5; ciclo 4 teve contagem por componentes, ciclo 5 por destinatário. Versão da ferramenta, caso e protocolo variaram juntos.
6. **Avaliador "cego" por instrução**, não por isolamento real; contenção avaliada sem calibração (generosa no ciclo 4).
7. Sem braço de controle: o loop **não** prova ganho sobre o modelo sem ferramenta (nos 9 casos de `docs\VALIDACAO.md`, ganho "não demonstrado").

## 8. Veredito sobre a meta

- **Problema ≥ 90%: NÃO atingida** (janela 3–5 = 77,8%; melhor ciclo 83,3%). Para 90% eram necessários dois ganhos de 0,5 num mesmo run; o resultado é compatível com platô de ~72–83% com esta ferramenta e este protocolo.
- **Solução ≥ 80%: atingida na janela 3–5** (81,9%; ciclo 5 = 87,5%), com ressalva de contenção generosa e n=3.
- **Motivo da parada:** limite de 5 ciclos, não meta (`loop_util parada`: "PARAR | 5 ciclos concluidos (limite 5) sem atingir a meta"). A ferramenta é útil em contenção, estrutura de hipóteses e camadas P/O; **não há evidência de que as versões F3→F5 a melhoraram além do ruído**, nem de que superam o modelo sem ferramenta.

## 9. PRÓXIMOS PASSOS (priorizados)

1. **Repetições dos casos 3–5 com a ferramenta fixa (F5) e o protocolo estável (PROT-C4b)**, 3 runs por caso, para medir a variância e dar um intervalo à janela 77,8/81,9.
2. **Braço de controle** (modelo sem ferramenta) nos mesmos casos novos, mesmo protocolo e mesmo avaliador: único desenho que responde "a ferramenta ajuda?" (≈ 35 runs/braço para δ=1,0; ≈ 6 para δ=2,5).
3. **Conferir a contagem do PROT-C4b** no `encerramento.md` da próxima run (EXCEDENTE só com > 4 identificadores `P-NN-k`).
4. **Investigar as perdas com técnica 0,5**: ciclos 2, 4 e 5 (nomear o remédio × higiene do teste; causa técnica do componente defeituoso não pedida ao fabricante; "por que não havia peça/estoque").
5. **Candidatas de ferramenta não testadas:** alvo explícito "causa técnica do defeito do componente" ao fabricante/engenharia; "peça/estoque/normalização do desvio" nas perguntas organizacionais da Fase 3; escalar documento negado a FORMAL na rodada seguinte (não na última); C3 por gatilho "validar causa". Uma por vez, com backup.
6. **Casos ainda mais desconhecidos ou anonimizados** (GitLab 2017, Amazon S3 2017, casos nacionais), para reduzir o reconhecimento; **avaliador realmente cego** (isolamento de arquivos) e calibração da nota de contenção.
7. Reduzir o rito do `ps.py check` no fechamento (avisos de formato) se o custo de atenção persistir.
