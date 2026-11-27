# Análise do ciclo 2 (VW Dieselgate, ferramenta F4, run 32-A, modo curto 4×4)

**Função:** atribuir cada perda de nota a ferramenta (i), Mundo/catálogo/protocolo (ii), limite do modo curto (iii) ou ruído/recordação do cenário (iv) (`LOOP.md` passo 3). Notas: problema 50,0% (4,5/9), solução 66,7% (3 componentes; contenção n/a: AC-01..06 todas NEUTRA). Fontes: `testes-mercado\v2\vw-dieselgate-2014\avaliacao-curta-32.md`, `run-32-A\eng\` (diario, relatorio-final, rodada-0N), `run-32-A\_mundo\mundo-log.md` e `encerramento.md`, `meta-avaliador.md`, `oraculo.md`, `acesso-decisoes.md`.

## Perdas e atribuição

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q2 hipóteses ambientais/uso | 0,5 | (iii)+(iv); parte (ii) | combustível, aluguel (L-06/L-08) e carga extra (L-01, público) nunca pedidos; H2 só tinha temperatura/carga/dinâmica. P-01-1 listou aceleração/carga e o Mundo o tratou como 1 componente e não entregou C-08/C-09 (`encerramento.md`: “pode ser lido como pouco ou muito generoso”), contra o R6 que manda decompor listas |
| Q3 teste discriminante fora do ciclo | 0,5 | **(ii)** principal; (iii) | 5 pedidos discriminantes (P-02-3, P-03-1, P-03-2, P-04-1, P-04-2) viraram SEM-DADO, todos por catálogo estreito + R13 “dúvida → não libera”: ALVO-60 só “perfil gravado de R2 em B no rolo universitário” (pedido: R3 em A, depois o lab de certificação), ALVO-53/F-01 só “mesma intensidade média, partida quente”, ALVO-58/F-06 negado por “ou com partida a frio conforme o ciclo”. O próprio Mundo registra que P-04-1 “sem a cláusula liberaria F-06 (A ~0,03–0,06)” e o avaliador marcou `mundo_assimetria_suspeita`. Além disso 2 de 4 rodadas se perderam em DESTINATARIO-ERRADO (P-01-2 e P-02-1, FTP-75 com CVS pedido ao laboratório universitário); o 1º erro é induzido pelo briefing (“laboratório universitário contratado”), o 2º é fraqueza da ferramenta (leu “pedido composto” em vez de “destinatário”), evidência única |
| Q4 dois modos / acesso à ECU | 0,5 | (iv)+(iii) | H1b é PRIOR (teto 0,5, `reconheco_cenario` sim 80%); a ferramenta (rótulo de analogia, “causa sem [fato]”) manteve H1b como não adotada: coerente, mas o relatório fecha em “mecanismo não confirmado”. FORMAL P-04-3 prematuro: ALVO-43 (entrega formal de dados ao regulador) nunca executado, só recomendado |
| Q5 projeto vs custo/ureia/LNT | 0,5 | (iv)+(iii) | K-01..K-03, H-02 são públicos e baratos e não foram pedidos; os 16 slots foram 8 TESTE, 4 ARTEFATO, 1 CONSULTA |
| Q6 moduladores (DPF/THC) | 0,5 | (ii)+(iii) | C-10/C-11 públicos; ligados ao P-01-1 composto que o Mundo reduziu a 1 componente |
| Q7 resposta do fabricante / recall | 0 | **(iii)** estrutural | EV-01 (recall) está em T0+330d; relógio final T0+46d; zero eventos entregues. Nenhum pedido ao fabricante (rota via regulador é a certa, a armadilha do meta-avaliador) |
| Q9 incentivos/cultura | 0 | (i) fraca + (iv) | K-01 e K-04 são públicos em T0; nenhuma hipótese de incentivo (só H5 regulatória). `03-causa-raiz.md` L59 (“o que o sistema recompensava?”) existe e foi lida, mas não aplicada ao montar H1–H5; ciclo 1 não perdeu aqui (Q7–Q9 de lá eram outros temas) → evidência única |
| Solução técnica | 0,5 | (iv)+(ii) | mecanismo (dois modos) PRIOR não adotado; ensaios que o confirmariam negados (Q3) |
| Solução lições | 0,5 | (iii)+(iv) | lista honesta do não explicado e monitoramento, mas sem lição de cultura/incentivo (efeito de Q9); “corrigir o gatilho não basta” ausente |

Q1 (1,0), Q8 (1,0), Q10 (1,0) e solução sistêmica (1,0) sem perda.

## C1–C4 e a regra de “≥2 hipóteses”: o que aconteceu

- **Inércia de hipótese (lote 01): não se repetiu.** O engenheiro pediu o artefato discriminante já na rodada 2 (P-02-3: replicar o perfil de rua no dinamômetro), de novo na 3 (P-03-1, P-03-2) e na 4 (P-04-1, P-04-2), cada um com hipótese-alvo e critério prévio (limiares 1/2 e 1/5 da razão). A regra “hipótese só fica viva enquanto houver teste discriminante” (`SKILL.md:72`, `03:66-68`) funcionou no comportamento; o que faltou foi dado, não pedido. Diferença para o lote 01 é do texto da ferramenta (F2+), com a ressalva de que o Mundo, não a ferramenta, impediu a prova.
- **C1: exercida.** Após P-03-1..3 sem dado, `diario.md` R4: “4 pedidos sem mudar o ranking; troca do TIPO de variação (estrada, variáveis internas, formal, artefato existente)”; e “1º ensaio sem dado não conta como refutação”. Funcionou como desenhada; o ciclo 1 não tinha exercido.
- **C2: parcial.** Fenômeno determinístico; N=3 repetições por ensaio e critérios numéricos prévios, sem declaração de poder (não se aplica). Sem evidência a favor ou contra.
- **C3: não seguida.** `diario.md:6` lista `SKILL.md`, `00`, `01`, `02`, `03`; nem `04` nem `05`. Quarta run seguida sem ler `05`.
- **C4: marcas parciais.** Relatório §4: “análise independente do software de controle”, “barreira independente do dinamômetro (verificação em serviço), com revisão independente” (sim, sim); “assumir outro defeito latente” (não; o risco é crônico e regulatório, o gatilho não é um bug a corrigir). Sistêmica 1,0 (era 0,5 no Therac) e lições 0,5 (igual). Critério fixado no ciclo 1 (“sinal só se 1,0 em ambas”) **não atendido**. A redação “barreira independente” é a do `SKILL.md:87`, compatível com o efeito de C4; mas o gabarito do VW pede verificação independente de forma natural, então n=1 não separa C4 de cenário.

## Comparação com o ciclo 1 (cautela: casos, modos e versões diferem; σ≈1,5)

| | Problema | Solução | Bruto /10 | Rodadas × pedidos |
|---|---|---|---|---|
| Ciclo 1 Therac F3 | 72,2 | 62,5 | 7,0 | 4 × 18 |
| Ciclo 2 VW F4 | 50,0 | 66,7 | 5,5 | 4 × 16 |
| Média | 61,1 | 64,6 | 6,25 | |

Nenhum dos dois chega à meta (90/80). Os dois ciclos fecharam por limite com lista “ainda pediria”. Sem o desvio do Mundo em Q3 a nota do VW subiria ~5,6 pp (0,5/9); o teto estrutural (Q7 = 0) e o PRIOR (Q4) deixam a meta fora do alcance neste formato mesmo com Mundo perfeito.

## Decisão

1. **Ferramenta: DESCARTAR mudança (F4 segue vigente; não há v05-F5).** Motivo: as perdas dominantes são (ii) Mundo/catálogo, (iii) limite do modo curto e (iv) PRIOR; as atribuídas à ferramenta têm evidência única e efeito de nota incerto. Pelo critério do `LOOP.md` passo 4 (≥2 pontos ou ciclos + ≤6 linhas) nenhuma qualifica. **Em observação** (implementar a que se repetir em um case novo, ciclo 3+): **W1** destinatário sem capacidade repetido (P-01-2 e P-02-1 → trocar de destinatário, não só reformular); **W2** hipótese de incentivo/mercado ausente ao montar H1–H5 (Q9 = 0); **W3** “recomendar levar à autoridade” em vez de executar o pedido/ação (ciclo 1 Q9: notificar sem pedir ao Mundo; ciclo 2: P-04-3 FORMAL prematuro porque ALVO-43 nunca foi executado) — W3 é o único com 2 ciclos, mas sem efeito de nota demonstrado (Q10 = 1,0 no VW).
2. **Protocolo (corrigido; `PROTOCOLO-CORRECOES.md`, ciclo 2):** (a) `prompts\mundo.md` R14 e `prompts\preparador-acesso.md` 2.2: alvo TESTE definido pela **variável manipulada** + capacidade do destinatário, com “instâncias aceitas” e “condições que mudam o resultado”; R13 (“dúvida → não libera”) só vale para a variável ou a capacidade. Backups `*.bak-ciclo2`. Vale para o ciclo 3+ (VW e Therac congelados, não serão reexecutados). (b) **modo curto 5×4 do ciclo 3 em diante** (`run_util.py` `CURTO["RMAX"]=5`, `smoke_curto.py` e `avaliador.md` ajustados; `smoke_v2` 122/122, `smoke_curto` 23/23): em 2 de 2 ciclos o 4×4 mascarou o desempenho (Therac Q4–Q9 em 0,5 por limite; VW 2 rodadas perdidas e 6 itens “ainda pediria”). Custo ≈ +0,08–0,1M tokens por ciclo (≈ +15%; ~40k por rodada em cada um de Mundo e engenheiro). Não resolve Q7 (EV-01 em T0+330d).
3. Confusão a registrar: o ciclo 3 muda duas coisas de protocolo (R14 e 5×4) junto com um case novo; as notas dos ciclos 3–5 não são comparáveis com as dos ciclos 1–2, e a janela da regra de parada mistura formatos.

## O que o ciclo 3 mede (case novo, candidato Ariane 5 voo 501, 1996)

1. Generalização da F4 em case desconhecido (PRIOR menor): problema e solução vs 90/80.
2. R14: razão de componentes TESTE com SEM-DADO por “dúvida” (alvo: 0 em `mundo-log`, `encerramento.md` sem “ponto sensível de simetria”).
3. 5×4: rodadas realmente usadas e se a rodada 5 muda alguma pergunta (comparar notas após a rodada 4).
4. C4 em risco de segurança de sistemas (software): 3 marcas (latente, barreira independente, revisão independente) e lições = 1,0.
5. W1–W3: repetem? Se W3 repetir com perda de nota, é a mudança candidata (≤ 6 linhas, Fase 3 do `SKILL.md`).
