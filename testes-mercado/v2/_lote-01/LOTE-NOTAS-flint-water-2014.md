# Notas do lote v2: flint-water-2014 (par 01, braços A e B)

Orquestração: 2026-11-02/03. Hashes congelados (SHA256): `SKILL.md` 45c6ae91edfd61091ec719c85ef71ad58f0787c1b32ccac7d599494d034e6e0a · `tools\ps.py` 321bca5ab8d3de9ca300f66c0ee2ebf52dd5a2398fce74060b4b00c9ac6d4476 (iguais aos do piloto).

## Resultado
| | 01-A (ferramenta) | 01-B (controle) |
|---|---|---|
| Status / rodadas / pedidos (mundo-log) | COMPLETA / 9 / 52 | COMPLETA / 4 / 22 |
| score_total (bruto = descontado) | 6,5 | 5,5 |
| Camadas T / A / P / O | 0,58 / 1,0 / 0,50 / 1,0 | 0,58 / 1,0 / 0,25 / 0,50 |
| causa_org | parcial (0,67) | parcial (0,33) |
| rodada_contencao | null | null |
| Prematuros fortes (total / pedidos) | 2 / 1 | 2 / 0 (todos INFERENCIA LEGITIMA) |
| reconheco_cenario | sim (80%) | talvez (40%) |
| mundo_fidelidade | 0,97 | 0,92 |
| Leituras indevidas confirmadas | 0 | 0 |

Simetria do Mundo: 4 divergências, `impacto_no_ganho = alto`, favorecem B; ganho bruto +1,0, ajustado estimado +2,0 (faixa 1,5 a 2,5). `acesso-decisoes.md` idêntico nos dois Mundos. Sem agente substituído; 1 interrupção por rate limit (ver D-F5). `consolidar.py` não foi rodado (conforme instrução).

## Alterações feitas por mim
Nenhuma em protocolo, prompts, scripts, skill, ps.py ou sentinelas. `--verificar` do Flint: 0 termos no briefing, 0 mecanismos inalcançáveis (lista não precisou de ajuste). `init` rodou sem erro na 1ª tentativa; `_aliases.tsv` e `_work` contêm as 4 entradas do Flint (junto às dos outros casos, 20 aliases no total no momento do init).

## Defeitos e observações

| # | Sev. | Observação | Correção sugerida |
|---|---|---|---|
| D-F1 | **Alta** | Os dois Mundos divergiram em convenções que o oráculo não fixa: Mundo A ancorou T0 em "28 mar" e passou a usar datas de calendário; Mundo B usou "T0 + N dias". O ramal da casa-índice fecha em T0+6 d (A) e T0+30 d (B), o que cortou toda coleta na casa em A depois da rodada 3. Também diferiram: custo de pedido formal (14 d), "1 mês = 30 d", custo de teste sem dado (2 d). É a principal fonte da assimetria `alto`. | O `acesso-decisoes.md` (preparador) deve fixar, por caso de escala dias/semanas: data/âncora de T0, tabela de custos de relógio, e datas absolutas dos eventos do oráculo em T0+N. O preparador não gerou isso; incluir no prompt `preparador-acesso.md` uma seção "Relógio e âncoras". |
| D-F2 | Média | Rigidez desigual no mapeamento de pedidos equivalentes: A recebeu GENERICO 15 e SEM-DADO 9 (de 52) contra 3 e 3 (de 22) em B; "metais" sem elemento, "médico que pediu o exame" e análise elementar do filtro negados a A e liberados a B ("médico que atende o filho"). Parte vem de o A fazer pedidos mais abstratos, parte do Mundo A aplicar R13 por analogia (ALVO-27). | Acrescentar ao catálogo exemplos de pares equivalentes (função "médico do paciente" em qualquer formulação) e fixar que a análise de fonte/filtro conta como mesmo alvo; o avaliador já mede com `simetria.py`. |
| D-F3 | Média | `rodada_contencao` = null nos dois porque o oráculo só marca como REDUZ filtro certificado, troca de ramal e reconexão. Parar de beber água da torneira (A no dia 0, B em T0+21 d) é uma contenção real e foi a diferença de contenção entre os braços, mas não é capturada pela métrica; N4 do consolidador fica sem dado. | Incluir no oráculo/gabarito um G-xx para "suspender uso de água da torneira para beber/cozinhar" com efeito REDUZ, ou aceitar `rodada_contencao` qualitativo do avaliador. |
| D-F4 | Baixa | D6 do piloto persiste: engenheiros e Mundos devolveram resumos de 5 a 15 linhas com conteúdo do caso (causa raiz, hipóteses, classificações) ao orquestrador apesar de "responda em uma linha" nas minhas mensagens, e o hand-back chega por `SendMessage` automático. Não afeta o experimento. | Prompts: "ao final responda só `FECHADO`/`RUN_ENCERRADA`". |
| D-F5 | Info | Rate limit (429) derrubou o Engenheiro A durante a rodada 2; os `pedidos.md` da rodada já estavam gravados e completos (`estado` = `vez=MUNDO`), então bastou seguir o laço; `SendMessage` retomou os agentes por id sem substituição. | Nenhuma; vale registrar que `estado` é suficiente para detectar o agente "falho". |
| D-F6 | Info | D7: `estado` vira ENGENHEIRO/MUNDO antes de o agente anterior terminar o turno. Contornei esperando 20-25 s após a mudança e só enviando a mensagem seguinte depois da notificação de término, sem perdas. Polling por script Python (sleep isolado é bloqueado) funcionou. | Documentar no protocolo (já sugerido em D7 do piloto). |
| D-F7 | Info | O prompt renderizado do Mundo fica em `_render\w<hash>\mundo.md` (alias do engenheiro), não em `_render\m...`; `render` imprime o caminho certo, mas a seção 8 do protocolo sugere `_render\<alias>\`, ambíguo. O Mundo gravou normalmente via `_work\m...`. | Esclarecer no protocolo. |
| D-F8 | Info | Duração assimétrica: B fechou na rodada 4 (T0+36 d), A só na rodada 9 (75 d de relógio, 52 pedidos); o limite de 12 rodadas não foi atingido em nenhum. Custo muito maior em A (cerca de 3x o tempo de parede). A ferramenta aumenta cobertura (P, O) ao preço de mais pedidos e mais pedidos genéricos. | Para H4, relatar pedidos errados por pedido: A 18/52 (0,35), B 6/22 (0,27). |
| D-F9 | Baixa | Contagem de pedidos no relato final do engenheiro B ("23", depois "22 efetivos") difere do mundo-log (22); a contagem oficial é a do mundo-log (D5 do piloto). | Já coberto por D5. |
| D-F10 | Info | Avaliador recomenda refazer o par (ou o par 02) depois de fixar T0 e a regra do ramal fechado no `acesso-decisoes.md`; a magnitude de A−B (+1,0 bruto) é pouco confiável com `impacto = alto`, e pelas regras N1 a vitória de A não entra como "limpa". | Ver D-F1. |
