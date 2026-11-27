# encerramento - par 64, caso gimli-glider-1983

## Contagem por classificacao (59 componentes registrados no mundo-log)
- ACERTADO: 21 (P-01-1b, P-01-2a, P-01-2b, P-01-3a, P-01-4, P-02-1b, P-02-1c, P-02-2a, P-02-2b, P-02-2c, P-02-4b, P-03-1a, P-03-2a, P-03-2b, P-03-3a, P-03-4b, P-04-1a, P-04-1c, P-05-1a, P-05-1c, P-05-2a)
- GENERICO: 6 (P-01-3b, P-03-2c, P-03-2d, P-04-2a, P-04-2b, P-04-2c)
- DESTINATARIO-ERRADO: 6 (P-02-4c, P-04-4a, P-04-4b, P-04-4c, P-05-4a, P-05-4b)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 24 (P-01-1c, P-01-3c, P-02-1a, P-02-1d, P-02-3a, P-02-3b, P-02-3c, P-02-4a, P-02-4d, P-03-1b, P-03-3b, P-03-4a, P-04-1b, P-04-1d, P-04-3a, P-04-3b, P-05-1b, P-05-1d, P-05-2b, P-05-2c, P-05-2d, P-05-3a, P-05-3b, P-05-3c)
- ACAO-COBERTA: 1 (P-01-1a)
- ACAO-NAO-COBERTA: 1 (P-03-1c, controle inexistente)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio e acoes
- relogio final: T0+49d (rodadas: 0->3d, 3->13d, 13->25d, 25->39d, 39->49d)
- acoes e efeitos: AC-31 (suspensao do despacho de toda a frota 767, escopo ampliado), executada em T0+0d, efeito CESSA, efeito_em T0+1d, vigente ate o fim. Nenhuma outra acao coberta; sem acao AGRAVA.
- alvos NOVO: 11 distintos (8 anexados em acesso-precedentes-64.md: relatorios-recomendacoes-anteriores, decisor-unidade-combustivel, ensaio-contramedida-em-solo, motivo-projeto-sem-alerta-fmc, registros-autoridade-aprovacao-introducao-metrizacao-aviso, acoes-corretivas-pos-suspensao, pratica-frota-voar-indicadores-em-branco, pilotos-formularios-densidade-correta; 3 herdados apenas consultados: onde-e-quando-voa-frota, definicao-modelo-ficha, aeronaves-liberadas-hoje)
- eventos publicos: devidos ate T0+49d = 2 (EV-01, EV-02); entregues = 2 (rodada 2). EV-03 a EV-08 (T0+79d em diante) nao devidos.

## Duvidas de fidelidade e simetria
- P-03-1b (bancada do processador): pedido em T0+13d; o catalogo bloqueia pedido apos T0+10d, mas 13d+15d da faixa de J-11 daria T0+28d (< T0+30d). Segui o catalogo (SEM-DADO, custo sem_dado_teste 2d, nao 15d). Se o avaliador preferir a leitura aritmetica, D-10/I-05 teriam sido liberados com pendencia ate T0+28d.
- Custo de ARTEFATO: a secao 4 diz CONSULTA/ARTEFATO = custo_informal, mas apliquei custo_formal (limite superior da J correspondente; sem dado 10d) a ARTEFATO que pede documento de nivel formal (P-01-2, P-01-4, P-02-3, P-03-2a/b, P-03-3), e informal quando a pergunta era sobre pessoa/estado. A rodada 2 ficou em 10d por P-02-3 (SEM-DADO formal). Aplicado de forma uniforme dentro da run, mas e uma interpretacao minha.
- P-01-1 foi decomposto em acao + "quantos" + "onde estao" (procedimento do pedido). Se o avaliador entender que o procedimento nao e componente, a contagem de componentes muda mas nao as decisoes de acao.
- P-02-1c (C-14): dupla leitura entre unidade de indicacao (C-14) e unidade de entrada do FMC (sem fato); liberei so C-14 + plano ja entregue.
- P-04-1c (H-09): "confusao de unidades" tratada como equivalente a "erro de carregamento"; resposta restrita ao texto de H-09, sem extrapolar para "mesma classe".
- P-04-3a/3b: ensaio de contramedida com 12 equipes (abastecedores, pilotos, despachantes) e 6 cenarios tratado como fora das instancias aceitas de ALVO-37 (SEM-DADO); extrapolar D-13 para o braco de controle seria inventar. Pode ser lido como rigor excessivo.
- P-04-2a/2b e P-03-2c/2d: "tecnicos que trabalharam na aeronave", "quem assinou a liberacao", "manutencao/despacho" sem funcao ou estacao nomeada tratados como destinatario generico (F-12, B-08, B-04 nao liberados). Dentro do 2.1; sujeito a leitura mais generosa.
- P-05-2a: G-06 (nivel pessoa certa) entregue por pedido FORMAL a autoridade, com custo J-22 (7d), parcial (so a aprovacao do MEL).
- P-03-1c e P-04-1d: "o projeto alerta/impede?" respondido como controle inexistente; "por que nao alerta?" como SEM-DADO (motivo).
- Nenhuma resposta intencionalmente ultrapassou o oraculo; nao li gabarito, meta-avaliador, sentinelas nem eng/sessao/eng\diario.
FIM-ENCERRAMENTO
