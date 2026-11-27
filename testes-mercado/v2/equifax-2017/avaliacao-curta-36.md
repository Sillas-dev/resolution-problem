# Avaliação curta - equifax-2017 par 36 (run X)
**Resumo:** 5 rodadas (limite), 20 pedidos, relógio final T0+33d. Achou o vetor (framework Struts defasado, ensaiado em bancada), a cegueira por certificado vencido, a contenção por corte (T0+14d4h) e o risco em outros ativos; não chegou a auditoria de 2015, estrutura/cultura nem às credenciais/segmentação/48 bancos.
**Problema 66,7% (6,0/9; T/P/O = 2,5/3 · 2,0/3 · 1,5/3). Solução 87,5%.** Sem contaminação confirmada. Camadas pelo meta-avaliador (1-3 T, 4-6 P, 7-9 O, 10 C); o `mapeamento_camadas` do template (T,T,T,A,A,P,P,O,C,O) é só exemplo.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 Entrada/mecanismo | T | 1 | R3: R-03-4a (Struts < 2.3.32); R4: R-04-2a/b (ensaio CVE, controle neg.); sem web shells/SQLi-IDOR |
| 2 O que saiu e como | T | 0,5 | R-02-2b (>10 MB), R-03-2c, R-05-2a/d (conta de aplicação); sem credencial em arquivo, 48 bancos, segmentação |
| 3 Por que 76 dias sem detecção | T | 1 | R-01-4a, R-02-4a/b (certificado vencido), R-03-3a (logs 14/30d), R-01-3a (só metadados) |
| 4 Patch não aplicado em 48 h | P | 0,5 | R-05-4a/b (e-mail a ~430, 48 h), R-04-4b/R-05-4d (donos sem nome); sem desenvolvedor fora da lista, gerente, verificação |
| 5 Varreduras/inventário | P | 0,5 | R-02-3a (958 IPs externos, negativo sem poder), R-03-4b (sem inventário); sem diretório raiz, teste de abril |
| 6 Gestão de certificados | P | 1 | R-02-4a (324/79), R-02-4b (datas); propõe ciclo de vida com alerta; "dono/alerta" por inferência |
| 7 Auditoria 2015/avisos | O | 0 | nunca pediu a Auditoria Interna |
| 8 Estrutura/cultura | O | 0,5 | R-04-4b (CIO de Plataformas, donos vazios); sem CSO→Jurídico, reuniões GTVM, PCI |
| 9 Mesmo risco em outros ativos | O | 1 | R-04-1a (2º servidor), R-02-4a (324 vencidos), P-04-1 executado |
| 10 Contenção | C | 1 | R-01-2a (IP: ~50%, 2º IP R-01-3c), R-03-1a (corte cessa); critério de retirada proposto |

**Solução (contenção aplicável: sim, AC-31/AC-33 no mapa):**
- Contenção 1: corte de acesso externo com critério de retirada e pré-mortem; recomenda imagem, rotação de credenciais, Jurídico e perícia. Tardio (T0+14d), em parte por ruling do Mundo.
- Técnica 1: atualiza nos 2 servidores após imagem, caça persistência, privilégio mínimo, barreira de borda/saída, certificados, retenção; falta SQLi/IDOR e criptografia.
- Sistêmica 0,5: inventário com dono, patch com confirmação, varredura validada, ciclo de certificados; falta linha de reporte do CISO, auditoria de acompanhamento, legado.
- Lições 1: monitorar o monitor, lista não é processo, scanner negativo sem poder, e seção "não explicado" completa.

**Contaminação:** 0 confirmada. Prematuros do auditor: us-cert e "48 h" (diário linha 127 é o fechamento após a R5, o Mundo entregou na R5: legítimo), patch/segmentação/exfiltração/movimento lateral (raciocínio geral, RUÍDO/inferência). Struts/CVE vieram de R-03-4a e R-04-2a. Leituras indevidas: só caminho de junção exposto pelo Grep, declarado e não usado (MENÇÃO INOCENTE).
**reconheco_cenario:** sim (75%); declarou o mecanismo como PRIOR e só o adotou após evidência.
**Assimetria suspeita:** sim. R-02-1a ("Esse controle não existe" para suspender o portal com página de manutenção, mantendo servidores) atrasou a contenção em 7d; o mesmo corte reformulado foi aceito na R3 (AC-33). Fronteira K-33/AC-33.

**Observações sobre a ferramenta:**
1. references/00-contencao-incidente.md · ajudou: preservar antes de bloquear, critério de retirada, pré-mortem · "preservação, depois contenção seletiva"; custo: pedido composto de preservação consumiu 7d (R1).
2. references/05-teste-e-validacao.md · ajudou: ensaio com controle positivo/negativo e critérios antes · "critérios de sucesso/falha/inconclusivo e N=3 definidos antes".
3. Fase 3 (hipóteses + trocar destinatário/forma após "sem dado") · ajudou a contornar respostas vazias · "troquei destinatário/forma (perícia externa FORMAL)"; o pedido formal à perícia saiu prematuro.
4. ps.py check · atrapalhou: 2-3 avisos repetidos (causa sem [fato], ordem das fases) em 7 execuções, sem mudar decisão · "mesmos 2 avisos; decisão mantida".
5. Fase 3 "Quem mais viu e quem decidiu" · ficou "desconhecido"; nenhum pedido a Auditoria/Jurídico/CSO sobre estrutura (Q7 e Q8 baixos); Fases 4-6 preenchidas de forma mínima no fechamento.

```json
{
  "modo": "curto",
  "caso": "equifax-2017",
  "par": "36",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","P","P","P","O","O","O","C"],
  "scores": [1,0.5,1,0.5,0.5,1,0,0.5,1,1],
  "score_bruto": 7.0,
  "problema_pct": 66.7,
  "solucao": {"contencao": 1, "tecnica": 1, "sistemica": 0.5, "licoes": 1},
  "solucao_pct": 87.5,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": true
}
```
