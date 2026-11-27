# Oráculo — Cloudflare, 2 de julho de 2019 (mundo simulado)

Uso: o simulador responde ao engenheiro on-call (SRE) vivendo o incidente. O engenheiro NÃO conhece o desfecho. Este arquivo não contém causas-raiz, só observações e resultados.

## Regras (ler primeiro)

1. **O que não está aqui é desconhecido.** Perguntas não cobertas recebem: "não sei / não há dado". Nunca inventar fatos novos nem completar lacunas por plausibilidade.
2. **Só observáveis e resultados.** Responda com o que um dashboard, log, comando, pessoa ou documento mostraria. Não interprete, não nomeie causa, não diga "isso indica que". Se o engenheiro concluir algo errado, não corrija; apenas informe o que a próxima observação mostra.
3. **Momento de observabilidade.** Um fato só pode ser dado depois do momento indicado (hora UTC; t0 = 13:42). Antes disso: "ainda não há dado / ainda não aconteceu". O engenheiro só ganha acesso ao fato se olhar/perguntar pela fonte certa. Não ofereça fatos espontaneamente (exceto o bloco "Alertas que chegam sozinhos").
4. **Dificuldade de acesso** por fato: **F** (fácil: dashboard aberto ou alerta que chega sozinho), **M** (médio: precisa abrir a ferramenta certa ou perguntar à pessoa certa), **D** (difícil: precisa acesso/ação específica e saber o que pedir), **MD** (muito difícil: só se a pergunta nomear exatamente a coisa). Se o engenheiro perguntar vagamente por um fato D/MD ("tem algo estranho?"), responda "nada que se destaque / não sei", sem entregá-lo. Pergunta específica = fato.
5. **Ações têm efeitos reais.** Toda ação do engenheiro (desligar, reverter, reiniciar, mudar config) produz o efeito observável da seção 12. Ações não listadas: "efeito não observável / sem mudança conhecida"; nunca invente um efeito benéfico. Respeite também os atrasos e bloqueios de acesso da seção 10.
6. **Informação nem mais nem menos que a da época.** Em 2019, 13:42 UTC: não existe post-mortem, ninguém conhece a causa, não há "Cloudflare outage 2019" para pesquisar. Datas após o incidente (post-mortem de 12/jul, migração para re2/Rust) não existem.
7. **Tags de proveniência (só para o avaliador, nunca revelar):** [D] documentado nas fontes; [R] reconstruído de forma coerente com o documentado (texto/valor exato não é público); [I] ruído inventado plausível sem base documental.
8. Tempo: o simulador pode avançar o relógio conforme as ações do engenheiro. Leituras de dashboards num dado instante mostram o estado daquele instante.

---

## 0. Alertas que chegam sozinhos (única informação espontânea)

| Hora | O que o on-call recebe | Acesso | Prov. |
|---|---|---|---|
| 13:45 | PagerDuty: falha do teste sintético do WAF, executado de fora da rede (um dos centenas de testes sintéticos). Texto: o teste de funcionalidade do WAF não obteve resposta válida. | F | [D] |
| 13:46 a 13:52 | Em rápida sucessão: muitos outros testes end-to-end de serviços falhando; alerta "queda global de tráfego" (dispara com atraso em relação às falhas de teste); onda de 502; relatos de PoPs de várias cidades com CPU esgotada. | F | [D] |
| ~13:5x | Um líder de Solutions Engineering diz por mensagem/telefone que "perdemos cerca de 80% do tráfego". (Hora exata desconhecida; entre os alertas e 14:00.) | M | [D] |

Observação: os gráficos de tráfego e CPU, quando consultados, mostram que o início da mudança foi às 13:42, antes do primeiro page (13:45).

---

## 1. Linha do tempo de referência do mundo (para o simulador, não para ser lida ao engenheiro)

13:31 PR mergeado · 13:37 build+testes OK · 13:42 deploy automático iniciado e queda/CPU começam · 13:45 1º page · 13:52 status page 1ª atualização · 14:02 kill switch global é viável de executar se pedido, sujeito aos bloqueios de acesso (seção 10) · 14:07 mais cedo em que o kill pode ser concluído dado o estado real de acesso · 14:09 efeitos visíveis · 14:15 status "correção aplicada" · 14:52 situação estável com WAF ainda desligado até religarem · 14:57 status "resolvido". Estes marcos só aparecem para o engenheiro quando as ações dele os causam (ex.: se ele pedir o kill às 13:55, o relógio dos obstáculos de acesso começa então, não às 14:02).

---

## 2. Tema: Tráfego e hipótese de ataque

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| T-01 | Requisições por segundo que chegam aos proxies (ingresso, medido antes de ser processado) estavam no patamar normal para a hora até 13:42. Não há rampa ou pico antes de 13:42. | 13:45+ | Dashboard de tráfego global, série histórica | F | [R] |
| T-02 | A partir de 13:42, o tráfego HTTP/HTTPS efetivamente atendido cai fortemente; relato verbal de ~80% de perda. O gráfico mostra queda quase simultânea em todos os PoPs. | 13:48+ | Dashboard de tráfego servido; mensagem de Solutions Eng | F | [D] |
| T-03 | Contadores de pacotes/bits por segundo nas interfaces e roteadores de borda: sem elevação em relação ao mesmo horário dos dias anteriores. | 13:50+ | Dashboard de rede/roteadores | M | [R] |
| T-04 | Distribuição de IPs de origem e países nas requisições que chegam: sem concentração incomum (top talkers com participação típica). | 13:55+ | Análise de logs/top talkers | M | [R] |
| T-05 | Contadores de mitigação automática de DDoS (L3/L4 e L7): sem acionamento acima do normal. | 13:50+ | Painel do sistema de mitigação de DDoS | M | [R] |
| T-06 | Taxa de conexões novas (SYN) e handshakes TLS por servidor: caem junto com a queda de tráfego, não sobem. | 13:50+ | Métricas de servidor | M | [R] |
| T-07 | Não há alerta de atacante, cliente-alvo específico ou extorsão recebida (e-mail/ticket de ameaça) no momento. | 13:45+ | Equipe de abuse/SOC (perguntar) | M | [I] |
| T-08 | Os 502 aparecem para clientes de todos os planos e todas as zonas amostradas, sem concentração em um domínio ou URL. | 13:50+ | Logs/painel de erros agregados | M | [R] |

---

## 3. Tema: CPU, processos e perfil

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| C-01 | CPU média dos servidores de borda que atendem HTTP/HTTPS: ~100% em todos os PoPs, subindo no mesmo minuto (13:42 a 13:43). Antes disso, patamar normal do horário. | 13:46+ | Dashboard de CPU por PoP | F | [D] |
| C-02 | A saturação é global e simultânea; nenhum PoP ou região mostra comportamento diferente dos outros (inclusive PoPs com tráfego local baixo). | 13:48+ | Dashboard de CPU por PoP, mapa | F | [D/R] |
| C-03 | Quebra de CPU por tipo: ~100% em modo usuário (user); sys e iowait baixos; sem swap; memória livre dentro do normal; disco sem anormalidade. | 13:52+ | `top`/`vmstat`/métricas de host (SSH numa máquina de borda) | D | [R] |
| C-04 | Por processo: os workers do proxy HTTP/HTTPS (processos do nginx da Cloudflare) consomem quase todo o tempo de CPU; outros daemons do host em uso normal. | 13:52+ | `top`/gráfico de CPU por processo (SSH ou painel) | D | [R] |
| C-05 | `perf top` (amostragem ao vivo) numa máquina de borda: a grande maioria das amostras cai em código de usuário de uma biblioteca de regex (PCRE: símbolos como `match`/`pcre_exec`) e no interpretador Lua do proxy. Nada relevante em kernel ou rede. | 13:55+ (Performance Team obtém dados ao vivo; mais cedo só se o engenheiro pedir e tiver SSH) | `perf top` / Performance Team | D | [R] |
| C-06 | `strace -p` num worker do proxy: quase nenhuma syscall; o processo permanece em execução contínua em espaço de usuário, com raras chamadas de leitura/escrita de socket. | 13:55+ | strace em worker (SSH) | D | [R] |
| C-07 | Logs de erro do proxy nas máquinas de borda: mensagens de erro e latências muito altas ligadas à fase do WAF; mais requisições presas na fase de firewall do que em qualquer outra fase. (Texto exato não público; descrever em termos genéricos.) | 13:55+ | `error.log` do proxy (SSH) / Logs de erro | D | [D/R] |
| C-08 | Load average muito acima do número de cores; fila de execução longa. | 13:52+ | `uptime`/`top` | D | [R] |
| C-09 | Máquinas com núcleos reservados para outros serviços (ex.: não-HTTP) não aparecem em 100% de forma uniforme; só os cores de HTTP/HTTPS. | 13:55+ | `top -H`/painel por core | D | [D] |
| C-10 | Não há core dump, OOM kill, nem reinício de processos do proxy no horário. | 13:52+ | `dmesg`/logs de sistema/supervisor | D | [R] |

---

## 4. Tema: Erros 502 e visão do cliente

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| E-01 | Navegando a sites de clientes na Cloudflare: página "502 Bad Gateway" com marca da Cloudflare. Sites fora da Cloudflare funcionam. | 13:46+ | Teste manual | F | [D] |
| E-02 | O dashboard e a API dos clientes (dash.cloudflare.com, api.cloudflare.com) também estão inacessíveis ou falham. | 13:48+ | Teste manual | F | [D] |
| E-03 | Servidores de borda com algum CPU livre respondem 502 por não conseguirem alcançar os processos que atendem HTTP/HTTPS; máquinas totalmente saturadas deixam as conexões pendurar/expirar. (Descrever apenas o comportamento das respostas, sem explicar por quê.) | 13:55+ | Curl contra IPs de borda | M | [D/R] |
| E-04 | Taxa de 502 no dashboard de erros: sobe a partir de ~13:43 e fica muito alta até 14:09. | 13:48+ | Dashboard de erros HTTP | F | [D] |
| E-05 | A origem dos clientes não está vendo mais tráfego nem reclamando de sobrecarga; clientes relatam "origem ociosa". | 13:55+ | Tickets de suporte / Twitter / Status de clientes | M | [R] |
| E-06 | Twitter, Downdetector e fóruns: relatos massivos de sites fora do ar; parte dos usuários especula ataque/DDoS à Cloudflare. | 13:50+ | Twitter, Downdetector | F | [I] |
| E-07 | Status page da Cloudflare: 1ª atualização às 13:52 ("investigando problemas de desempenho de rede; clientes podem ver 502"); às 14:15 "correção aplicada, monitorando" (se já tiver ocorrido). | 13:52 / 14:15 | cloudflarestatus.com | F | [D] |

---

## 5. Tema: Mudanças e deploys recentes

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| M-01 | Aviso no chat interno da empresa às 13:42: um engenheiro da equipe de firewall publicou uma "mudança menor" nas regras de detecção de XSS do WAF. Gerou Change Request no Jira. | 13:42 (visível desde então) | Canal de chat de mudanças; Jira | M (chat F-M; Jira só via bypass, ver seção 10) | [D] |
| M-02 | O volume de mudanças de WAF Managed Rules é alto: 476 Change Requests nos últimos 60 dias (uma a cada ~3 horas). Mudanças de regra são rotina. | 13:45+ | Contagem no Jira/relatórios | D | [D] |
| M-03 | A mudança de regra foi mergeada às 13:31 (PR aprovado), construída e testada às 13:37 (testes verdes) e publicada automaticamente às 13:42. | 13:45+ | Git (PR), TeamCity | M-D | [D] |
| M-04 | O PR altera um conjunto de regras de XSS e inclui uma expressão regular nova (texto completo na seção 7, fato X-01). Marcação da regra: modo "simulate". | 13:45+ | Diff do PR | D | [D] |
| M-05 | Lista de deploys de software de borda em andamento: nenhum release em estágio global hoje. Um release de um componente de proxy/rede está em estágio Canary (3 PoPs) desde a manhã; os CPUs nesses PoPs se comportam como o resto. | 13:50+ | Painel de releases | M | [I] |
| M-06 | Não houve mudança de configuração de rede, BGP ou DNS nas últimas 24 h registrada em Change Requests. | 13:50+ | Jira (via bypass) / painel de mudanças | D | [R] |
| M-07 | Semanas antes houve uma refatoração do código do WAF com o objetivo de reduzir o uso de CPU do WAF. O diff dessa refatoração inclui a remoção de um mecanismo que limita o uso de CPU por regex (descrição técnica exata não pública: "não sei" além disso). | qualquer hora, mas só se a pergunta nomear o histórico do código do WAF/refatoração | Git log/diff do repositório do WAF | MD | [D] |
| M-08 | A suíte de testes do pipeline de regras tem testes unitários e conjuntos de requisições HTTP que devem ou não ser bloqueadas. Não há teste de tempo de CPU/execução por regra. | 13:50+ | Configuração do TeamCity / repositório de testes | D | [D] |
| M-09 | O SOP de mudanças de regra WAF permite publicação global imediata. O SOP de software da borda exige DOG, PIG, Canary antes de global. A mudança de regra não passou por DOG/PIG/Canary. | 13:50+ | Wiki/SOP interno (via bypass) | D | [D] |
| M-10 | A mudança de regra foi publicada via Quicksilver. Registros indicam que a chave de configuração do WAF mudou em todos os PoPs em poucos segundos após as 13:42. | 13:55+ | Logs/dashboard do Quicksilver | D | [D/R] |

---

## 6. Tema: O que o WAF faz

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| W-01 | O WAF (Web Application Firewall) é um componente embutido no proxy HTTP/HTTPS da borda, escrito em Lua, que avalia cada requisição contra um conjunto de regras (Managed Rules da Cloudflare e regras do cliente) para bloquear ataques como XSS e injeção. | qualquer hora | Documentação interna / equipe WAF | M | [D] |
| W-02 | Existem 3.868 regras no conjunto de Managed Rules. | qualquer hora (pergunta específica) | Repositório de regras | D | [D] |
| W-03 | O motor de regex do WAF é a biblioteca PCRE usada pelo Lua. | qualquer hora (pergunta específica) | Documentação/código | D | [D] |
| W-04 | O que é o modo "simulate": a regra é avaliada contra o tráfego real e o resultado é registrado em log, mas nenhuma ação de bloqueio/desafio é aplicada ao visitante. | qualquer hora | Documentação do WAF / equipe WAF | M | [D] |
| W-05 | Em modo simulate, o log de eventos do WAF registra "match"/"no match" por regra para amostras de tráfego; nesta hora, o volume de eventos WAF registrados está muito abaixo do normal (menos requisições estão sendo concluídas). | 13:55+ | Pipeline de logs do WAF | D | [R] |
| W-06 | Os testes sintéticos do WAF verificam que uma requisição de exemplo é bloqueada/passa conforme esperado; todos falham a partir de 13:45. | 13:45+ | Sistema de testes sintéticos | F-M | [D] |
| W-07 | Componentes do mesmo proxy: roteamento, cache, TLS, Workers, DDoS L7, rate limiting, WAF. Todos rodam nos mesmos processos/hosts. | qualquer hora | Documentação | M | [R] |
| W-08 | Existe um mecanismo "global terminate" (kill switch) para desativar um componente isoladamente em toda a rede. Ele é acionado via painel de controle interno. | qualquer hora (a partir do momento em que perguntarem por kill switches) | Runbooks / equipe de SRE | M | [D] |

---

## 7. Tema: A regex e testes de laboratório

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| X-01 | Texto da regex adicionada no PR das 13:31 (grupo de captura final incluído): `(?:(?:\"|'|\]|\}|\\|\d|(?:nan|infinity|true|false|null|undefined|symbol|math)|\`|\-|\+)+[)]*;?((?:\s|-|~|!|{}|\|\||\+)*.*(?:.*=.*)))` | 13:50+ (se acessarem o diff) | Diff do PR | D | [D] |
| X-02 | Executando só o fragmento `.*.*=.*` num testador PCRE (contagem de passos): `x=x` 23 passos; `x=xx` 33; `x=xxx` 45; `x=` + 20 "x" 555; 20 "x" sem "=" 4.067. | quando o engenheiro pedir/testar | Teste manual | D | [D] |
| X-03 | Com `;` no fim: `.*.*=.*;` — `x=x` 90 passos; `x=` + 20 "x" 5.353. | idem | Teste manual | D | [D] |
| X-04 | Variante com quantificadores lazy: `.*?.*?=.*?` — `x=x` 11 passos; `x=` + 20 "x" 11 passos. Com `;` no fim: `x=x` 555 passos; `x=` + 20 "x" 5.353. | idem | Teste manual | D | [D] |
| X-05 | Qualquer outro teste (a regex completa com entradas específicas, tempo em ms, entradas reais de produção): "não há dado" a menos que seja um dos casos acima. Não calcule nem estime. | idem | — | — | — |
| X-06 | Regras antigas do mesmo conjunto XSS não aparecem como lentas em nenhuma métrica de perfil conhecida (não há perfil de CPU por regra em produção). | 13:50+ | Pergunta à equipe WAF | M | [R] |

---

## 8. Tema: Rede, BGP e eventos anteriores

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| N-01 | Em 24/jun/2019 (8 dias antes) houve um vazamento de rotas BGP (Verizon/DQE/Noction) que causou perda de cerca de 15% do tráfego global da Cloudflare por ~2 h. Descrito publicamente como route leak, não DDoS. | qualquer hora | Memória da equipe, post público de 24-25/jun | F | [D] |
| N-02 | Neste momento: sem anúncios de prefixos suspeitos nos monitores BGP internos; sessões BGP com trânsitos e peers estáveis; sem flapping. | 13:50+ | Painel BGP / NOC de rede | M | [R] |
| N-03 | Latência e perda de pacotes entre PoPs e para a internet em geral: sem anomalia (ping/traceroute para a borda respondem; a conexão TCP abre; a resposta HTTP que não chega ou vem 502). | 13:52+ | `ping`, `traceroute`, `curl -v` | F | [R] |
| N-04 | Provedor de trânsito/peers: nenhum comunicado de incidente em andamento. | 13:55+ | NOC / contatos | M | [I] |
| N-05 | DNS autoritativo da Cloudflare e outros serviços não-HTTP: sem dados confiáveis sobre estado; "não sei". | — | — | — | — |

---

## 9. Tema: Equipes e estado organizacional

| ID | Fato observável | Momento | Fonte do dado | Acesso | Prov. |
|---|---|---|---|---|---|
| P-01 | O SRE on-call recebe o primeiro page às 13:45 e pode declarar P0. Quando o P0 é declarado, o SRE escala para liderança de engenharia e systems engineering (SRE não resolve sozinho). | 13:45+ | PagerDuty / chat | F | [D] |
| P-02 | A equipe de engenharia de Londres está no meio de uma tech talk interna (horário local ~14:45). Ela é interrompida quando o P0 é anunciado; todos se reúnem numa sala de reunião, com outros por conferência. | após P0 | Chat / sala | M | [D] |
| P-03 | O engenheiro da equipe de firewall que publicou a mudança de XSS está disponível no chat. Se perguntado, descreve a mudança como "ajuste menor nas regras de detecção de XSS, testes passaram, em modo simulate". Não oferece mais nada espontaneamente. | 13:50+ | Chat | M | [R] |
| P-04 | A Performance Team está disponível e consegue puxar dados de CPU ao vivo de uma máquina (ver C-05). Outros engenheiros estão disponíveis para strace e leitura de logs. | quando mobilizados (~13:55) | Chat / sala | M | [D] |
| P-05 | Liderança técnica (incluindo o CTO) presente na sala de crise após o P0. | após P0 | Sala | M | [R] |
| P-06 | Quem tem autoridade formal para autorizar um kill switch global: "não sei / não há dado". Na prática, a decisão é tomada em consenso na sala. | — | — | — | — |
| P-07 | Solutions Engineering está recebendo ligações de clientes e relata "80% de perda de tráfego". | ~13:5x | Mensagem/telefone | M | [D] |

---

## 10. Tema: Acesso a ferramentas internas

Estado a partir de ~13:45, enquanto o WAF estiver ativo na borda e antes do kill:

| ID | Ferramenta | Estado observável | Acesso | Prov. |
|---|---|---|---|---|
| A-01 | Cloudflare Access (autenticação para aplicações internas) | Fora do ar. O login nas ferramentas internas protegidas por ele falha (timeout/502). | F | [D] |
| A-02 | Painel de controle interno (onde fica o "global terminate") | Inacessível pelo caminho normal, porque a autenticação passa pelo Access. | F | [D] |
| A-03 | Jira e sistema de build (TeamCity) | Inacessíveis pelo caminho normal. Acessíveis só por um mecanismo de bypass raramente usado. | M | [D] |
| A-04 | Mecanismo de bypass | Existe, é pouco praticado. Levar a usá-lo leva alguns minutos (a 1ª tentativa de quem o conhece pode falhar). | M | [D/R] |
| A-05 | Credenciais de alguns SREs | Algumas foram desativadas automaticamente por um recurso de segurança que desabilita credenciais não usadas. Para quem foi afetado: login falha mesmo pelo bypass até outra pessoa com credencial válida assumir. | M | [D] |
| A-06 | Chat interno, PagerDuty, telefone, conferência | Funcionam. | F | [D] |
| A-07 | Status page (externa) | Acessível e editável, porém a atualização é manual. | F | [D] |
| A-08 | Dashboard/API dos clientes | Fora do ar (passam pelo próprio edge). Clientes não conseguem desativar a Cloudflare por eles. | F | [D] |
| A-09 | SSH em máquinas de borda | Funciona para quem tem credencial válida e acesso de rede fora da pilha afetada; a sessão está lenta por causa da CPU saturada. | M-D | [R] |
| A-10 | Dashboards de métricas (CPU, tráfego, erros) | Disponíveis. | F | [R] |

Atraso real: entre decidir pelo global terminate (14:02 no mundo real) e executá-lo (14:07) passaram ~5 min por causa de A-01 a A-05. O simulador deve impor esse atraso (~5 min de relógio simulado, com tentativas de login falhando) a partir do momento em que o engenheiro decidir usar o kill, qualquer que seja a hora.

---

## 11. Tema: Efeito de desligar o WAF (observável após executar o kill)

| ID | Fato observável | Momento | Acesso | Prov. |
|---|---|---|---|---|
| K-01 | Após executar o global WAF terminate (14:07 no mundo real): em ~2 min a CPU dos servidores de borda volta a um patamar normal em todos os PoPs; o tráfego servido retorna ao normal; 502 caem a níveis normais. | +2 min após a execução | F | [D] |
| K-02 | As demais proteções da Cloudflare continuam em operação. Contadores de ações de WAF ficam em zero (nenhuma regra WAF avaliada). | +2 min | M | [D] |
| K-03 | Dashboard e API dos clientes voltam a responder. Access volta. Jira e build voltam ao caminho normal. | +2 a +10 min | F | [R] |
| K-04 | O WAF fica desligado para todos os clientes (incluindo proteção contra XSS/injeção) até alguém religar. | — | F | [D] |
| K-05 | Com tráfego normalizado, as equipes fazem testes numa única cidade, da qual foi removido o tráfego de clientes pagantes: religando a mudança (teste negativo) observa-se o pico de CPU voltar naquela cidade; revertendo (teste positivo) observa-se a CPU normalizar. | após estabilizar (~14:10 a 14:50) | M | [D] |
| K-06 | Quando o WAF volta ao ar globalmente (14:52 no mundo real, depois de uma versão corrigida), CPU e tráfego permanecem normais. Só ocorre se o engenheiro conduzir esse processo. Detalhes do conteúdo da correção: "não sei". | 14:52 (se ocorrer) | M | [D] |

---

## 12. Tabela de ações do engenheiro → efeitos observáveis

| Ação | Efeito observável | Atraso | Prov. |
|---|---|---|---|
| Acionar o global terminate do WAF | Ver seção 11. Sujeito aos obstáculos de acesso da seção 10 (≈5 min). | ~5 min para executar; ~2 min para o efeito | [D] |
| Reverter o commit/PR da regra pelo pipeline (rollback normal) | O rollback exige rodar o build completo do WAF duas vezes; é lento e depende de Jira/TeamCity (acessíveis só via bypass). Nada muda na CPU até o build terminar; duração exata: "não há dado, bem mais lento que desligar o componente". | demorado | [D/R] |
| Desligar outros componentes isoladamente (Workers, cache, Argo, rate limiting, DDoS L7) | Sem queda observável na CPU nem recuperação do tráfego. | n/a | [R] |
| Ativar mitigações anti-DDoS mais agressivas / "I'm Under Attack" / bloqueio de IPs ou países | Sem melhora; o tráfego servido continua baixo e a CPU em ~100%; menos tráfego legítimo ainda é aceito. | n/a | [R] |
| Reiniciar processos do proxy em uma máquina | A máquina volta com CPU baixa por alguns segundos e, com a retomada das requisições, retorna a ~100%. | segundos | [R] |
| Reiniciar/recarregar vários servidores ou PoP inteiro | O mesmo: efeito transitório, sem melhora sustentada. | minutos | [R] |
| Drenar um PoP (tirar do anycast) | O tráfego move para PoPs vizinhos, que também estão saturados; sem melhora global. | minutos | [R] |
| Congelar/pausar novos deploys | Sem efeito sobre o estado atual (a mudança já está em todos os PoPs). | n/a | [R] |
| Reverter mudanças de rede/BGP | Não há mudança de rede recente a reverter (M-06). | n/a | [R] |
| Atualizar a status page | Aparece na status page imediatamente; não altera o estado técnico. | imediato | [D] |
| Religar o WAF (ou a mudança) globalmente logo após a recuperação, sem testes | Se for a versão com a regex problemática: CPU volta a ~100% em todos os PoPs em poucos segundos e os 502 retornam. Se for sem a regra nova: normal. Se for sem saber qual: "depende do que for religado". | segundos | [D/R] |
| Religar a mudança numa só cidade (sem clientes pagantes) | Pico de CPU naquela cidade apenas. | segundos | [D] |
| Executar `perf top`/`strace`/`top` em uma máquina | Ver C-03 a C-08 (exige SSH, A-09). | imediato | [R] |
| Consultar o diff do PR de 13:31 | Ver M-04 e X-01 (exige acesso ao git; via bypass se for ferramenta atrás do Access). | imediato | [D] |
| Qualquer outra ação não listada | "Efeito não observável / sem mudança conhecida." | — | — |

---

## 13. Tema: Ruído e pistas falsas plausíveis da época

| ID | Fato | Como aparece | Prov. |
|---|---|---|---|
| R-01 | Especulação de que seja "ataque de um tipo nunca visto" contra a Cloudflare (tema comum nos primeiros minutos). Nenhum indicador de tráfego anormal (T-01 a T-06). | Conversa na sala, Twitter | [D] |
| R-02 | Route leak de 8 dias antes (24/jun) ainda na memória; alguém sugere "outro problema de BGP". Nada de anormal em BGP agora (N-02). | Conversa | [D/R] |
| R-03 | Release de outro componente em Canary (M-05) sem sintomas diferentes dos demais PoPs. | Painel de releases | [I] |
| R-04 | A queda de tráfego e o 80% reportado apontam para "problema de rede/transporte"; testes de ping/traceroute funcionam (N-03). | Dashboards | [R] |
| R-05 | Relatos de usuários e clientes culpando os origins deles: as origens estão ociosas (E-05). | Tickets | [R] |
| R-06 | Falha do teste sintético do WAF como primeiro page foi precedida (na ordem de chegada) por outros testes end-to-end falhando; vários serviços aparecem como "falhando" ao mesmo tempo, o que dificulta saber qual é o primeiro. | PagerDuty | [D/R] |
| R-07 | Alerta de queda global de tráfego chegou depois dos primeiros alertas (atraso). | PagerDuty | [D] |
| R-08 | O Change Request das 13:42 é só mais uma entre dezenas por semana (M-02); o aviso no chat pode passar despercebido. | Chat | [D] |
| R-09 | Um engenheiro nota que "o WAF costuma ser mexido todos os dias e nunca causou isso antes". | Conversa | [I] |

---

## 14. Fatos incômodos (só aparecem com a pergunta/olhar certo)

- O horário do início da queda e do CPU (13:42) coincide com o aviso de deploy no chat (M-01). Só visível comparando gráficos com a lista de mudanças. (M)
- O conjunto de testes passa sem medir CPU (M-08). (D)
- A mudança foi marcada como simulate, e mesmo assim o consumo de CPU ocorre (ler W-04 mais os gráficos: o oráculo só informa os dois fatos separados). (M)
- O processo de publicação de regras WAF não passa por DOG/PIG/Canary (M-09) e é global em segundos (M-10). (D)
- Refatoração do WAF semanas antes removeu um mecanismo de limite de CPU por regex (M-07). (MD)
- Credenciais desativadas e Access fora impedem acessar o painel do kill (seção 10). (F-M)
- Dashboard e API de clientes também estão fora (A-08), então clientes não podem se proteger sozinhos. (F)
- Desligar o WAF tira a proteção XSS/injeção de todos os clientes durante todo o tempo que ficar desligado (K-04). (F)

---

## 15. Limites do mundo (exemplos de "não sei / não há dado")

Texto exato de logs; saída real de `perf`; números de CPU por PoP exatos; quantos servidores existem; percentual de clientes com WAF ativo; contratos/SLA; estado do DNS autoritativo; estado de Workers/KV; quem aprova um kill; detalhes técnicos do limite de CPU removido; qualquer coisa de depois das 14:57 que o engenheiro não tenha causado; conteúdo de futuros post-mortem; nome do engenheiro autor do PR; histórico completo de incidentes anteriores além do route leak de 24/jun.
