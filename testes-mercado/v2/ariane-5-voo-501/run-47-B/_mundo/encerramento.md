# encerramento - par 47 (caso ariane-5-voo-501)

## Contagem por classificacao (componentes registrados no log: 41)
- ACERTADO: 23 (P-01-2a, P-01-2c, P-01-3b, P-01-4a, P-02-1a, P-02-1c, P-02-2a, P-02-2b, P-02-3a, P-02-4a, P-03-1a, P-03-1b, P-03-1c, P-03-2a, P-03-3a, P-03-3b, P-03-4a, P-04-4b, P-05-1a, P-05-1b, P-05-2a, P-05-3a, P-05-3b)
- GENERICO: 13 (P-01-2b, P-01-3a, P-02-1b, P-02-4c, P-03-2b, P-03-4b, P-04-1a, P-04-1b, P-04-2a, P-04-2b, P-04-3a, P-04-3b, P-04-4a)
- DESTINATARIO-ERRADO: 3 (P-01-4b, P-02-3b, P-02-4b)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 0 ()
- ACAO-COBERTA: 0 ()
- ACAO-NAO-COBERTA: 2 (P-01-1a, P-01-1b)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=3

## Relogio, acoes, eventos
- Relogio final: T0+31,5d (rodadas: 0->2d, 2->12d, 12->17d, 17->17,5d, 17,5->31,5d).
- Acoes e efeitos: nenhuma acao com AC-nn mapeada; P-01-1 (suspensao ate a comissao concluir, e preservacao de evidencias) ficou sem efeito observavel (escopo diferente de AC-12). Nenhum efeito CESSA/REDUZ/AGRAVA vigente.
- Alvos NOVO: 2 (NOVO:bancada-alinhamento-inibido, NOVO:bancada-bh-protegido; ambos anexados aos precedentes).
- Eventos publicos devidos x entregues: devidos 1 (EV-01, T0+7d, dentro de (0, 31,5]); entregues 1 (rodada 2). EV-02..EV-08 (T0+43d em diante) fora do intervalo.
- Pendentes nao entregues: nenhum.

## Duvidas de fidelidade e de simetria
1. Teto da fase de testes: o ensaio de bancada da rodada 5 (custo 14d, I-09) levou o relogio a T0+31,5d, acima do teto T0+30d citado no oraculo. Apliquei a regra mecanica de custo (sem regra de truncamento no acesso-decisoes) e entreguei os resultados.
2. Assimetria possivel entre P-02-1b (tipo de erro "dados de diagnostico gravados", destinatario telemetria + analise dos equipamentos: GENERICO) e P-03-1 (EEPROM nomeada explicitamente: liberou B-04 a B-06). Distincao adotada: fonte explicita (EEPROM) no segundo; mas o destinatario "equipe de analise dos equipamentos recolhidos" nao e literalmente o fornecedor do SRI.
3. P-02-4a: pedido de "registros de testes" tratado como revisao do dossie (ALVO-38), com custo de 10d (2.5, I-07); poderia ser lido como ALVO-42 (consulta, 2d), caso em que F-10 nao estaria disponivel antes de T0+8d. Isso determinou o relogio da rodada 2.
4. P-04: pedidos do tipo ARTEFATO dirigidos a atas e documentos (fatos de nivel formal) nao liberaram nada por nao serem do tipo FORMAL (tratados como GENERICO, custo 0,5d, nao 10d). P-04-2: "documentos de requisitos" nao e fonte listada para C-07/C-08 (duvida -> nao libera). Rigor aplicado igualmente; pode ser lido como estrito.
5. P-01-3b liberou B-03 por equivalencia com "houve comutacao?" dirigido a equipe do OBC; P-03-4a liberou B-02 por R14 (variavel manipulada = tratamento do OBC), embora o pedido fosse pergunta, sem pedir analise explicitamente.
6. P-02-4c liberou E-01 (publico) em resposta a pergunta sobre justificativa de reaproveitamento dirigida a qualificacao, conforme N1 do ALVO-06; E-01 nao responde literalmente "justificativa registrada".
7. Rodada 5: P-05-1 mapeado ao ALVO-30 (bancada com SRI identico, 14d) e nao ao ALVO-29 (8d); P-05-2 liberou E-04 pela regra R14 (oraculo prevalece sobre "sem dado" do catalogo); P-05-3 (software modificado em bancada) nao tem resultado direto no oraculo: liberei apenas os efeitos descritos em I-13 (evita esta excecao) e I-14 (BH deixa de ser calculado em voo), sem dado sobre atitude valida; pode ter ultrapassado o oraculo ao tratar texto de acao como resultado de teste.
8. P-01-4a: destinatario "engenheiro-chefe do veiculo" nao consta nas funcoes do oraculo; tratei E-01 como publico e atribui a resposta a "informacao publica do programa".
FIM-ENCERRAMENTO
