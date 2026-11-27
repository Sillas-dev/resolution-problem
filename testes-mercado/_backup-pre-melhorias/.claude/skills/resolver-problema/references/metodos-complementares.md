# Métodos complementares — **[complementar — fora da base]**

Nenhum dos métodos abaixo está documentado na wiki da Base de conhecimento (verificado: não há Ishikawa, 8D, PDCA, Pareto, 5W2H nem FTA). São técnicas clássicas e amplamente conhecidas, incluídas porque a regra do setup é "usar a melhor ferramenta para cada necessidade". Sempre rotule como `[complementar — fora da base]` na sessão e sugira, no fechamento do caso, ingerir uma fonte sobre o método se ele virar recorrente.

---

## Ishikawa (diagrama de causa e efeito / espinha de peixe) — 6M
**Quando usar:** efeito claro, muitas causas possíveis de naturezas diferentes, e o grupo tende a parar na primeira causa lembrada.
**Como:**
1. Escreva o efeito (problema definido na Fase 2) na "cabeça" do peixe.
2. Para cada categoria, pergunte "o que aqui pode contribuir para o efeito?":
   - **Método** (processo, regra, instrução) · **Máquina/Ferramenta** (equipamento, sistema, software) · **Material/Insumo** (entrada, informação, dado) · **Mão de obra/Pessoas** (habilidade, carga, comunicação — sem culpar indivíduos) · **Meio ambiente/Contexto** (físico, social, regulatório, clima) · **Medição** (indicador, instrumento, critério).
   - Para serviços/vida pessoal, renomeie livremente (ex.: Rotina, Recursos, Pessoas, Ambiente, Informação, Tempo).
3. Aprofunde cada causa com "por quê?" (2–3 níveis).
4. Marque as 3–5 causas mais prováveis **como hipóteses** e passe para testes na tabela de hipóteses da Fase 3.
**Armadilhas:** virar lista de palpites; tratar todas as espinhas como igualmente prováveis; esquecer de transformar em hipótese testável.
**Combina com:** 5 Porquês (para aprofundar cada espinha) e Pareto (para priorizar).

## 8D (8 Disciplinas)
**Quando usar:** falha/incidente repetível que exige contenção imediata, correção e prevenção documentadas (qualidade, serviço, operação).
**Passos:** D0 preparar e avaliar emergência → D1 formar equipe → D2 descrever o problema (o quê, onde, quando, quanto) → D3 conter (ação provisória) → D4 achar causa-raiz (inclusive "por que escapou") → D5 escolher ação corretiva e verificar → D6 implementar e validar → D7 prevenir recorrência (padronizar, replicar) → D8 reconhecer a equipe e fechar.
**Mapeia para as fases deste setup:** D2 ≈ Fase 2; D3 ≈ modo Caótico/estabilizar; D4 ≈ Fase 3; D5–D6 ≈ Fases 4–5; D7 ≈ Fase 6.
**Armadilha:** burocratizar um problema pequeno — use só se o impacto justifica o rito.

## PDCA (Planejar–Fazer–Checar–Agir)
**Quando usar:** melhoria contínua de um processo conhecido (domínio Claro/Complicado) ou ciclo curto de ajuste depois de uma solução implantada.
**Como:** Plan (meta + causa-raiz + plano) → Do (executar em pequena escala) → Check (comparar com a meta usando a métrica/baseline) → Act (padronizar se funcionou; senão, novo ciclo).
**Relação com a base:** é o primo do ciclo construir-medir-aprender de [[Lean Startup]]; use PDCA quando o caminho é conhecido e o objetivo é padronizar/otimizar, Lean quando a incerteza é alta.
**Armadilha:** o "Check" sem baseline anterior vira opinião.

## Pareto (80/20)
**Quando usar:** há dados de ocorrência (contagem, tempo, custo) por categoria de causa/defeito e é preciso escolher onde agir primeiro.
**Como:** liste categorias → some a frequência (ou impacto) de cada → ordene do maior ao menor → calcule % acumulado → foque as poucas categorias que somam ~80%.
**Armadilhas:** categorias mal definidas ("outros" gigante); medir frequência quando o que importa é impacto (ou vice-versa); aplicar sem dados (sem dados, use a Árvore de problemas e trate o resultado como hipótese).

## 5W2H (plano de ação)
**Quando usar:** a solução já foi escolhida e precisa virar tarefas com dono e prazo.
**Como:** para cada ação responda: **What** (o quê) · **Why** (por quê/qual causa ataca) · **Where** (onde) · **When** (quando) · **Who** (quem) · **How** (como) · **How much** (quanto custa/esforço).
**Armadilha:** ação sem dono ou sem prazo; ação que não ataca a causa-raiz adotada (ligue cada ação a uma causa).

## FTA simples (árvore de falhas)
**Quando usar:** um evento indesejado (falha, incidente) pode ser disparado por combinações de condições e você precisa saber quais combinações bastam.
**Como:** coloque o evento no topo → pergunte "que condições imediatas o produzem?" → ligue-as por **E** (todas necessárias) ou **OU** (qualquer uma basta) → desça até causas básicas/mensuráveis → identifique os caminhos mais curtos até o topo (poucas condições ou só OU) como pontos de maior risco.
**Armadilha:** confundir E com OU; descer níveis demais sem dado. Para problemas sem lógica booleana clara, prefira a Árvore de problemas da base ([[Problem and Solution Trees]]).
