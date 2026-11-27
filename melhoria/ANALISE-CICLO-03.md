# Análise do ciclo 3 (Ariane 5 voo 501, ferramenta F4, run 33-A, modo curto 5×4)

**Função:** atribuir cada perda de nota a ferramenta (i), Mundo/catálogo/protocolo (ii), limite do modo curto (iii) ou ruído/recordação do cenário (iv) (`LOOP.md` passo 3). Notas: problema 77,8% (7,0/9), solução 83,3% (3 componentes; contenção n/a no mapa do preparador). 5 rodadas, 20 pedidos (ACERTADO 8, GENERICO 8, SEM-DADO 2, DESTINATARIO-ERRADO 1, ACAO-NAO-COBERTA 1), fechou por limite, T0+22,5d; `reconheco_cenario` sim 80% (primeiro case desconhecido da ferramenta, ainda assim famoso). Fontes: `testes-mercado\v2\ariane-5-voo-501\{avaliacao-curta-33.md, meta-avaliador.md, acesso-decisoes.md, run-33-A\eng\{diario,relatorio-final}.md, run-33-A\_mundo\{mundo-log,encerramento}.md}`.

## Perdas e atribuição

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q2 memória dos SRI (exceção, operação, variável) | 0,5 | **(i)** + (iii) | P-01-4 pediu "exame dos equipamentos recolhidos" (ALVO-21, inspeção física: Mundo correto) e P-03-1 "decodificar o padrão do barramento"; ambos SEM-DADO. `diario.md` R2: "exame de destroços sem dado: não repetir agora"; relatório §8: "não pedi... novo pedido de exame de destroços (esperava substituir pela bancada)". Abandonou um alvo discriminante sem trocar a forma (ler o registro interno/EEPROM do equipamento recuperado, sinônimos aceitos). A EEPROM só apareceu em R-05-3 (rodada 5), tarde demais |
| Q6 política de proteção/exceções, por que BH sem proteção | 0,5 | **(i)** + (iii) | P-04-3 foi CONSULTA sem pedir inspeção do código (ALVO-28 é TESTE: auditoria do código focada em conversões); nunca reformulado como inspeção nem como FORMAL à especificação (ALVO-33, D-06). Só R-05-3 (rodada 5) entregou "exceção ⇒ parar o processador". Sem a rodada 5 esta pergunta cairia a ≤0,5 provavelmente 0 |
| Q7 base da herança, requisitos e trajetória | 0,5 | **(i)** | D-10/E-05/E-06/D-07 estão em ALVO-33/34 (formal, +10d). P-02-3 e P-04-4 pediram especificação e "quem decidiu" como ARTEFATO/CONSULTA informal: SEM-DADO/GENERICO. **FORMAL = 0 em 20 pedidos**. Relógio permitia: formal na rodada 3 (T0+6,5d) chegaria em T0+16,5d |
| Q9 organizacional | 0,5 | **(i)** + (ii) fraca | hipótese certa (H5 reuso sem revalidar) desde a rodada 3, sem evidência. F-08/F-09/G-06 em ALVO-43 (atas, formal): pedido duas vezes informal (P-03-4 ARTEFATO, P-05-4 CONSULTA ao "qualquer um"), nas duas SEM-DADO/GENERICO, sem trocar nível. G-03/G-04/G-06/G-08 são parcialmente RECONSTRUÍDO (fonte) |
| Solução sistêmica | 0,5 | **(i)** por Q7/Q9 + (iv) | faltaram equipe de qualificação, autoridade entre parceiros, revisores externos: dependem dos fatos organizacionais não obtidos. Presentes: revisão independente, critério de reuso, registro de decisões |

Sem perda: Q1, Q3, Q4, Q5, Q8, Q10, solução técnica (1,0) e lições (1,0).

### O que o Mundo/catálogo fez (e a questão I-12/I-05/I-11)

- **P-04-2 e P-05-1 (SEM-DADO, `mundo_assimetria_suspeita`).** Causa: **(ii) catálogo + Mundo, não a ferramenta**. `acesso-decisoes.md` ALVO-30 diz "perfil do lançador anterior (o oráculo não cobre bancada com esse perfil: sem dado)", mas I-05 e I-11 (oráculo) e ALVO-29 dão o resultado do software real do SRI com o envelope anterior (E-04, BH 25 a 40% do limite, sem exceção), e ALVO-29 aceita "qualquer ambiente que execute o código real do SRI". A variável manipulada (trajetória aplicada ao código real) é a mesma. O `encerramento.md` item 5 admite que "a leitura via ALVO-29 (E-04) foi descartada por R13". **O R14 foi aplicado nos demais pedidos mas não aqui**: o texto explícito do catálogo venceu o R14. P-05-1 (velocidade escalada, valor intermediário) é defensável como SEM-DADO. Contagem do alvo do ciclo 3 (TESTE com SEM-DADO por dúvida): 1 de 4 componentes TESTE (P-04-2); dos demais `duvida -> nao libera` (P-01-1, P-01-2, P-02-3, P-05-2) nenhum é TESTE com variável igual. **Efeito na nota: nenhum** (Q3 = 1,0; o avaliador deu 1,0 com controle negativo sem dado, mas a evidência de negativo ficou ausente e o relatório declara "sem controle negativo"). Corrigido no protocolo (abaixo).
- **I-12 como NEUTRA: classificação incorreta.** O oráculo rotula I-12 (suspender a campanha do V502) como CESSA a exposição; a regra 74 do `preparador-acesso.md` manda marcar via EXPOSICAO quando o oráculo tem a ação CESSA/REDUZ; o preparador usou a regra 73 (dano "real em curso") e normalizou NEUTRA, avisando em Notas que o avaliador poderia trocar. A campanha seguinte estava em preparação (exposição ainda possível), logo CESSA/EXPOSICAO era a leitura coerente. **Reclassificada para fins de sensibilidade, não no placar:** contenção entra como 4º componente = 1,0 (congelamento + critério de retirada + preservar memórias; Q10 = 1,0), solução = (1,0+1,0+0,5+1,0)/4 = **87,5%**. O placar mantém **83,3%** (conservador: a reclassificação é posterior ao teste e favorável; ambos ≥ 80, a decisão de parada não muda). Mundo: P-01-1 ("congelamento até a comissão liberar") virou ACAO-NAO-COBERTA porque não condiciona à correção da causa; com AC-12 CESSA essa fronteira precisaria de critério objetivo (como a tabela AC-03/AC-04 do Therac). Correção de regra no `preparador-acesso.md` (desempate 73 × 74).
- **Lista tratada como 1 componente (R6): repetiu no ciclo 2 e no 3** (`encerramento.md` item 1: P-02-3, P-03-4, P-04-3, P-04-4, P-05-2/3/4). Pelo critério fixado no `PROTOCOLO-CORRECOES.md` (ciclo 2), acrescentado o parágrafo ao R6 do `mundo.md`.
- Resto: Mundo sem invenção; P-02-2 entregou H-09 pelo "Resulta em" (generosidade menor). Incidente operacional de `turnos.md` sem efeito.

## C1–C4 e W1–W3

- **C1** (trocar o tipo de variação após negativo sem dado): exercida em P-05-1 (`diario.md` R5: "teste negativo sem dado não conta como refutação; troco o tipo de variação (escala de um fator)"); bom comportamento, o Mundo é que não deu dado.
- **C2** (N e poder): declarados onde se aplica: "N=3 por teste, poder declarado (detecta só taxas >~60%)", critérios fixados antes (rodada 4); observação 5 do avaliador: "forçou controle negativo e declarar poder".
- **C3** (`05` lida): **não seguida pela 5ª run seguida** (`diario.md:6` lista `SKILL.md`, 00, 01, 02, 03, seletor; nem `04` nem `05`). O conteúdo útil entrou porque está inline (regra dos três aparece em `SKILL.md`/`03`).
- **C4** (3 marcas): **barreira independente do SRI** (relatório §4) sim; **revisão independente de projeto, software e risco** sim; **"outro defeito latente"** presente como item não explicado ("se há outros defeitos latentes: assumo que sim, não investigado", §5), sem plano de busca. Lições 1,0 (era 0,5 no Therac e no VW); sistêmica 0,5 (era 1,0 no VW, 0,5 no Therac). Critério "1,0 em ambas" não atendido; sinal fraco a favor nas lições (n=2 após a C4, com barreira/revisão independente nos dois; não separa efeito do cenário).
- **W1** (destinatário/nível sem capacidade repetido): **repetiu** e ficou mais claro: 4 de 20 pedidos repetem alvo formal/atas sem mudar destinatário/nível (obs. 3 do avaliador), mais o abandono do exame de destroços; ciclo 2: P-01-2 e P-02-1. 2 ciclos, vários pontos: **qualifica** (mudança F5).
- **W2** (hipótese de incentivo ausente): não se aplica a Ariane (sem mercado/incentivo); H5 organizacional foi montada a partir da rodada 3. Sem evidência nova; segue em observação para o Takata (incentivos de custo e pressão regulatória).
- **W3** (recomendar em vez de executar a entrega à autoridade): **não repetiu** com perda (Q10 = 1,0, ACAO P-01-1 executada na rodada 1). O padrão vizinho do ciclo 3 é o oposto: nunca escalar a FORMAL. Absorvido pela F5.

## 5×4 e R14

- Rodada 5: entregou R-05-3 (política de exceção), base de Q6 (0,5). Sem ela Q6 cairia (estimativa +5,6 pp no problema); 6 itens "ainda pediria". Reforça a escolha do 5×4; o 6º round não foi testado.
- R14: SEM-DADO por dúvida em TESTE = 1 (P-04-2) por conflito catálogo × R14 (acima); R14 em si funcionou (P-02-1 libera "A-04/B-01" pelo objeto, P-04-1 aceita a injeção eletrônica como instância).

## Comparação com ciclos 1–2 (cautela: casos, modos e versões diferem; 5×4 e R14 mudaram; σ≈1,5)

| | Problema | Solução | Bruto /10 | Rodadas × pedidos |
|---|---|---|---|---|
| Ciclo 1 Therac F3 (4×4) | 72,2 | 62,5 | 7,0 | 4 × 18 |
| Ciclo 2 VW F4 (4×4) | 50,0 | 66,7 | 5,5 | 4 × 16 |
| Ciclo 3 Ariane F4 (5×4) | 77,8 | 83,3 (87,5 com I-12 CESSA) | 8,0 | 5 × 20 |
| Janela (1–3) | 66,7 | 70,8 | | |

Primeira solução ≥ 80; problema ainda 12,2 pp abaixo de 90. Comparável apenas como tendência: parte do salto é caso (cadeia técnica curta e causa única bem documentada), 5×4 (+1 rodada) e PRIOR (reconhecimento 80%, teto 0,5 na maioria das respostas só de PRIOR, mas aqui a evidência do Mundo cobriu Q1/Q3/Q4/Q5/Q8).

## Problema < 90%: o que o perde e se a ferramenta sana

Q2, Q6, Q7, Q9 em 0,5 (2,0/9 = 22,2 pp). Todas dependem de **pedido que não escalou nível/forma** após SEM-DADO (informal → FORMAL; consulta → inspeção; exame genérico → leitura do registro interno): **sanáveis pela ferramenta** em tese até 94,4% (Q7+Q9+Q6) ou 100% com Q2; limites reais: relógio (formal +10d exige pedir até a rodada 3–4), PRIOR (teto 0,5) e G-xx parcialmente reconstruídos. Não sanáveis: nenhuma estrutural neste case (diferente do VW, Q7 = 0 por recall em T0+330d).

## Decisão

1. **Ferramenta: IMPLEMENTAR uma mudança, ID C5 (F4 → F5), só `SKILL.md` Fase 3, bullet "Pedidos com custo" (+3 linhas):** "sem dado" pede mudança de destinatário, nível ou forma no MESMO alvo (conversa → inspeção/teste/documento; informal → FORMAL com prazo; outra função); documento/ata/registro/código negado no informal escala a FORMAL ("existe? há alternativa informal?" vale uma vez); alvo discriminante não é descartado sem trocar um desses três. Critério do `LOOP.md` passo 4: atribuída à ferramenta (i), repetida em ≥ 2 pontos (P-02-3, P-03-4/P-05-4, P-04-3, P-04-4, abandono do exame; W1 do ciclo 2) e ciclos, correção de 3 linhas. Backup: `ferramenta-versoes\v04-F4\` (antes) e `v05-F5\` (depois, com `HASHES.txt`): SKILL.md `08e190c2…9e577`, `ps.py` idêntico (8962b3e8…). Teste novo `test_f5_sem_dado_pede_mudanca_na_skill`; suíte 92 testes, 1 falha ambiental (a mesma sessão residual em `sessoes\`). **Como medir no ciclo 4 (Takata):** (a) pedidos que repetem alvo+destinatário+nível após SEM-DADO ou DESTINATARIO-ERRADO (linha-base ciclo 3: 3 alvos, 4 pedidos; meta 0); (b) FORMAL ≥ 1 quando o alvo é documental e o informal já foi negado (linha-base: FORMAL = 0); (c) perguntas organizacionais/processo (análogas a Q7/Q9) ≥ 0,5 por evidência obtida. Falsificada se (a) ≥ 2 ou (b) = 0 com alvos documentais negados.
2. **W3 descartada** (não repetiu com perda); W2 em observação para o Takata.
3. **Protocolo (corrigido; `PROTOCOLO-CORRECOES.md`, ciclo 3):** `mundo.md` R14 (oráculo prevalece sobre o catálogo para "sem dado" de valor coberto por E-/I-nn) e R6 (lista de conteúdos do mesmo artefato é decomposta); `preparador-acesso.md` 2.2 (procurar cobertura nos fatos e alvos irmãos antes de "oráculo não cobre") e desempate 73 × 74 para CESSA/EXPOSICAO. Backups `*.bak-ciclo3`. Ariane e catálogos antigos congelados. `smoke_v2` 122/122, `smoke_curto` 23/23.
4. Confusão a registrar: o ciclo 4 muda a ferramenta (F5) **e** dois prompts de protocolo junto com um case novo; efeitos de F5 e dos prompts não se separam. Aceitável: F5 é medida por (a)–(c), que dependem do comportamento do engenheiro; os prompts, por `mundo_assimetria_suspeita` e contagem de SEM-DADO por dúvida.

## O que o ciclo 4 mede (Takata, airbags com infladores de nitrato de amônio)

1. Efeito da F5: métricas (a)–(c) acima, em case com camadas técnica/processo/organizacional/regulatória e incentivos de custo (W2).
2. Contenção: se o oráculo do Takata rotula ações CESSA/REDUZ sobre exposição ainda possível (veículos em uso, recall), o mapa deve tê-las (desempate 73 × 74) e a contenção volta como 4º componente.
3. Mundo: SEM-DADO por dúvida em TESTE = 0; listas decompostas.
4. C4 de novo (3 marcas), C3 (`05`), generalização em case desconhecido (problema ≥ 90 / solução ≥ 80).
