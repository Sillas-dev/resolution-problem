---
id: 2026-11-02-001
titulo: "Fluxo anomalo de ordens automaticas no inicio do pregao"
criado: 2026-11-02
fase: 6
status: em-teste
dominio_cynefin: Caótico,Complicado
modo: incidente
contencao: concluida
tags: []
---

# Fluxo anomalo de ordens automaticas no inicio do pregao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- -->
[fato, briefing] Roteador automatico de ordens despeja no mercado volume muito acima do justificado por pedidos de clientes; varias acoes com precos/volumes estranhos; conta interna de posicoes temporarias cresce sem parar e passou do limite; mesa e bolsa ligando; fluxo continua; origem desconhecida. Relogio de abertura: T+3 min.

## Contexto
- Quem é afetado:
- Onde acontece:
- Quando começou / frequência / padrão no tempo:
- Impacto (tempo, dinheiro, saúde, relação, risco...):
- Urgência / prazo:
- O que já foi tentado (e o que aconteceu):
- Evidências e dados disponíveis:
- Quem decide / esfera de influência do usuário:
- Soluções flutuantes (ideias que já chegaram prontas):
- Casos parecidos já resolvidos (`ps.py casos`):

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? |
|---|---|---|---|---|---|
| [contencao] Copiar logs/estado e suspender envio de NOVAS ordens do roteador automatico (todas as instancias) + cancelar ordens abertas dele; sem liquidar posicao nem reiniciar | T+3 (pedido P-01-1, rodada 01) | comando do incidente / ops de TI | Pode deixar posicao aberta sem gestao e clientes sem roteamento automatico; reverter religando o envio | Causa entendida e correcao validada em ambiente controlado | Pendente: taxa de ordens ~0 e conta interna estavel |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T+0 a T+3 | Inicio do pregao; sintomas ja presentes | briefing | [fato] |
| T+3 | Contencao pedida | rodada 01 | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Logs e estado do roteador (ordens, abertas, posicoes, config em memoria) | instancias do roteador | ops de TI | Perda em reinicio/rotacao | Pedido em P-01-1 |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
|  |  |  |  |  |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado): caotico (agir/estabilizar) + complicado (diagnostico depois) [hipotese]
- Partes do problema em domínios diferentes:
- Zona Stacey (clareza do que se quer × certeza de como fazer):
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?: SIM; ops de TI/comando; suspensao do envio e reversivel
- Modo de ação decorrente: incidente, contencao primeiro
- Métodos propostos para o percurso: contencao+pre-mortem, linha do tempo, o que mudou, FTA, barreiras [complementar — fora da base]; hipoteses paralelas

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
|  |  |  |

### Declaração de necessidade
Esperavamos fluxo de ordens proporcional aos pedidos de clientes; aconteceu fluxo 8-9 mi acoes/min por servidor anomalo e posicao crescendo na conta interna; lacuna: sem controle bloqueante.
<!-- "Buscamos X para alcançar Z, medido por W." Uma frase, sem solução embutida. -->

### Must-have / Nice-to-have
<!-- Requisitos que qualquer solução precisa atender × desejáveis. Baseados em evidência, não em suposição. -->

### Métrica e baseline
<!-- Como saberemos que melhorou? Valor atual (antes) medido ou estimado, COM NÚMERO e de onde vem. Investigação/retrospectiva (sem indicador a melhorar): "Esperávamos X; aconteceu Y; lacuna Z" + dados disponíveis + quem recebe a conclusão. Evento raro: use proxy de exposição como denominador. -->

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
<!-- Método(s) + justificativa de uma linha + se o usuário trocou. Ver references/seletor-de-metodos.md -->

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Mantenha ≥ 2 hipóteses vivas. "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Mudanca recente com versao/config desigual entre instancias | versoes/config diferentes; mudanca na ultima noite | todas iguais, sem mudanca | comparar versao/config por servidor | equipe de implantacao; inventario | interno, min | A | aberta |
| H2 Laco de realimentacao: ordens-pai nao refletem execucoes, roteador reenvia sem limite | muitas ordens-filho por ordem-pai; estado da pai inalterado | razao envio/execucao coerente | contar filhos por pai no log | logs do roteador | interno, min | A | aberta |
| H3 Entrada anormal (volume/teste/duplicacao) amplificada | origem das ordens-pai fora do normal | origem = clientes em volume normal | ordens recebidas por origem vs historico | logs/painel | interno, min | M | aberta |
| H4 Barreiras pre-envio ausentes/so alertam (explica o escape) | limites so alertam / desligados | limites bloqueantes ativos | perguntar a risco | risco/controles | interno, min | A (escape) | aberta |
| H5 Degradacao de acks/dados de mercado induz reenvios | latencia de ack alta | acks normais | latencia por minuto | gateway | interno, min | B | aberta |

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
- Mecanismo de nao parada do codigo antigo; tamanho da posicao; hora exata do inicio; maquinas fora dos 8; estado de reinicio (ver relatorio secao 5).
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->

### Causa-raiz adotada
- Ver relatorio-final.md secao 2 (camadas: tecnica, logica, processo, barreiras, deteccao).
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados

### Decisão (perseverar / pivotar / parar)

## Fase 6 — Reter e aprender (R)
### Monitoramento
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Contencao efetiva T+10/T+16; causa em relatorio-final.md.

### Lições

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
<!-- -->
- T+3 · Fase 0-2 · Aviso (Fase 2): declaracao/metrica/baseline ausentes; risco: nao medir melhora. Decisao: Fase 2 retroativa apos contencao; baseline (taxa de ordens/min, posicao da conta interna) sera pedido em P-01-3. Decisao registrada.
- T+3 · Fase 1 · Modo incidente, contencao=ativa; decisao: suspender envio do roteador (reversivel), preservar logs antes, sem liquidar posicao as cegas.
- T+3 · Fase 3 · Aviso: hipotese unica/causa sem camadas evitado com 5 hipoteses paralelas; decisao: manter >=2 vivas ate evidencia.
- T+8 · Fase 3 · Aviso: tendencia a causa unica (servidor com build antigo); decisao: manter camadas separadas (mecanismo H6, processo H7, barreiras H4). Contencao: derrubada por processo em 8 servidores (sem botao unico), efetividade a confirmar em T+10; sem liquidar posicao ate P-02-6. Fatos: smars-08 unico com build antigo (R-01-4), anomalo (R-01-3); PMON nao bloqueia (R-01-5).
- T+11 · Fase 3 · Contencao efetiva (fluxo cessou T+10); decisao: nao reverter builds, manter roteador parado, cancelar ordens abertas e comunicar bolsa/regulador (fora da esfera, FORMAL). Aviso: mecanismo H6 ainda [hipotese]; decisao: confirmar com P-03-1/-2 antes de adotar.
- T+19 · Fase 3 · Contencao verificada (ordens abertas zero T+16, execucoes cessaram). Decisao: roteador permanece parado; religar so apos P-04-5 (estado recuperado) e criterio de retirada. Aviso: mecanismo H6 ainda [hipotese forte], decisao: buscar codigo-fonte (P-04-1).
- T+22 · Fase 3 · Aviso: baseline numerico da posicao indisponivel (R-03-4, R-04-3); decisao: seguir e registrar lacuna. Evidencia nova: 97 mensagens "Power Peg disabled" pre-abertura sem triagem (R-04-2).
- T+27 · Fase 6 · Fechamento mínimo; avisos pendentes do ps.py check (baseline numerico, tabela de camadas no arquivo da sessao, Fases 4/5/6 detalhadas, monitoramento) · decisao: camadas e solucao estao em relatorio-final.md; Fases 4-6 nao detalhadas na sessao por limite do experimento (validacao seria por pedidos TESTE, nao realizada).
