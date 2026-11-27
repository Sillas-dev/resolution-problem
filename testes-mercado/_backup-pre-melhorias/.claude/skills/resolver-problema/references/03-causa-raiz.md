# Fase 3 — Causa-raiz (E de DESATAR)

Fontes: [[Systems Thinking]], [[Problem and Solution Trees]], [[Lean Startup]] (Cinco Porquês / Cinco Culpas), [[Cynefin Framework]], [[Problem Definition Process]]. Complementares: `metodos-complementares.md` (Ishikawa, 8D, FTA, Pareto).

> "Tratar sintoma é enxugar gelo: suba o rio até achar a fábrica que gera a poluição." (DESATAR, etapa E)

## Antes de começar: propor o método (ver `seletor-de-metodos.md`)
| Cenário | Proposta |
|---|---|
| Causa parece em cadeia, evento pontual | 5 Porquês com evidência |
| Problema crônico, "já tentamos e voltou" | Iceberg + loops (Systems Thinking) |
| Muitas pessoas/áreas com visões diferentes, pouco dado | Árvore de problemas participativa |
| Muitas causas possíveis de naturezas diferentes | Ishikawa 6M [complementar] |
| Há dados de ocorrência por categoria | Pareto [complementar] para priorizar |
| Domínio **Complexo** | Não force análise exaustiva: gere hipóteses e use **sondas** (safe-to-fail) para revelar a estrutura |

## Técnicas (da base)

### Iceberg — eventos → padrões → estrutura
1. **Evento:** o que aconteceu (a parte visível).
2. **Padrão:** isso já aconteceu antes? Em que condições? É sazonal, periódico, ligado a alguém/algo?
3. **Estrutura:** que incentivos, processos, regras, fluxos de informação ou **modelos mentais** geram esse padrão?
Mudar a estrutura (não reagir ao evento) é o que gera soluções duradouras. Pergunta-guia: **"o que é que não entendemos sobre este problema?"** Evite atribuir culpa.

### 5 Porquês com evidência
- Pergunte "por quê?" repetidamente, **3 a 5 vezes** (ou até chegar a algo acionável).
- **Cada elo recebe um rótulo: `[fato]` (com a evidência) ou `[hipótese]`.** Elo sem evidência é palpite — vira item da tabela de hipóteses.
- Vá da causa técnica superficial até a causa **organizacional/de processo** (Ries): em geral a raiz está no processo, não na pessoa.
- **Investimento proporcional:** quanto mais grave o sintoma, mais fundo e mais gente na análise; sintoma leve merece análise leve.
- Evite as **Cinco Culpas**: a análise não termina em "fulano errou"; todos os afetados deveriam estar na conversa.

### Árvore de problemas (raízes–tronco–galhos)
- **Tronco** = problema central (declaração da Fase 2). **Raízes** = causas, em camadas (geralmente até 3, ou até as soluções ficarem aparentes). **Galhos** = efeitos/sintomas.
- Checagem final: cada afirmação é lógica e realmente leva ao problema central?
- Fatores podem ser **lacunas ou inação**, não só algo "ativo".
- Versão simplificada: várias árvores menores (por sub-problema); fornecer uma camada inicial de fatores (para não olhar só um tipo de causa); focar só nas causas.
- O valor está nos fatores identificados e na conversa, não no desenho perfeito.

### Loops e arquétipos (problemas crônicos)
Procure **ciclos de reforço/balanceamento** e arquétipos clássicos (escalada, transferência de responsabilidade, limites ao crescimento). Procure **"remendos que geram novo problema"** (ex.: contratar alguém para preencher uma planilha manual em vez de eliminar a planilha). Apresente o arquétipo só depois que a pessoa descreveu a situação; ela aprende mais reconhecendo sozinha.

## Hipóteses de causa (preencher a tabela da sessão)
Gere **2–4 hipóteses** concorrentes; para cada uma:
| Hipótese | O que a **confirmaria** | O que a **refutaria** | **Teste mais barato** | Status |
|---|---|---|---|---|
Prefira testes baratos antes de qualquer solução: olhar um registro, perguntar a 2 pessoas, medir por uma semana, comparar dois casos, desligar/ligar algo reversível.

## Testes de sanidade da causa adotada
1. **Explica todos os sintomas** relevantes (ou só um deles)?
2. **Remover a causa remove o problema?** (contrafactual: se isso não existisse, o problema persistiria?)
3. É **acionável**: está dentro da esfera de influência do usuário (ou há quem possa agir)?
4. **Não é culpa de pessoa** disfarçada de causa? Recorrência sugere processo, não gente.
5. A cadeia tem **evidência** nos elos principais, ou o plano para obtê-la está explícito?

## Armadilhas
- Parar no sintoma ou na primeira causa plausível.
- **Causa única forçada** quando há várias contribuindo.
- Tratar um problema Complexo como cadeia linear (veja o domínio da Fase 1).
- Procurar só causas do seu tipo (cada lente vê o seu tipo de problema): peça outra perspectiva.
- Começar a "consertar" durante a análise — guarde as ideias como soluções flutuantes para a Fase 4.

## Saída e avisos (não bloqueiam)
- **Esperado:** causa-raiz adotada com evidência (ou plano explícito para obtê-la), hipóteses alternativas registradas, testes de sanidade respondidos.
- **Se faltar evidência:** avise ("esta causa ainda é hipótese; testar a solução vai testar também a causa"), registre no Log e deixe o usuário decidir. Na Fase 5, se o teste falhar, volte aqui.
- Ao fim, `python tools/ps.py set <id> fase=3`.
