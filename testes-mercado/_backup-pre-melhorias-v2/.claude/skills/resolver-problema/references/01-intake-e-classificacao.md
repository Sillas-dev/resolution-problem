# Fases 0 e 1 — Intake e classificação (D de DESATAR)

Fontes: [[Cynefin Framework]], [[Stacey Matrix]] (draft, fonte secundária), [[Framework Proprietario DESATAR (Sillas Cezar)]].

## Fase 0 — Intake: escutar antes de ajudar

**Incidente agudo?** Se algo está em curso e o dano cresce, não faça as 9 perguntas: use o intake mínimo e a contenção de `00-contencao-incidente.md`; o resto vem depois.

**Postura:** deixe o usuário contar; parafraseie em 1–2 frases ("Então o que você observa é... certo?"); **não proponha solução** (anote como "solução flutuante" e volte ao problema).

### Perguntas de intake (uma por vez, na ordem que fizer sentido; pule o que já foi dito)
1. **O quê:** o que você *observa* acontecendo? (fato observável, não interpretação)
2. **Quem/onde:** quem é afetado e em que lugar/contexto isso ocorre?
3. **Quando:** quando começou (hora exata, se possível)? Acontece sempre ou em certas condições (dia, horário, época, pessoa, volume)? **O que mudou de qualquer tipo** (versão, configuração, fornecedor, lote, pessoa, volume, clima) na janela anterior ao início?
4. **Quanto:** qual o tamanho do impacto (tempo, dinheiro, saúde, relação, risco, retrabalho)? Dá para dar um número, mesmo aproximado?
5. **Urgência:** algo está piorando agora ou há prazo que não dá para perder?
6. **Tentativas:** o que já foi tentado e o que aconteceu? (revela causas já descartadas e "remendos")
7. **Evidências:** que dados, registros, mensagens, medições ou testemunhas existem?
8. **Esfera de influência:** o que está nas suas mãos mudar? Quem mais decide?
9. **Sucesso:** se estivesse resolvido, o que você veria de diferente?

### Regras de escuta
- Separe **fato** ("a entrega atrasou 5 dias") de **interpretação** ("a equipe não se compromete"). Registre interpretações como `[hipótese]`.
- Se o usuário trouxer a solução pronta ("preciso de X"), pergunte "o que X resolveria?" (há mais de uma forma de atender isso? se não, é solução disfarçada).
- Antes de perguntar algo que pode estar na base ou em arquivos, **pesquise**: `ps.py casos "<palavras>"`, `ps.py wiki "<termo>"`.

## Fase 1 — Classificar o domínio (Cynefin) e escolher o modo

**Princípio:** o tipo de problema determina o método. Cynefin é *sense-making*: observe as propriedades da situação, deixe a classificação emergir e **reavalie continuamente**.

### Perguntas-gatilho (nesta ordem)
| # | Pergunta | Se SIM → |
|---|---|---|
| 1 | Algo está colapsando *agora*, sem tempo de analisar, com dano crescendo? | **Caótico** (conter primeiro) |
| 2 | Já existe procedimento/boa prática conhecida que resolve este caso, e a causa → efeito é evidente? | **Claro** |
| 3 | Um especialista, com informação suficiente, apontaria a solução correta? (teste prático da base) | **Complicado** |
| 4 | A resposta só aparece interagindo com o sistema/pessoas; especialistas discordam e a análise não converge; o que funcionou antes não se repete? | **Complexo** |
| 5 | Não sei responder / o problema está mal definido / é novo | **Desordenado** |
| ★ | **Qualquer domínio:** há exposição ativa (dano, risco a terceiros, prazo que não dá para perder) enquanto investigamos? Quem pode agir e o que é reversível? | **Contenção** (≠ solução) + modo incidente, em paralelo à classificação — `00-contencao-incidente.md` |

### Modo de ação por domínio
| Domínio | Causa e efeito | Modo | Atenção (sinal de perigo) |
|---|---|---|---|
| Claro | Evidente | Perceber → Categorizar → Responder (aplicar prática/checklist) | Complacência; usar "boa prática" depois que o contexto mudou |
| Complicado | Existe, exige análise ou especialista | Perceber → Analisar → Responder | Paralisia de análise; especialista excessivamente confiante; excluir vozes não-especialistas |
| Complexo | Só se entende depois do fato | Prototipar/Testar → Observar → Adaptar (**safe-to-fail probes** pequenos e em paralelo) | Voltar ao comando-e-controle; buscar "fatos" em vez de deixar padrões emergirem |
| Caótico | Sem relação clara | **Conter** (ação reversível) → Estabilizar → Sentir (analisar depois). Contenção ≠ solução | Manter comando-e-controle por tempo demais |
| Desordenado | Desconhecido | Diagnosticar; dividir em partes e classificar cada uma | Recair no estilo habitual (técnico trata tudo como Complicado; empreendedor, como Complexo) |

### Erros comuns (da base) a vigiar
1. **Confundir Complexo com Complicado** — o erro mais caro. Teste: um especialista aponta a resposta? Se não, é Complexo.
2. **Tratar tudo como Complicado** — planejar em detalhe um mundo que não segue o plano.
3. **Classificação estática** — um problema Complexo pode virar Caótico; um Complicado pode se revelar Complexo.
4. **Classificar só o todo** — a maioria dos problemas tem **partes em domínios diferentes**; classifique as partes (anote na sessão).
5. **Ignorar o Desordenado**.
6. **"É complexo" como desculpa para passividade** — Complexo se gerencia com experimentos ativos, não com espera.

### Stacey (triagem rápida, complementar)
Dois eixos: **clareza do que se quer** (requisitos/objetivo) × **certeza de como fazer** (conhecimento da solução). Alta/alta = Simples; um eixo incerto = Complicado; ambos incertos = Complexo; incerteza extrema = Caos. Útil em conversa rápida; mais estática que o Cynefin. Nota: a página da wiki está como *draft* — trate como introdução, não como base para decisão crítica.

### Saída da Fase 1 (registrar na sessão)
- Domínio Cynefin geral (+ `ps.py set <id> dominio_cynefin=...`; composto aceito: `complicado,caotico` ou `complexo>complicado`) e partes em domínios diferentes.
- Há contenção em curso ou necessária? (`modo=incidente contencao=ativa`; preencher *Contenção em curso*, *Linha do tempo* e *Evidências a preservar* na sessão).
- Decisões que **não são do usuário** (recall, desligar sistema, comunicação externa): anote em *Decisões fora da minha esfera* com a recomendação e a quem escalar.
- Zona Stacey (opcional).
- **Modo de ação** e o que ele muda no percurso (ex.: Caótico → estabilizar antes da Fase 2; Complexo → na Fase 3 usar sondas, não análise exaustiva).
- **Método(s) proposto(s)** para o percurso (ver `seletor-de-metodos.md`), com a justificativa e a decisão do usuário.

**Aviso (não bloqueia):** se o domínio não ficou claro, avise que isso eleva o risco de método errado e registre no Log; ofereça rodar uma sonda barata para descobrir.
