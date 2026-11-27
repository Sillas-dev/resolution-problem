# Fase 5 — Protótipo e teste (A + T de DESATAR)

Fontes: [[Lean Startup]], [[AB Testing e Cultura de Experimentação]], [[Prototipagem Fidelidade e Exploração]], [[Cynefin Framework]] (safe-to-fail), [[Journey Mapping]], [[Design Thinking]]. Ficha: `templates/experimento.md`.

> "Sem dados concretos, qualquer decisão é apenas uma opinião arriscada." · "Falhar no papel em 2 horas custa 100 vezes menos que falhar em produção em 2 meses." (DESATAR)

## Escopo do assistente nesta fase
O assistente **ajuda a MONTAR o teste**: hipótese, métrica, baseline, critérios, amostra, duração, riscos, quem coleta, como registrar e plano de decisão. **Não escreve scripts de coleta/medição** (planilhas automáticas, código, formulários programados) **a menos que o usuário peça explicitamente depois.** Se o usuário pedir, trate como pedido novo e separado.

## Passo a passo
### 1. Protótipo de baixa fidelidade (A)
- Desenhe a solução escolhida **no menor tamanho que ainda ensina algo**: fluxograma, rascunho, checklist, conversa-roteiro, versão manual, piloto num só caso.
- Regra de progressão: valide o conceito central em **baixa fidelidade** antes de investir em alta (alta fidelidade cara + conceito errado = retrabalho caro).
- **Mágico de Oz / concierge:** faça manualmente, "por trás da cortina", o que depois poderia ser automatizado — com 1–3 casos reais — para achar falhas antes de investir.
- **Prototipe o contexto, não só o objeto:** onde, quando e em que estado a pessoa vai usar (o contexto pode inverter a percepção).
- Valide o fluxo com quem **opera** (chão de fábrica, balcão, casa), não só com quem desenhou.
- Regra 80/20: 20% do esforço deve gerar 80% do aprendizado.
- Mapear a jornada ([[Journey Mapping]]) ajuda a decidir **onde** testar: a fase com a maior queda de emoção/frustração é candidata natural.

### 2. Escolher o tipo de teste
| Situação | Tipo | Observação |
|---|---|---|
| Domínio **Complexo**, não se sabe o que funciona | **Safe-to-fail probes** em paralelo (pequenos, baratos, sem dano sistêmico) | Amplifica o que funciona, atenua o que não; falha = informação |
| Hipótese de valor/uso incerta | Protótipo baixa fidelidade, concierge, Mágico de Oz | Aprende sobre a necessidade, não demonstra produto pronto |
| Duas ou mais variantes, volume suficiente | **A/B** com controle | Hipótese, tamanho de amostra e métrica **antes**; poucos testes vencem (~12%) |
| Sem volume ou grupo de controle | **Antes × depois** (medir baseline, aplicar, medir de novo) com período comparável | Cuidado com sazonalidade e outras mudanças simultâneas |
| Domínio Complicado, solução analisável | Piloto reversível + checagem contra o critério | Menos "experimento", mais verificação |
| **Evento raro/segurança** (a taxa é 1 em milhares ou milhões) | Exposição + regra dos três + liberação escalonada (seção abaixo) | Teste pequeno que "não achou nada" **não prova segurança** |
| **Sistema crítico** (vida, aeronave, planta, dados) onde errar em produção é inaceitável | **Simulação/análise de engenharia** com dano zero (seção abaixo) | Não use piloto "ao vivo" como primeiro teste |
| Você é **investigador** e a dúvida é a causa, não a solução | **Validar a causa**: controle positivo/negativo | Resultado que não veio da própria coleta não vale como evidência |
| Domínio Claro | Aplicar a prática e verificar | Basta checklist |
Mudanças maiores testam melhor que ajustes cosméticos quando o objetivo é aprender algo novo.

### 3. Hipótese (formato)
> **Supomos que** [mudança] **fará** [efeito] **em** [quem/o quê], **porque** [mecanismo da causa-raiz adotada].
Pergunte qual **salto de fé** o teste resolve: **valor** (isso entrega o benefício a quem usa?) ou **crescimento/adoção** (como chega às pessoas?), ou viabilidade/execução.

### 4. Métrica, baseline e critérios — ANTES de rodar
- Métrica que passe nos **3 As** (acionável, acessível, auditável); evite métricas de vaidade.
- **Baseline** (antes) medido ou estimado com fonte.
- **Critérios escritos antes:** o que conta como **sucesso**, **falha** e **inconclusivo** (e o que fazemos em cada caso). Isso evita ajustar o critério ao resultado.
- Métricas de apoio / efeitos colaterais a vigiar (o que não pode piorar).
- Se houver coortes (grupos por período de entrada), compare coortes em vez de totais acumulados.

### 5. Desenho
- **Amostra:** quem/quantos participam. Em A/B, calcule o tamanho de amostra com antecedência; sem volume, diga honestamente que o teste é indicativo.
- **Controle/comparação:** o que será comparado com o quê.
- **Duração:** data de término ou volume mínimo, definido antes (não pare quando o resultado "parece bom").
- **O que não muda** durante o teste.
- **Riscos e limite de dano:** o que pode dar errado e como interromper e voltar atrás (safe-to-fail). Para segurança: **pré-mortem** da contenção/barreira e kill-switch **coerente com o desenho** (ver "Eventos raros").
- **Fidelidade à escala real:** o desenho (amostra, lote, ondas) é compatível com poder parar no meio?

### 6. Coleta e registro (quem, como, onde)
Defina **quem coleta, com que frequência, e onde registra** (caderno, planilha, ferramenta que o usuário já usa). Liste os campos a anotar. O registro em si é do usuário (ou de quem ele indicar); o assistente não programa a coleta sem pedido.

### 7. Rodar, ler, decidir
Preencha as seções 8–11 da ficha: execução, resultado (valor medido × baseline × critério), decisão e aprendizado.

## Eventos raros e de segurança [complementar — fora da base]
- **Métrica por exposição:** eventos ÷ unidades-tempo/uso (unidades-semana, ciclos, voos, aparelhos). Defina o **denominador** antes; sem ele não há baseline.
- **Regra dos três:** se em *n* unidades expostas **não houve nenhum evento**, o limite superior (~95%) da taxa é ≈ **3/n**. Amostra pequena (centenas) não detecta taxa de 10⁻⁵: escreva o **poder** ("este teste só detecta taxa ≥ X") e não o chame de "prova de segurança".
- **Liberação escalonada:** ondas (1% → 10% → 100%) com **limiar de parada pré-definido** e **kill-switch** (como interrompe, quem aciona, em quanto tempo). **Coerência desenho↔escala:** a remessa/lote/liberação **não pode ser entregue toda de uma vez** se o desenho depende de poder parar; se não puder escalonar, o kill-switch é nominal — diga isso.
- **O produto em campo é o experimento** quando só o campo gera volume: então decida **antes** o que contará como sinal (1 evento grave = parar? investigar?), quem monitora e a que frequência.
- **Critérios de parada** escritos antes (por gravidade: 1 evento de segurança, N eventos leves, desvio de métrica de apoio).
- **Teste em equipamento/sistema de risco** (acionar o dispositivo para reproduzir, mesmo "sem paciente/usuário"): exige **aprovação de quem responde pela segurança**, área sem pessoas expostas e plano de parada; pergunte antes "este teste pode agravar?" (ver `00-contencao-incidente.md`).
- **Pré-mortem da contenção/barreira:** "como esta barreira (inclusive a humana/procedimental) falha na condição mais dura?" e **FTA residual** ("depois da solução, que outras portas OU levam ao mesmo topo?").

## Simulação/análise de engenharia (sistema crítico) [complementar — fora da base]
Tipo de teste com **limite de dano zero**: simulador, banco de ensaio, análise (FTA/FMEA), revisão independente, certificação. Critérios de sucesso/falha **antes**; teste a solução contra **falhas além da que ocorreu** (outras entradas, fiação, modo comum, premissa de reação humana com falha real); registre as premissas e quem as validou.

## Validar a causa (investigação)
Antes de testar a solução, teste a **causa**: **controle positivo** (introduzir/reproduzir a causa produz o sintoma?) e **controle negativo** (removê-la, ou o caso sem ela, não produz?). Reprodução em ambiente isolado ou num subconjunto reversível. Se não for possível testar, a causa continua `[hipótese]` e a decisão é tomada sob essa condição, com aviso.

## Decisão: perseverar, pivotar ou parar
| Resultado | Decisão |
|---|---|
| Métrica convergiu ao alvo, critério de sucesso atendido | **Perseverar:** padronizar/ampliar (Fase 6) |
| Estagnou ou falhou, mas a causa-raiz parece certa | **Pivotar a solução** (nomeie o tipo de mudança: outra abordagem para a mesma causa, outro segmento, outro canal, zoom-in/zoom-out etc., catálogo em [[Lean Startup]]) e testar de novo |
| Falhou e a evidência sugere que a causa estava errada | **Voltar à Fase 3** (nova hipótese de causa) |
| Custo de continuar > valor esperado | **Parar** — registrar o aprendizado também é resultado |
| Inconclusivo | Aplicar o plano para "inconclusivo" definido antes (estender, aumentar amostra, trocar métrica) |
Pivotar não é "mudar de ideia": é uma mudança estrutural específica para testar uma nova hipótese. Pivôs sucessivos devem **acelerar** (ciclos cada vez mais curtos).

## Checklist antes de rodar
- [ ] Hipótese escrita no formato "supomos que...".
- [ ] Métrica e baseline definidos (e a fonte do baseline).
- [ ] Critérios de sucesso, falha e inconclusivo escritos.
- [ ] Amostra, controle, duração e "o que não muda" definidos.
- [ ] Quem coleta e onde registra.
- [ ] Riscos e como voltar atrás (evento raro: exposição, poder, ondas e critério de parada coerentes com o desenho).
- [ ] Usuário concorda que o teste responde à pergunta certa.

## Saída e avisos (não bloqueiam)
- **Esperado:** ficha preenchida (1–7) antes; resultado e decisão (8–11) depois.
- **Se o usuário quiser pular o teste:** avise o risco ("implantar sem aprendizado validado"), registre no Log; ofereça o menor teste possível (1 caso, 1 semana) como alternativa.
- Ao fim, `python tools/ps.py set <id> fase=5 status=em-teste` durante o teste.
