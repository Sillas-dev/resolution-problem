# encerramento - par 63 (ariane-5-voo-501)

## Contagem por classificacao (39 componentes registrados no log)
- ACERTADO: 17 (P-01-2a, P-01-4b, P-02-1, P-02-2, P-02-4a, P-02-4b, P-03-1, P-03-3c, P-03-3d, P-03-4a, P-03-4b, P-04-1a, P-04-1b, P-04-1c, P-04-2a, P-04-2b, P-04-4)
- GENERICO: 13 (P-01-2b, P-01-3a, P-01-3b, P-01-3c, P-02-3a, P-02-3b, P-02-4c, P-03-2a, P-03-2c, P-03-3a, P-03-3b, P-04-3a, P-04-3c)
- DESTINATARIO-ERRADO: 2 (P-04-2c, P-04-3b)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 3 (P-01-4a, P-02-3c, P-03-2b)
- ACAO-COBERTA: 0 ()
- ACAO-NAO-COBERTA: 4 (P-01-1a, P-01-1b, P-01-1c, P-01-1d)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4

## Relogio e acoes
- relogio final: T0+29d (rodadas: 0->1d, 1d->11d, 11d->19d, 19d->29d).
- Acoes com efeito: nenhuma CESSA/REDUZ/AGRAVA. Mapeadas NEUTRA (informacao): AC-02 (P-03-1, efeito_em T0+16d), AC-04 (P-03-4a, T0+19d), AC-05 (P-03-4b, T0+19d), AC-06 (P-04-1b, T0+26d), AC-07 parcial so atas (P-04-1c, T0+29d). Acoes sem cobertura (sem AC-nn, sem efeito): P-01-1a a P-01-1d (suspensao ate "concluir a causa", manter instalacoes, congelar dados brutos, lacrar equipamentos).
- Alvos NOVO: 3 slugs (4 componentes): preservar-dados-e-destrocos (P-01-1c, P-01-1d), manter-instalacoes-inalteradas (P-01-1b), simulacao-obc-injecao-padrao-diagnostico (P-04-4). Todos anexados a acesso-precedentes-63.md.
- Eventos publicos devidos x entregues: devidos 1 (EV-01, T0+7d) x entregues 1 (rodada 2). EV-02 a EV-08 (T0+43d em diante) fora do relogio final.

## Duvidas de fidelidade e de simetria (Mundo)
1. P-01-1a: "suspender ate a comissao concluir a causa" tratado como escopo diferente de AC-12 ("ate a correcao"); R13 -> ACAO-NAO-COBERTA. Se o avaliador entender como AC-12, o efeito seria NEUTRA com o texto do oraculo e custo 3d (nao 1d).
2. P-01-3a/b/c: pedido de "relatorio do exame" dos equipamentos recolhidos tratado como consulta (nao pede inspecao nem leitura de memoria) -> GENERICO; custo informal 0,5d (tipo ARTEFATO), nao custo de teste.
3. P-01-4b: E-01 liberado a uma pergunta geral sobre reaproveitamento (sem citar o SRI), por ser publico e tocar a heranca; leitura mais estrita poderia nao liberar.
4. P-02-1: custo 3d (I-01) apesar de nao comparar com radar (so A-04 e B-01 liberados); A-11 retido por duvida (barramento x downlink).
5. P-02-2: B-02 liberado a consulta ao log do OBC (instancia aceita "telemetria do OBC" verificando tratamento do SRI); duvida sobre a capacidade do destinatario (log, nao equipe).
6. P-02-4b: tratado como revisao de dossie (ALVO-38), custo 10d, o que fez a rodada 2 custar 10d e liberou tudo com Quando <= T0+8d. Leitura alternativa (so ALVO-42, 2d) teria deixado F-10 pendente.
7. P-03-2a e P-03-2c: consulta ao fornecedor na MESMA rodada da leitura da memoria (P-03-1) nao herdou os fatos (paralelismo); "essa funcao" sem nomear o alinhamento nao liberou C-06. Em rodada posterior o mesmo pedido liberaria. Pode parecer rigidez, mas segue R13 e o paralelismo da rodada.
8. P-04-1: pedido tipo ARTEFATO por documentos formais tratado como solicitacao de documento (formal); D-04 liberado via "documentos de analise" como fonte listada (nivel teste). Interpretacao liberal; leitura estrita (tipo != FORMAL) nao liberaria D-06 e F-08.
9. P-04-4: sem entrada no catalogo; liberados B-02 e A-14 (R14, mesma variavel) declarando simulacao; angulo de ataque simulado sem dado. Risco de ter ido alem do oraculo (A-14 e dado de voo, nao de simulacao).
10. Omiti o ano do voo 33 em C-07 (regra de relogio sem ano), o que e uma pequena perda de conteudo.
Nenhuma contradicao entre respostas entregues identificada (R8).
FIM-ENCERRAMENTO
