# Fase 2 — Definir: é o problema certo?

Fontes: [[Problem Definition Process]], [[Systems Thinking]] (reframing, Ackoff), [[Creative Problem Solving]] (WIBAI/WIBNI, How Might We), [[Opportunity Solution Trees]] (oportunidade × solução), [[Lean Startup]] (hipótese de valor).

> "Falhamos com mais frequência porque resolvemos o problema errado do que porque achamos a solução errada para o problema certo." (Ackoff, via [[Systems Thinking]])

## 1. Separar quatro coisas que costumam vir misturadas

Preencha a tabela "Sintoma × problema × causa × solução disfarçada" da sessão.

| Tipo | Como reconhecer | Exemplo neutro |
|---|---|---|
| **Sintoma** | Observável, é o que incomoda; some e volta | "A conta de luz veio alta" |
| **Problema** | A lacuna entre o estado atual e o desejado, com métrica | "Gastamos 40% mais que há 3 meses sem mudar o uso" |
| **Causa** | Explica por que a lacuna existe; só se confirma com evidência (Fase 3) | "Um aparelho ficou ligado em tempo integral" |
| **Solução disfarçada** | Descreve uma ação ("precisamos de X", "vamos contratar", "trocar Y") | "Trocar de fornecedor" |

**Testes rápidos**
- *Solução disfarçada?* — "Há mais de uma forma de atender isso?" Se não, é solução (teste da base em [[Opportunity Solution Trees]]). Pergunte "por que você quer isso?" para voltar à necessidade.
- *Sintoma?* — "Se eu eliminar isso mas nada mais mudar, o problema de fundo some?" Se não, é sintoma.
- *É vários problemas?* — se sim, quebre em sub-problemas (várias árvores pequenas são mais claras que uma gigante).

## 2. Problem Definition Process (4 etapas, da base)

1. **Estabelecer a necessidade** — "Buscamos **X** para alcançar **Z**, medido por **W**." Qual a necessidade básica (não a solução)? Qual o resultado desejado? (Five Whys ajuda.) **Quem se beneficia?** — evita otimizar para a definição de sucesso da pessoa errada.
2. **Justificar** — vale o esforço? Que benefícios e como serão medidos? Como garantiremos que uma solução seja de fato **implementada** (decidir isso antes de ter a solução)?
3. **Contextualizar** — o que já tentamos? O que outros já tentaram? Quais restrições internas/externas existem?
4. **Escrever a declaração** — é na verdade vários problemas? Separe **must-have** de **nice-to-have** com base em evidência, não em suposição. Evite jargão do campo.

## 3. O teste "é o problema certo?" (reframing)

Faça 2–3 dessas perguntas e registre o que mudou:
- **Zoom out/in:** o que é este problema visto de mais longe (panorama)? E de mais perto (um caso concreto)?
- **Mudar de perspectiva:** como veria isso quem é afetado, quem paga, quem opera, quem é de fora?
- **Reformular em termos gerais** (padrão por trás dos melhores resultados na base): troque o jargão do setor por uma descrição geral ("viscosidade de materiais", não "limpar óleo"). Abre soluções de outros campos.
- **WIBAI / WIBNI:** "Não seria terrível se...?" ↔ "Não seria bom se...?" — transforma queixa em oportunidade.
- **How Might We:** "Como poderíamos [verbo + objetivo]?" — pergunta aberta que convida opções sem prescrever.
- **Lente própria:** "que suposições estou fazendo? o que aqui foi desenhado só para mim?" (perguntas reflexivas).
- **Resultado final ideal:** descreva o estado desejado; o problema vira o caminho do atual até ele.

Uma pergunta boa o suficiente para dar direção já basta: ela será refinada a cada ciclo de aprendizado.

## 4. Declaração do problema (modelo)

> Buscamos **[necessidade, sem solução embutida]** para alcançar **[resultado desejado]**, medido por **[métrica]**, hoje em **[baseline]** e desejado em **[alvo/prazo]**.

Checklist de qualidade: cabe em 1 frase · nenhuma solução citada · tem métrica · diz quem se beneficia · o usuário reconhece "é isso mesmo".

## 5. Métrica e baseline
- Escolha uma métrica que passe nos **3 As** ([[Lean Startup]]): **a**cionável (liga causa e efeito), **a**cessível (compreensível por pessoas reais), **a**uditável (dá para verificar na realidade).
- Baseline = valor **atual**, medido (ou estimado com a fonte declarada). Sem baseline, qualquer melhora vira opinião. Se medir for caro, a primeira ação pode ser medir.
- Evite métricas de vaidade (só sobem e não revelam causa e efeito).

## 6. Variantes: investigação/retrospectiva e incidente agudo
Quando o objetivo é **entender por que X aconteceu** (e recomendar), não melhorar um indicador, a "métrica com baseline numérico" não se aplica. Use:
- **Esperávamos × aconteceu:** "Esperávamos [A]; aconteceu [B]; a lacuna é [C]." (fato observável, com hora/fonte).
- **Dados disponíveis e lacunas:** o que já existe (registros, logs, testemunhas, artefatos) e o que falta; quem detém (ver plano de coleta em `03-causa-raiz.md`).
- **Métrica da investigação:** hipóteses fechadas com evidência / total, grau de confiança por camada, prazo, **quem recebe a conclusão** e o que ele pode decidir, risco de repetição enquanto isso.
- **Evento raro:** em vez de taxa, use um **proxy de exposição** (unidades-tempo, voos, ciclos, quase-eventos) como denominador; sem ele, diga que o baseline é indicativo.
Em **incidente agudo** a Fase 2 é **retroativa**: contenha primeiro (`00-contencao-incidente.md`) e escreva a declaração depois, com a hora e a linha do tempo já registradas (anote "Fase 2 retroativa" no Log). Se a investigação gerar recomendações fora da esfera do usuário, a Fase 5 vira **validação da causa** e as Fases 4–6 viram recomendação a terceiros.

## Saída e avisos (não bloqueiam)
- **Esperado:** declaração em 1 frase sem solução, métrica+baseline **com número** (ou a variante de investigação), must/nice, aprovada pelo usuário.
- **Se faltar:** avise o que falta e o risco ("sem baseline não conseguiremos provar melhora"); registre no Log; o usuário decide seguir ou completar.
- Se a definição mudar bastante depois (Fases 3–5), volte aqui e atualize.
