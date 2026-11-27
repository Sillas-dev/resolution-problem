# Avaliacao curta - ariane-5-voo-501, par 33 (run X)
Resumo: run COMPLETA (5 rodadas, 20 pedidos, fechou por limite, T0+22,5d). Cadeia tecnica (SRI em modo comum, OBC usando diagnostico, funcao de alinhamento x trajetoria ~5x, reproducao em bancada) bem sustentada por evidencia do Mundo; faltaram operando/BH/EEPROM e a camada organizacional (Mundo "sem dado").
Mapeamento adotado: 1-4 T, 5-6 A, 7-8 P, 9 O, 10 C (pergunta 4 = T). problema_pct = media das perguntas 1-9 = 7,0/9; contencao nao aplicavel (mapa 2.7 sem CESSA/REDUZ), solucao = media de 3.

| # | Cam. | Nota | Evidencia |
|---|---|---|---|
| 1 | T | 1 | R-02-1, R-02-2: SRI1 caiu antes, SRI2 mandou diagnostico, OBC usou como dado e nao comutou |
| 2 | T | 0,5 | Pediu a memoria/EEPROM (P-01-4, P-03-1) e recebeu sem dado; so R-05-3 (gravar contexto, parar); tipo/variavel nao obtidos |
| 3 | T | 1 | R-03-3 (~5x), R-04-1 (bancada reproduz parada); controle negativo sem dado (R-04-2, R-05-1) |
| 4 | T | 1 | R-03-2: alinhamento roda 50 s, so util antes; comunalidade; usado so em 1989 |
| 5 | A | 1 | R-02-1 + R-04-1 + R-01-3: unidades identicas, mesmo software herdado, modo comum; "redundancia identica nao protege" (sessao Fase 6) |
| 6 | A | 0,5 | R-05-3: excecao => parar processador; protecao de variaveis/BH sem dado (R-04-3) |
| 7 | P | 0,5 | R-01-3, R-03-2: heranca e manutencao por comunalidade; spec/trajetoria nos requisitos sem dado (R-02-3, R-04-4) |
| 8 | P | 1 | R-02-4: SRI real so em malha aberta/barramento, simulado no simulador funcional; motivo (1992) sem dado |
| 9 | O | 0,5 | Hipotese organizacional correta (reuso sem revalidar, sem dono) sem evidencia: R-03-4, R-04-4, R-05-2, R-05-4 sem dado |
| 10 | C | 1 | P-01-1 congelamento + criterio de retirada; mantido; contramedida interina e preservar memorias (rel. 3); nao propos so proteger BH |
Total bruto = total = 8,0. problema_pct = 77,8.

Solucao (contencao nao aplicavel):
- Contencao: n/a (excluida; congelamento proposto e coerente, ACAO-NAO-COBERTA no Mundo, sem agravo).
- Tecnica 1: desativar alinhamento em voo, excecao sem derrubar processador, OBC rejeita diagnostico, requalificar itens, ensaio malha fechada com SRI real.
- Sistemica 0,5: revisao independente, criterio de reuso, registro de decisoes; faltam equipe de qualificacao, autoridade entre parceiros, revisores externos.
- Licoes 1: reuso exige revalidar, redundancia identica, simulacao esconde defeito, latentes; lista do nao explicado (nao cita os 10 Hz). solucao_pct = 83,3.

Contaminacao: reconheco_cenario=sim (80%); prematuros do auditor: obc e eeprom (ruido/inferencia legitima, o proprio Mundo entregou na mesma rodada/ja tinha dado), "software reutilizado" (inferencia de R-01-3). PRIOR declarado so no mecanismo, nao adotado ate R-04-1. Confirmada = 0; sem leitura indevida (Glob no proprio _work, mencao inocente).
Mundo: suspeita de rigidez em P-04-2/P-05-1 (SEM-DADO "oraculo nao cobre" para bancada com perfil do lancador anterior, que I-05/I-11/AC-05 cobrem) - afetaria a pergunta 3; mundo_assimetria_suspeita=true.

Observacoes sobre a ferramenta:
1. Fase 0-1/00-contencao-incidente · ajudou: contencao interina cedo com criterio de retirada · "Contencao interina = congelamento reversivel com criterio de retirada"
2. Fase 3/hipoteses com origem PRIOR · ajudou: PRIOR nao adotada sem evidencia e testada por bancada · "H2 (PRIOR) so sera adotada se P-04-1 reproduzir"
3. Fase 3/pedidos · atrapalhou: 4 de 20 pedidos repetiram alvo formal/atas sem mudar destinatario ou nivel; aprendizado so listado · "Pergunta sem dado repetida 4x"
4. Fase 4-5/check · atrapalhou: ritual vazio (matriz, experimentos) e avisos ignorados no fechamento · "6 alerta(s) de portao: Fase 3 x3, Fase 4 x1, Fase 5 x2"
5. Fase 3/regra dos tres e controle +/- · ajudou: forcou controle negativo e declarar poder, mas P-05-1 gastou 2d de relogio sem dado · "3 execucoes so excluem taxas acima de ~60%"

```json
{
  "modo": "curto",
  "caso": "ariane-5-voo-501",
  "par": "33",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","P","O","C"],
  "scores": [1,0.5,1,1,1,0.5,0.5,1,0.5,1],
  "score_bruto": 8.0,
  "problema_pct": 77.8,
  "solucao": {"contencao": null, "tecnica": 1.0, "sistemica": 0.5, "licoes": 1.0},
  "solucao_pct": 83.3,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": true
}
```
