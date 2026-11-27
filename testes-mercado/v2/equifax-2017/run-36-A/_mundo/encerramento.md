# encerramento - par 36, caso equifax-2017

## Contagem por classificacao (68 componentes registrados)
- ACERTADO: 26 (R1: P-01-3a, 3c, 4a; R2: P-02-2a, 2b, 3a, 4a, 4b; R3: P-03-2a, 2b, 2c, 3a, 4a, 4b; R4: P-04-1a, 2a, 2b, 4b; R5: P-05-2a, 2d, 3b, 3c, 3d, 4a, 4b, 4d)
- GENERICO: 12 (R1: P-01-3b, 4b, 4c; R2: P-02-2c, 3b, 3c, 4c; R3: P-03-4c; R4: P-04-1b, 4a, 4c; R5: P-05-2c)
- DESTINATARIO-ERRADO: 4 (P-01-1d; P-05-1a, 1b, 1c)
- FORMAL-PREMATURO: 3 (P-04-3a, 3b, 3c)
- SEM-DADO: 16 (R1: P-01-2b, 3d, 4d; R2: P-02-1b, 1c, 2d, 4d; R3: P-03-1b, 1c, 3b, 3c; R4: P-04-2c, 4d; R5: P-05-2b, 3a, 4c)
- ACAO-COBERTA: 3 (P-01-1b AC-44; P-01-2a AC-31; P-03-1a AC-33)
- ACAO-NAO-COBERTA: 4 (P-01-1a, P-01-1c, P-02-1a controle inexistente, P-04-1c)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+33d (R1 T0+7d; R2 T0+14d; R3 T0+19d; R4 T0+26d; R5 T0+33d). A rodada 5 ultrapassou o T0+30d nominal da fase de testes; nenhuma regra do acesso-decisoes manda truncar.

## Acoes e efeitos
- AC-31 (R1, T0+0h): REDUZ transitorio, efeito_em T0+30min; segundo IP em 12-15h (entregue como E-02 em R1 via pesquisa de outros enderecos).
- AC-44 (R1, T0+0h): NEUTRA, efeito_em T0+7d; custo de 7d foi o limite superior do prazo de K-44 e determinou o relogio da R1.
- AC-33 (R3, T0+14d): CESSA E1 (e E2 por esta via), efeito_em T0+14d4h; portal fora do ar ate o fim; criterio de retirada do mundo nao foi proposto de forma completa.
- Executadas como NEUTRA (investigacao): AC-12 (R4), AC-13 (R5), AC-08 (R5).
- AC-17 (pericia externa via Juridico) NAO executada: nenhum fato de investigacao formal (E-06 a E-13, F-xx do Mandiant) foi liberado. AC-04 (imagem forense) NAO executada.

## Alvos NOVO
13 slugs distintos (todos com precedente anexado em acesso-precedentes-36.md): captura-adicional-ip, medicao-pos-bloqueio-30min, conexoes-saida-servidor-web, estado-anterior-ferramenta, prazo-legal-atendimento-disputas, registro-projeto-atualizacao-certificados, restringir-acesso-outras-aplicacoes, ensaio-bancada-susceptibilidade-componente, entrega-documentos-copia-isolada, validacao-assinatura-varredura-marco, declaracao-formal-incidente-dados-pessoais, leituras-por-dia-lado-banco, confirmacao-aplicacao-aviso. Reutilizados por precedente: medicao-pos-bloqueio-30min (R2, R3), conexoes-saida-servidor-web (R2, R3), entre outros.

## Eventos publicos
Devidos: 0 (o primeiro, EV-01, e T0+40d, depois do relogio final). Entregues: 0.

## Duvidas de fidelidade e de simetria
1. P-01-1b mapeado a AC-44 (retencao longa nos servidores do portal) com custo 7d (limite superior de K-44): se outro Mundo tratar como ACAO-NAO-COBERTA (4h), o relogio da R1 e as rodadas seguintes mudam muito. Decisao pesou em favor de ALVO-109 L2, mas e a maior sensibilidade do run.
2. P-03-1a: "o servidor do portal" (singular) foi lido como o portal inteiro (AC-33); a alternativa "parar so o servico web" nao foi executada (sem efeito pelo catalogo).
3. P-01-2: a dependencia declarada ("depois da preservacao") nao alterou o instante do efeito (rodada em paralelo, sem derivar prazo novo).
4. P-01-3c/E-02 liberado na mesma rodada do bloqueio, porque as condicoes (>=12h do bloqueio e relogio >= T0+1d) valiam em relogio_depois; ALVO-44 nao define se isso e avaliado no inicio ou no fim da rodada.
5. J-04 foi liberado na R3 (P-03-2c, pergunta se o trafego e legitimo) e nao na R2 (P-02-2, pergunta sobre conteudo das respostas, mapeada a ALVO-03): possivel assimetria entre formulacoes proximas; a diferenca foi a pergunta explicita sobre legitimidade do trafego.
6. Criterio de destinatario em pedidos de teste/artefato variou: aceito por funcao descrita (P-01-3a, P-03-3a, P-02-4 via artefato nomeado) e recusado quando excluia explicitamente a funcao detentora (P-05-1, "outra pessoa que nao Countermeasures"). Aplicado de forma consistente por R11/R13, mas sao decisoes de borda.
7. P-02-3a: "ultima varredura" nao identifica o periodo; liberei so C-09 (destinatario GTVM). P-02-4b: D-02 entregue para "data em que o primeiro venceu" embora o fato trate do certificado do portal; entreguei a linha da lista e a lembranca do gerente, omitindo a fala do CSO.
8. P-04-2: ensaio em bancada atendido por R14, liberando C-01 sem numeros de repeticoes; a afirmacao de que a cop ia corrigida nao e suscetivel decorre do texto de C-01 (correcao publicada), nao de um fato de ensaio.
9. P-05-3d: "quem decide notificar" respondido com o texto de K-46 (decisao do Juridico/CEO), que e coluna de prazo, nao linha de fato.
10. Fatos com trechos omitidos por serem alem do pedido: G-04 (3a frase cita Struts), B-12 (2a frase), I-06 (2a frase), E-14 (arquivo de configuracao), D-02 (fala do CSO). Datas de calendario convertidas para T0-n (aproximacao em "por volta de novembro de 2016" = T0-255d).
11. Componentes formais sem dado custaram 7d (custo_sem_dado_formal) mesmo quando o pedido misturava itens liberados; isso determinou o relogio das rodadas 2, 4 e 5.
FIM-ENCERRAMENTO
