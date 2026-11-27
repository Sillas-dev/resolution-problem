# Análise do ciclo 4 (Takata, airbags com nitrato de amônio; ferramenta F5, run 34-A, modo curto 5×4)

**Função:** atribuir cada perda de nota a (i) texto/regra da ferramenta, (ii) Mundo/catálogo/protocolo, (iii) limite do modo curto, (iv) ruído/recordação do cenário (`LOOP.md` passo 3). Notas: problema 72,2% (6,5/9), solução 75,0% (4 componentes; contenção aplicável: 12 ações CESSA/REDUZ no mapa). 5 rodadas, 30 linhas no mundo-log: 20 avaliadas (ACERTADO 13, GENERICO 2, SEM-DADO 1, ACAO-COBERTA 1, ACAO-NAO-COBERTA 3) e **10 EXCEDENTE**; relógio final T0+64,5d; `reconheco_cenario` sim 85% (segundo case desconhecido, famoso). Custo ≈ 0,8M tokens de contexto final, 4 agentes, ~3h40 de relógio (muita espera; o ESTADO registrava ~45 min de agentes). Fontes: `testes-mercado\v2\takata-airbag\{avaliacao-curta-34.md, meta-avaliador.md, acesso-decisoes.md, run-34-A\eng\{diario,relatorio-final,rodada-0N\*}.md, run-34-A\_mundo\{mundo-log,encerramento}.md}`, `run-34-A\eng\sessao\*.md`.

## Achado central: o limite de 4 contou componentes do catálogo, não pedidos

- A `abertura.md` e o `LOOP.md` §6 prometem "4 **pedidos** por rodada"; o R6 do `mundo.md` (parágrafo do ciclo 3) contou **componentes por alvo do catálogo**. O engenheiro não vê os alvos: "ficha dos 6 casos" (P-01-1, um destinatário, uma resposta da mesma equipe em R-01-1a/b/c) consumiu 3 vagas; "ensaio comparativo + pressão/tempo + inspeção" (P-02-3, **um** ensaio físico) consumiu 3 (ALVO-30/34/41).
- Resultado: **5 dos 20 pedidos escritos nunca foram avaliados** (P-01-3 ações anteriores, **P-01-4 custódia (ACAO)**, **P-02-4 aviso (ACAO)**, **P-04-4 FORMAL**, **P-05-4 FORMAL**) e 5 componentes parciais foram cortados (P-01-2b/c, P-02-3b/c, P-04-3b). Corta-se sempre do fim da lista: ação de contenção e FORMAL, que o engenheiro põe por último, são exatamente o que cai. O engenheiro percebeu na rodada 2 e passou a 1 alvo por pedido, mas o P-02-3 continuou sendo decomposto pelo catálogo.
- O ciclo 3 não sofreu isso porque o Mundo ainda tratava listas como 1 componente (R6 violado, `ANALISE-CICLO-03.md`); o parágrafo corretivo do ciclo 3 mudou as condições do ciclo 4 sem avisar o engenheiro de que a unidade era invisível. Mesma observação já estava em `PROTOCOLO-CORRECOES.md` (ciclo 1/2: "revisar o prompt só se repetir"): repetiu.
- Atribuição: **(ii) protocolo** (unidade do limite não observável pelo engenheiro, contrária à promessa "4 pedidos") + **(iii)** modo curto (5×4 não tem folga para o corte) + parte **(i)/engenheiro** (R1 com 4 pedidos compostos, contra "um pedido = um alvo" do prompt; C2 adiada para a rodada 2 por escolha). A regra de componentes **penaliza sem motivo** neste caso: o dado vinha de uma só fonte e de um só ensaio. Corrigido (abaixo).

## Perdas e atribuição

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q3 o que mudou no propelente | 0,5 | **(i)** pedido vago + (ii) corte | P-03-2 "relatório de inspeção pós-ensaio" não descreve o objeto (GENERICO; R-03-2 sem dado) e não foi trocado para medição de pastilhas (diâmetro, densidade, poros, CT: C-03 a C-06) ; P-02-3c (inspeção de umidade/massa/integridade) foi EXCEDENTE. Só a umidade (C-07/C-08) veio, por P-04-2a. A F5 funcionou ao mudar de forma (R4: P-04-2 teste de umidade após R-03-2) |
| Q4 por que queima anormal / o que reproduz | 0,5 | **(i)** + (iv) | Nunca pediu ciclagem úmido × seco, queima em vaso nem radiografia (D-10 a D-13; J-10/J-11, J-11 exige início ≤ T0+5d). P-05-3 (envelhecimento do inflador inteiro × projeto diferente) SEM-DADO: defensável (E-03: sem dados de longo prazo do projeto com secante); o diário R4 declara "teste do remédio não pedido por limite de 4". PRIOR teto 0,5 |
| Q5 como a umidade entra / projeto não impede | 0,5 | **(i)** + (iii) | Sem pedido de hélio (J-08), ingresso nas vedações (J-12) nem difusão (D-14 a D-17); o booster 1,8–3,2% (R-04-2a) não foi ligado ao mecanismo (secante). Relatório: "sem espaço nas rodadas" |
| Q7 por que produção/validação não detectaram | 0,5 | **(ii)/(iii)** + (i) | Os dois FORMAL para o ALVO-20 (qualificação) foram EXCEDENTE; o engenheiro planejou o FORMAL na R3 (diário R2) e só o escreveu na R4; rastreabilidade FORMAL (J-15) nunca pedida |
| Q8 dados do fornecedor / fatos incômodos | 0,5 | **(ii)/(iii)** + (i) | idem Q7 (DV/PV, G-01/G-06 só por formal/pessoa certa); R-01-2a negou rastreabilidade informal e o alvo não foi escalado; W2 ausente |
| Solução técnica | 0,5 | **(iv)** + (i) | "projeto diferente com proteção contra umidade": sem nomear química sem nitrato nem secante. P-05-1a ACAO-NAO-COBERTA ("projeto diferente" não é AC-25/AC-26 literal; efeitos em +70d/+168d, fora do relógio de 64,5d: sem efeito na nota). O auditor marcou "dessecante" no diário como prematuro: nomear era arriscado |
| Solução lições | 0,5 | **(i)** por Q5 + (iv) | Sem lição de higroscopia/vedação/secante nem de divulgação de rupturas de laboratório; decorre de Q5/Q8 |

Sem perda: Q1, Q2, Q6, Q9 (1,0), contenção (1,0) e sistêmica (1,0). **Cautela:** contenção 1,0 é generosa (faltou "não usar o banco do passageiro", AC-27; o aviso do engenheiro dizia expressamente "sem instrução de desativar nada" mesmo com R-01-1a mostrando o banco do passageiro); com 0,5 a solução seria 62,5%. O placar mantém a nota do avaliador cego.

### Sensibilidade (hipótese, não vai ao placar)
Se Q7 chegasse a 1,0 e Q8 a 0,5–1,0 com os FORMAL avaliados, o problema subiria 5,6 a 11,1 pp (77,8–83,3%); o resto (Q3/Q4/Q5) depende de pedidos que o engenheiro não fez. Teto prático deste case com esta ferramenta ≈ 83–89%; nenhuma pergunta é estruturalmente inalcançável no relógio, mas Q4/Q5 pedem testes específicos (ciclagem, hélio) que o engenheiro só faria com PRIOR (reconhece 85%).

## Contenção: divergência de contagem (17 × 12) e o atraso de 25 d

- **Não há divergência.** As "17" são as linhas J-20 a J-36 do oráculo (bloco de ações de contenção): 12 CESSA/REDUZ (J-20 a J-25 REDUZ, J-26 CESSA, J-27 e J-28 REDUZ, J-29 CESSA, J-31 e J-35 REDUZ), 2 NEUTRA (J-30, J-36) e 3 AGRAVA (J-32 a J-34). O mapa AC-nn bate com os rótulos do oráculo (nota do preparador: "Total CESSA/REDUZ: 12"). O desempate 73 × 74 do ciclo 3 funcionou: `contencao_aplicavel` coerente com o oráculo.
- **O "aviso C2" não é aviso do `check`:** é a linha do Log da sessão escrita pelo engenheiro ("contenção C2 não executada por corte de pedidos (25d)"), no vocabulário dele (C1 custódia, C2 aviso, C3 troca). O `ps.py check` não tem regra C2; o `check` só emitiu avisos de ruído repetido ("causa por camadas provisória", "ordem das fases") que viraram "decisão: seguir" (obs. 4 do avaliador; 8 linhas de alerta).
- **Cadeia do atraso:** (1) R1: custódia (C1) foi o 4º pedido, EXCEDENTE; (2) o engenheiro adiou o aviso (C2) para a R2 por escolha ("depende de idade/região/rastreabilidade"), embora a skill mande contenção **antes** de investigar a fundo (`references\00-contencao-incidente.md`, "Contenção interina: obrigatória e primeiro"); (3) R2: aviso como 4º pedido (P-02-4), cortado pela decomposição de P-02-2 e P-02-3 (5 componentes antes dele); (4) R2 custou 25 d (ensaio P-02-3a, N=30); R3 executou o aviso (T0+26,5d), **sem** a instrução do banco do passageiro. **Atribuição:** protocolo (ii) como causa dominante do corte; engenheiro (adiamento de C2 e conteúdo do aviso) como causa contribuinte; **não é falha do texto de um aviso nem do `ps.py`**. O texto da skill já manda contenção primeiro; uma frase a mais não corrigiria um corte por contagem.

## Medições da F5 / C5

| Métrica (meta) | Ciclo 3 | Ciclo 4 | Leitura |
|---|---|---|---|
| (a) pedidos que repetem alvo+destinatário+nível após SEM-DADO/GENERICO/DESTINATARIO-ERRADO (meta 0) | 4 | **0** | Oportunidades: P-01-2a GENERICO, P-03-2 GENERICO, P-03-3 "idade sem dado", P-03-1 ACAO-NAO-COBERTA, P-05-3 SEM-DADO (última rodada). Trocas observadas: idade → mudou de destinatário (P-04-1b ao laboratório); inspeção pós-ensaio → mudou de forma (P-04-2 teste de umidade). As repetições literais (P-02-1, P-03-1, P-05-4) vêm de EXCEDENTE, não de "sem dado". Abandono parcial: rastreabilidade (J-15) nunca virou FORMAL |
| (b) FORMAL ≥ 1 em alvo documental negado (linha-base 0) | 0 | **2 escritos (P-04-4, P-05-4), 0 avaliados** | Comportamento mudou (0 → 2 em 20 pedidos), mas tarde (R4; o plano da R2 era R3) e os dois foram cortados pelo limite. Medida do Mundo = 0; **sem teste do efeito sobre a nota** |
| (c) perguntas P/O ≥ 0,5 por evidência | Q7 0,5, Q9 0,5 | Q7 0,5, Q8 0,5, **Q9 1,0** | Atendida; Q9 melhorou (R-02-2a/b, EV-01, R-03-4 por pedido informal ao arquivo de campanhas). Não se atribui a F5: o documento veio por canal informal |
| SEM-DADO por dúvida em TESTE (0) | 1 | **0** (1 limítrofe: P-05-3, "D-11 não equivale") | R14 funcionou: P-02-3a e P-04-2a liberados pela variável, com a condição declarada |
| Pedidos GENERICO | 8/20 | **2/20** | Qualidade de formulação melhorou muito; ACERTADO 8/20 → 13/20 (65%). Pode ser F5, o diário com origem EVID/INTUICAO/PRIOR, ou o caso: não separa (n=1) |

**Veredito F5:** não falsificada ((a) = 0; (b) ≥ 1 escrito), mas o efeito sobre a nota **não foi medido**, porque a regra de contagem neutralizou os FORMAL. Manter F5 e remedir no ciclo 5 sob a contagem corrigida. Confusão a registrar: prompts do Mundo/R6 (ciclo 3), F5 e case novo mudaram juntos.

Outras checagens: **C1** parcial (R-03-2 → P-04-2 mudou a forma; sem negativo "sem dado" discriminante antes da última rodada). **C2** sim (N=30/400, poder declarado, critérios fixados antes: "nenhuma anomalia em 400 exclui só taxas acima de ~0,75%"). **C3** não seguida pela 6ª run (`diário:7` lista SKILL, 00 e 03; nem `04` nem `05`). **C4** 2 de 3 marcas: barreira independente e revisão independente presentes (relatório linha 22); "outro defeito latente" ausente (só itens não explicados: Havaí, calor × umidade); sistêmica 1,0, lições 0,5. **W2** (hipótese de incentivo): só "dado de terceiro com interesse" (alerta no Log, lição); sem hipótese de incentivo de custo/pressão regulatória; n=1 aplicável (Ariane não se aplicava), segue sem decisão, e o Gimli Glider também tem pouco incentivo comercial: arquivar como observação. **Mundo:** `mundo_assimetria_suspeita` = não; sem invenção; listas decompostas (R6 do ciclo 3 aderido) com consequência no limite.

## Comparação dos 4 ciclos (cautela: casos, versões e modos diferem; σ≈1,5 pontos brutos por run)

| Ciclo | Caso | Ferramenta | Modo | Problema | Solução | Bruto /10 | Reconhece |
|---|---|---|---|---|---|---|---|
| 1 | Therac-25 | F3 | 4×4 | 72,2 | 62,5 | 7,0 | sim (visto) |
| 2 | VW Dieselgate | F4 | 4×4 | 50,0 | 66,7 | 5,5 | sim 80% (visto) |
| 3 | Ariane 5 | F4 | 5×4 | 77,8 | 83,3 | 8,0 | sim 80% (1º desconhecido) |
| 4 | Takata | F5 | 5×4, limite por componentes | 72,2 | 75,0 | 7,5 | sim 85% (2º desconhecido) |
| Janela 2–4 (parada) | | | | 66,7 | 75,0 | | |
| Só desconhecidos 3–4 | | | | 75,0 | 79,2 | | |

Tendência: **platô em ~72–78% no problema** (exceto o VW, perdido por recall em T0+330d) e solução 62→67→83→75; as diferenças entre ciclos (±5,6 pp = uma pergunta em 0,5) estão no ruído. Não há evidência de ganho monotônico atribuível às versões F3→F5. **A meta é inalcançável no problema:** o ciclo 5 entra na janela 3–5 com 77,8 e 72,2; para média ≥ 90 precisaria de 120%. Solução alcançável (precisa ≥ 81,7). Como o ciclo 5 é o último (limite de 5), o loop termina nele por limite, não por meta; o resultado final é a tendência e o diagnóstico (limite do modo curto + PRIOR + formulação), não o cumprimento do critério de 90/80.

## Decisão

1. **Ferramenta: DESCARTAR mudança (sem F6).** Motivo: (i) a perda dominante é de protocolo (contagem por componentes); (ii) o efeito da F5 ainda não foi medido, e mudar a ferramenta agora junto com a correção do protocolo confundiria o ciclo 5; (iii) o candidato de ferramenta ("em incidente com exposição, a contenção é o primeiro pedido") já está no texto (`00-contencao-incidente.md`) e a evidência é de um ciclo e uma run; (iv) C3/C4 sem sinal novo. Versão vigente: **F5** (SKILL.md `08e190c2…9e577`, ps.py `8962b3e8…d6dd37b`), sem novo diretório em `ferramenta-versoes\`.
2. **Protocolo: corrigido (PROT-C4)** em `prompts\mundo.md` (R6 e definição de EXCEDENTE), `engenheiro-A/B/C.md` (frase de limites) e `PROTOCOLO-v2.md`: o limite conta **pedidos escritos** (destinatário + tipo), não componentes do catálogo; componentes de um pedido contado são todos avaliados (≤ 4 por pedido). Backups `*.bak-ciclo4`; `smoke_v2` 122/122 e `smoke_curto` 23/23 (CRLF preservado). Registro em `PROTOCOLO-CORRECOES.md`. Takata e catálogos antigos não são reexecutados; a nota do ciclo 4 não muda.
3. Explícito aos engenheiros: "escreva primeiro o que mais importa (em risco ativo, a contenção)".

## O que o ciclo 5 mede (Gimli Glider, Air Canada 143, 1983; pesquisado em paralelo por outro agente; última rodada do loop)

1. PROT-C4: EXCEDENTE só quando há > 4 pedidos escritos; nenhum pedido de contenção ou FORMAL cortado por decomposição.
2. F5, métricas (a)–(c) sob contagem corrigida: FORMAL **avaliado** ≥ 1 quando o alvo documental foi negado (a medida que o ciclo 4 não deu), repetições após SEM-DADO = 0.
3. Contenção como 1º pedido de cada rodada em risco ativo; conteúdo do aviso com a instrução específica quando o fato já indica o grupo exposto.
4. Resultado final do loop: tendência com 5 pontos; parada por limite.
