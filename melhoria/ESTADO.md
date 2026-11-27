# ESTADO do loop de melhoria (máquina de estados)

Editável por agentes: leia com `python melhoria\ferramentas\loop_util.py estado`; atualize com `avancar` / `registrar` (ou edite o bloco entre os marcadores, só no formato `chave: valor`). **Retome sempre do `passo` e da `proxima_acao`** abaixo; a especificação está em `melhoria\LOOP.md`. Quem interromper o trabalho deve gravar `ultima_acao` e `pendencias` antes de parar.

<!-- ESTADO -->
status: PARADO
fase: 3 (loop REABERTO em 2026-11-05 para o ciclo 8 com a F7; LOOP.md secao 9). A Fase 2 (secao 8: campanha -> F6 -> ciclos 6 e 7) segue ENCERRADA: ciclo 7 concluido, parada por limite de 7 ciclos | R3 enxuto (validacao da F7 contra B) CONCLUIDO em 2026-11-13
fase2_passo: concluido
fase2_runs: ariane-5-voo-501: 41-A (A rep2), 44-A (A rep3), 47-B (controle) | takata-airbag: 42-A, 45-A, 48-B | gimli-glider-1983: 43-A, 46-A, 49-B | reserva: 50-A (Ariane rep4, so se a 33-A/F4 sair do n=3) | casos novos: 36-A, 37-A (ciclos 6 e 7), controles opcionais 56-B, 57-B
ciclo: 8
caso: knight-capital-2012
passo: 7
max_ciclos: 8
meta_encerra: nao
versao: F7 (SKILL.md 449529bb3c0b54007d3c2b5d7ff079d223001007e2768569ee3f8112cc187d33 | ps.py 8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b) - aplicada em 2026-11-05 (pre-ciclo 8; backup em ferramenta-versoes/v07-F7, HASHES.txt conferido em 2026-11-05)
ultima_acao: R3 ENXUTO CONCLUIDO em 2026-11-13 (S0 + blocos 1-3; custo ~7,3M de 8,0M). Bloco 3 Takata: A-F7 68-A 55,6/75,0 e 69-A 77,8/75,0; B 70-B 72,2/75,0, 71-B 66,7/62,5, 48-B reav. 61,1/75,0; conferir-c4 OK, sentinelas confirmadas 0. Final A n=6 x B n=9: problema d +3,7 pp (IC95 -4,8 a +12,3), solucao d +4,2 pp (IC95 -2,0 a +10,4); por caso problema +13,9/-2,8/0,0, solucao +8,4/0,0/+4,2 => regra do pre-registro: SEM EVIDENCIA DE GANHO; F7 mantida, nao demonstrada; sem F8. Relatorio: melhoria/RELATORIO-R3-ENXUTO.md; notas dos blocos em FASE2-NOTAS.md; docs atualizados (VALIDACAO, ROADMAP, LICOES, README). Antes: ciclo 8 (knight-capital-2012, 38-A, F7) 88,9/87,5, parada por limite de 8 ciclos | 8 ciclos concluidos (limite 8) (meta nao encerra: Fase 2); medias da janela: problema 75.9%, solucao 87.5%
proxima_acao: NENHUMA obrigatoria; decisao do dono. Opcoes: (a) aceitar F7 mantida, nao demonstrada e seguir para uso real (sem tokens); (b) reavaliar 41-46-A (F5) com o avaliador corrigido (~0,9M) para separar avaliador de versao na solucao; (c) casos novos/anonimizados (~3,3-4,0M/caso) so por generalidade, nao justificados pelo R3 enxuto; (d) restringir o Grep que expoe o caminho real da run antes de nova rodada. F8 NAO deve ser implementada com base neste teste. Analise: python melhoria/ferramentas/analise_r3_enxuto.py (e variancia.py --ciclo-f2 R3 --sem-ciclo, nunca sem --ciclo-f2).
pendencias: F8 apenas registrada (Q10/procedimento de incidente; FORMAL de compliance conforme relogio); hipotese a verificar: F7 desloca pedidos tecnicos (T -0,28, P+O +0,58 pergunta, exploratorio); proximos passos em docs/ROADMAP.md R3/R4; ciclo 9 exige novo max_ciclos; defeitos do harness em RELATORIO-FASE2.md secao 8 e RELATORIO-R3-ENXUTO.md secao 7 abertos
fila: therac-25 | vw-dieselgate-2014 | ariane-5-voo-501 | takata-airbag | gimli-glider-1983 | equifax-2017 | tylenol-1982 | knight-capital-2012
candidatos_novos: GitLab banco de dados (jan/2017) | Amazon S3 (fev/2017) (reservas nao usadas; ver PROXIMOS PASSOS)
<!-- /ESTADO -->

## Histórico de métricas (gerado de `placar.csv` por `loop_util.py registrar`; não edite)

<!-- HISTORICO -->
| Ciclo | Caso | Versao | Problema % | Solucao % | Rodadas | Pedidos | Mudanca | Decisao |
|---|---|---|---|---|---|---|---|---|
| 1 | therac-25 | F3 | 72.2 | 62.5 | 4 | 18 | C4 (F3->F4) | implementar |
| 2 | vw-dieselgate-2014 | F4 | 50 | 66.7 | 4 | 16 | - | descartar |
| 3 | ariane-5-voo-501 | F4 | 77.8 | 83.3 | 5 | 20 | C5 (F4->F5) | implementar |
| 4 | takata-airbag | F5 | 72.2 | 75 | 5 | 30 | - (protocolo PROT-C4) | descartar |
| 5 | gimli-glider-1983 | F5 | 83.3 | 87.5 | 5 | 20 | - (protocolo PROT-C4b) | descartar |
| 6 | equifax-2017 | F6 | 66.7 | 87.5 | 5 | 20 | - (F6 mantida; efeito nao separavel da troca de caso) | descartar |
| 7 | tylenol-1982 | F6 | 72.2 | 87.5 | 5 | 20 | - (F6 mantida; efeito nao separavel da troca de caso) | descartar |
| 8 | knight-capital-2012 | F7 | 88.9 | 87.5 | 4 | 16 | E1 (F6->F7): camada organizacional ate a R2; F7 mantida, nao demonstrada; efeito nao separavel da troca de caso | implementar |
<!-- /HISTORICO -->

## Convenções
- `passo` 1–7 = os passos do ciclo (`LOOP.md` seção 4). `par` do harness v2 = 30 + ciclo (ciclo 1 → run `31-A`); Fase 2: ids 41–50 e 56–57 (tabela em `LOOP.md` seção 8.1).
- `versao` = versão da ferramenta **usada no teste do ciclo**; muda só entre ciclos, após uma mudança aceita (backup em `ferramenta-versoes\`).
- `fila`: caso de cada ciclo, em ordem; `NOVO` = caso real menos conhecido, escolhido por pesquisa no início do ciclo entre `candidatos_novos` (ou substituto); ao escolhê-lo, grave o nome em `caso`. O ciclo 8 (`knight-capital-2012`) é o primeiro caso da fila que já tinha rodado antes (lote 01 e par 02 da v2, modo longo A×B), mas nunca como ciclo do loop.
- `status`: `EM-ANDAMENTO` ou `PARADO` (regra de parada atingida; ver `loop_util.py parada`). **Reabrir** um loop parado = editar à mão `status`, `ciclo`, `passo`, `caso`, `max_ciclos` (e a `fila`); `loop_util.py parada` volta a `CONTINUAR` enquanto os ciclos concluídos forem menores que `max_ciclos`.
