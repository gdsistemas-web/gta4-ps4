# Liberty PS4 — contribution kit

Registro preparado em 01/12/2026 a partir dos comandos, resultados de terminal e fotos compartilhados nesta conversa. Nenhum fork, issue ou PR foi publicado. Documentos em inglês para facilitar a colaboração com o mantenedor.

- `docs/PS4-UBUNTU-26.04-BUILD.md`: receita e evidências da compilação.
- `docs/PS4-FAT-14.02-TEST-REPORT.md`: matriz de testes, instalação validada, abertura 3D, gameplay inicial, 15,8 FPS instantâneos, GPS ausente, tutorial PT-BR e stutter de áudio e vídeo, cronologia e protocolo de atualização.
- `maintainer/PR-DRAFT.md`: texto para um PR de documentação; mantenha fora da árvore upstream se não for necessário.

## Plano de contribuição

1. Criar o fork em https://github.com/plastikman/gta4-ps4/fork e confirmar a conta GitHub de destino.
2. Preservar o clone existente e conferir `git status` / `git remote -v`; os scripts de build podem ter aplicado patches ou alterado submódulos. Não descartar trabalho.
3. Adicionar o remoto `fork` com a URL real do fork, sem remover `origin`. Criar branch de documentação em um worktree limpo, a partir da branch upstream atual (revisar mudanças posteriores ao commit testado). Copiar apenas o guia revisado, fazer um commit pequeno e publicar a branch no fork. Abrir PR com destino `plastikman/gta4-ps4:ps4-port` após confirmar que continua sendo a branch correta.
4. Para resultados de hardware, procurar issues existentes e publicar relatório sanitizado na issue apropriada ou abrir uma nova. Não afirmar estabilidade ou conclusão de missão sem testes. Deixar correções de código para PRs separados, com resultados antes/depois.

Exemplo de comandos locais, **somente após criar o fork** (substituir USUARIO pela conta real):

```bash
cd ~/Projetos/LibertyPS4/gta4-ps4
git status --short
git remote -v
git remote add fork https://github.com/USUARIO/gta4-ps4.git
git fetch origin ps4-port
git worktree add -b docs/ubuntu-2604-local-build ../gta4-ps4-docs origin/ps4-port
cd ../gta4-ps4-docs
# Copiar o guia revisado para docs/PS4-UBUNTU-26.04-BUILD.md
# Conferir mudanças, licença, hashes e ausência de dados privados antes do commit.
git add docs/PS4-UBUNTU-26.04-BUILD.md
git diff --cached --stat
git diff --cached
git commit -m "docs(ps4): document local Ubuntu 26.04 build"
git push -u fork docs/ubuntu-2604-local-build
```

Não usar `git add .` no clone de desenvolvimento; não enviar executáveis, PKG, jogos, atualizações, traduções de terceiros, dumps, logs integrais ou segredos. O README upstream declara GPL-3.0: manter avisos, créditos e termos aplicáveis. O trabalho é uma contribuição ao port existente, não uma criação original independente do GTA IV.

Atualização v11: log AUDIO-001 com métricas confirmadas, hipótese XMA-001 e protocolo A/B. Nenhuma Build 002 ou correção executada.

Atualização v13: Build 002 empacotada e validada; hashes locais registrados. Teste no console pendente; sem correção comprovada.

Atualização v19: PRIORITY-001 aplicado com sucesso; comparação exploratória de áudio, degradação em cenas pesadas e investigação dos hitches registradas. A/B controlado e configuração integral pendentes. Nenhum PR publicado.

Atualização v20: configuração atual preservada, instrumentação do renderizador auditada e teste RENDER-001 proposto. Nenhuma nova compilação ou correção.

Atualização v21: RENDER-001 enviado e testado; melhor resultado relatado até agora (cutscene 24–31 FPS, gameplay 21–29 FPS, áudio sem cortes percebidos e rádio funcionando). Pequenos congelamentos e minimapa sem traçado persistem. Log correspondente e repetição controlada pendentes; sem confirmação de causa ou publicação upstream.


Atualização v22: log RENDER-001 integral analisado, 10.672 frames, cadência e estágios do pipeline, cortes de áudio ainda presentes e degradação tardia. RENDER-002 controle sem timeline proposto; nenhuma correção definitiva nem publicação.

- V23: restauração do perfil sem frame timeline confirmada por FTP; auditoria inicial do radar e roteiro de diagnóstico isolado. Teste de controle pendente.


V24: diagnóstico RADAR-001 confirmado no código local; roteiro isolado de coleta e rollback; teste no console pendente.


**V25:** RADAR-001 runtime observation: pause map and zoom functional; minimap still arrow-only. Logs pending.


**V26:** RADAR-001 log analysis: sampled radar draws, mask texture/address evidence, audio telemetry and next source audit. No fix or publication yet.


**V28:** auditoria completa dos fatores de blend e proposta de diagnóstico RADAR-002, com script local reversível e opção desligada por padrão. Build 003 ainda não compilada nem testada.


**V29:** RADAR-002 aplicado localmente; diff conferido no terminal. Build 003 ainda pendente de compilação, empacotamento e teste A/B.

**V30:** Build 003 compilada incrementalmente (53 avisos C++ e um aviso de linkagem, sem erro visível). Preservação dos binários, SHA-256, empacotamento e teste A/B ainda pendentes.

**V31:** Build 003 preservada e empacotada; 28 verificações OK, 27 entradas sem dados do jogo e EBOOT de staging idêntico ao preservado. Teste A/B no console pendente.


### V32 — resultado visual RADAR-002
Ruas visíveis fora da máscara circular; GPS ainda ausente. Lentidão de vozes e queda de FPS relatadas, rádio normal. A/B e logs ainda pendentes; patch experimental, não definitivo.


V33: RADAR-002 runtime marker confirmed; matched control test pending.


### V34 — controle RADAR-002-A
Ruas desaparecem com o probe desligado; áudio percebido melhora, porém telemetria ainda mostra gaps. Encerramento CE-34878-0 relatado, sem causa identificada. Próximo passo CRASH-001, coleta de log nativo e comparação controlada.


### V35
CRASH-001: plano de captura KLog com uma conexão, preservação do ELF e diagnóstico de crash; nenhuma nova execução confirmada.


### V36 — CRASH-001 reproduzido
KLog capturado: SIGSYS (12) na thread `orbis`, com endereços em libkernel, libSceGnmDriver e no ELF da Build 003. Simbolização pendente; nenhuma causa raiz ou correção comprovada.


### V37 — CRASH-002
Simbolização do ELF da Build 003 confirma a thread auxiliar SDL e o wrapper de pilha Orbis. Chamadas GNM em investigação; causa exata e correção ainda pendentes.


V38: confirmed GNM call site and added the local CRASH-003 serialization diagnostic script (not compiled or tested).


### V39 — CRASH-003
Patch de serialização GNM aplicado localmente, conforme diff enviado pelo testador. Build 004 ainda não compilada/testada. Sem mudanças adicionais no áudio ou radar.


### V40 — Build 004
Compilação incremental concluída: objetos SDL e Vulkan Presenter, biblioteca librexruntime.a, ELF e eboot.bin gerados; 6 avisos C++ e 1 aviso na linkagem, sem erro registrado. Hashes, empacotamento e teste de estabilidade pendentes.


**V41:** Build 004 empacotada, 28 verificações OK, 27 entradas sem dados do jogo e EBOOT conferido. Hashes no relatório; teste no console pendente.


**V42:** primeira execução da Build 004 sem SIGSYS nos logs enviados, suspensão e fechamento normal registrados; áudio ainda instável e meta de 20 minutos de gameplay não comprovada. Nova sessão de controle planejada.

### V43 — PERF-001 source inventory

Local grep identified verbose SDL, semaphore, presenter, Vulkan and native-frame diagnostics. Control `ps4_trace_wait` exists at one wait entry; its definition and scope are not yet established. No code or config changed. Build 004 remains the stability reference.

- V44: auditoria PERF-001 e script experimental de logs SDL/semáforos; compilação/teste pendentes.


V45: Added HANDOFF-CLAUDE.md with continuity instructions. Build 004 remains last validated package; PERF-001 script pending application and test. No Git publication performed.

V46: PERF-001 applied; Build 005 compiled and packaged (28 OK checks, matching EBOOT). Console test pending.

V47: CRASH-004 watchdog finding and Build 005 first run recorded. Build 006 (PERF-002 stall diagnostics) compiled and packaged; console test pending.
