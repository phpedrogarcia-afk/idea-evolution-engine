# PROJECT-COMPASS.md — Bússola Canônica do FioIdeias

> **PONTO DE ENTRADA DE CONTINUIDADE PARA QUALQUER IA, AGENTE OU COLABORADOR.**
>
> Este documento existe para impedir perda de direção entre chats, modelos, sessões e branches. Ele resume **por que o FioIdeias existe, o que ele protege, o que já foi provado, o que foi descartado, onde estamos e qual incerteza deve ser atacada agora**.
>
> **Última consolidação:** 2026-11-27.
>
> **Regra:** esta bússola é um roteador e um resumo operacional. Ela **não substitui** `docs/GOVERNANCE-INVARIANTS.md`, `docs/DECISIONS-LEDGER.md`, specs versionadas, código ou testes. Em caso de conflito, siga `docs/SOURCE-OF-TRUTH.md` e verifique o Git real antes de agir.

---

## 1. A origem: por que o projeto foi criado

Boas ideias raramente nascem prontas. Elas surgem como intuições, incômodos, possibilidades e relações ainda malformadas. Um humano consegue melhorar uma ideia conversando com diferentes IAs, levando uma resposta para outra, pedindo crítica, reconstrução e nova síntese. O problema é que, nesse fluxo manual, o humano vira o roteador: escolhe modelo, contexto, função, sequência, o que preservar, quando repetir e quando parar.

O **Idea Evolution Engine / FioIdeias** nasceu para automatizar e disciplinar esse processo **sem entregar às máquinas a soberania sobre a ideia**.

Fluxo fundador:

```text
CENTELHA HUMANA
      ↓
ESTRUTURA
      ↓
INVESTIGAÇÃO DELIBERATIVA
      ↓
EVIDÊNCIA + CONTRADIÇÃO + ALTERNATIVAS
      ↓
CONVERGÊNCIA SUFICIENTE
      ↓
READY TO TEST
      ↓
REALIDADE
      ↓
NOVO CONHECIMENTO
```

A primeira hipótese prática sempre foi simples: **uma condução estruturada deve maturar uma ideia melhor do que uma resposta genérica ou uma conversa longa sem contrato**.

---

## 2. O que o FioIdeias é

O FioIdeias é um **sistema de maturação e investigação deliberativa de ideias humanas**.

Ele deve:

- preservar a intenção e a autoria do humano;
- separar fonte, interpretação, hipótese e evidência;
- revelar premissas, contradições, riscos, alternativas e incertezas;
- produzir ganho conceitual, não apenas mais texto;
- explorar caminhos sem congelar cedo demais uma implementação;
- indicar o próximo passo que mais reduz a incerteza relevante;
- registrar o que aconteceu de forma auditável;
- terminar quando a próxima fonte de conhecimento precisa ser a realidade, não outra rodada de prosa.

A IA pode propor, criticar, explorar e sintetizar. **O humano continua soberano sobre intenção, valores, mudanças materiais e decisões normativas.**

---

## 3. O que o FioIdeias NÃO é

- Não é um gerador de pitches ou startups por volume.
- Não é um chat infinito entre agentes.
- Não é uma votação entre modelos.
- Não é uma máquina autônoma de verdade.
- Não transforma precisão textual em evidência.
- Não presume que mais agentes, mais etapas ou mais tokens significam mais inteligência.
- Não deve modificar silenciosamente a intenção original para produzir uma resposta “melhor”.
- Não deve confundir uma hipótese de implementação com o objetivo da ideia.
- Não é o FioOS. O IEE governa epistemologia e maturação; FioOS, se usado no futuro, governa execução, ferramentas, sandbox, budgets e autoridade operacional.

---

## 4. Constituição operacional — regras que não podem ser esquecidas

### 4.1 Soberania e verdade

- **Capability != Authority.**
- **Memory != Evidence.**
- **ToolResult != Truth.**
- O usuário é a autoridade final sobre intenção e valores.
- Saída de LLM é proposta, nunca autoridade canônica por si só.
- Toda alegação importante deve distinguir `FACT / UNKNOWN / INFERENCE / RECOMMENDATION` ou usar o vocabulário epistemológico do projeto.

### 4.2 Progresso

- **Progress over Prose.**
- Texto maior não é maturação melhor.
- Uma etapa só se justifica se alterar evidência, decisão, cobertura, hipótese ou incerteza material.
- **Do not pay twice for the same uncertainty.**
- **Implement → prove → freeze → move.**
- Resultado fechado não é reaberto sem nova evidência material.

### 4.3 Engenharia

- **Deterministic First.**
- Use IA onde julgamento semântico é necessário; use código determinístico onde certeza mecânica é possível.
- **REUSE-BEFORE-INVENT / BEFORE INVENTING, HARVEST.**
- Nenhuma tecnologia entra por fama. Precisa de gap receptor, hipótese testável e critério KEEP/KILL/DEFER.
- **Simple before platform.**
- Multiagente não é default.
- Provider é infraestrutura substituível; intenção humana não é.

### 4.4 Pesquisa

Toda pesquisa deve terminar em uma consequência explícita:

- `ADOPT` — entra no produto;
- `EXPERIMENT` — merece teste controlado;
- `DEFER` — promissor, mas não prioritário;
- `KILL` — não agrega o suficiente;
- `DATA` — vira evidência/corpus, sem entrar no produto agora.

Pesquisa que não pode plausivelmente melhorar a maturação real não deve sequestrar o projeto.

---

## 5. Doutrina atual — síntese da direção aprendida

```text
SOURCE FIRST
SCHEMA STRICT
SEMANTICS BY AI
MECHANICS BY CODE
EVAL BEFORE CHANGE
REPAIR ONLY ON EVIDENCE
PROVIDER IS REPLACEABLE
USER INTENT IS NOT
```

Interpretação:

1. **SOURCE FIRST** — primeiro entender o que a fonte humana realmente contém.
2. **SCHEMA STRICT** — se o domínio possui vocabulário fechado, o modelo não pode inventar valores livres.
3. **SEMANTICS BY AI** — exploração, crítica, síntese e julgamento semântico são trabalho da IA.
4. **MECHANICS BY CODE** — IDs, enums, referências, integridade, provenance e limites são responsabilidade determinística.
5. **EVAL BEFORE CHANGE** — medir o defeito antes de redesenhar.
6. **REPAIR ONLY ON EVIDENCE** — reparo focado, não nova ideação indiscriminada.
7. **PROVIDER IS REPLACEABLE** — arquitetura não deve depender de uma empresa/modelo específico.
8. **USER INTENT IS NOT** — preservar a ideia é requisito constitucional.

---

## 6. História científica que orienta o produto

O projeto já aprendeu algo importante: **mais etapas não significam mais valor**.

Experimentos anteriores mostraram que pipelines fixos e longos podem gastar muitas chamadas antes de descobrir que não houve ganho. Isso levou ao **Lean IEE / Lean L1 + Early Epistemic Gate**: uma primeira passada forte, seguida de verificação e escalação apenas quando houver gap real.

A V1/V1.1 consolidou:

- proveniência;
- autoridade humana;
- precisão ≠ evidência;
- limite de chamadas;
- falha representável;
- semântica de `READY_TO_TEST`;
- guards determinísticos;
- produto utilizável por CLI/UI local.

**Não reabrir essa base por preferência estética.**

---

## 7. O caso Fiobase — por que a V1.2 existe

Fiobase foi uma ideia real submetida ao FioIdeias. O resultado V1.1 foi considerado medíocre: reduziu cedo demais uma ideia multifacetada a uma solução estreita, perdeu parte da riqueza da intenção, explorou pouco mecanismos e alternativas e entregou pouco ganho conceitual.

Fiobase tornou-se o **caso de falha real que motivou a V1.2**.

Importante:

- o objetivo NÃO é “reescrever manualmente a resposta da Fiobase”;
- o objetivo é **corrigir o mecanismo do FioIdeias para que Fiobase e futuras ideias voltem materialmente mais maduras**;
- o conteúdo bruto privado da Fiobase e corpus de pesquisa **não devem ser copiados para este repositório público**.

Pergunta de prova:

> Se a mesma Fiobase entrar no FioIdeias atual, ela volta reconhecivelmente como a mesma ideia, porém mais clara, rica, criticada e útil — sem perder intenções materiais?

Essa pergunta ainda não foi respondida com um artefato V1.2 válido.

---

## 8. V1.2 — o que já está implementado

**Branch de desenvolvimento:** `fioideias/v1.2-maturation`

**Snapshot verificado em 2026-11-27:** `e1444607eb003d93f02ef670b6232c8208900a2b`

**Release/base estável em `main`:** `dc53dc56d821d8e8a4f2fcb9865f8afcca6572c1`

A branch V1.2 está à frente do `main` e contém M1–M5.

### M1 — contrato e compatibilidade

- schema 1.1 aditivo;
- intent ledger tipado;
- origem e tratamento explícitos;
- compatibilidade histórica preservada.

### M2 — Strong First Pass

- substitui “estruturação mínima” por maturação forte em uma passagem;
- `current_form` explícita;
- ledger de intenções;
- caminhos candidatos;
- insights;
- decisões abertas;
- próximo passo ligado a incerteza quando aplicável.

### M3 — Deterministic Maturation Coverage

Gate estrutural separado do Early Epistemic Gate.

Ele detecta problemas mecânicos/estruturais e pode devolver:

- `NO_BLOCKING_GAP_DETECTED`;
- `REPAIR_REQUIRED`.

**Limite crucial:** `NO_BLOCKING_GAP_DETECTED` NÃO prova preservação semântica, verdade ou qualidade.

### M4 — Focused Repair

- um único reparo tipado focado em issues detectadas;
- não reinicia brainstorming;
- teto global de duas chamadas lógicas;
- falha/incompletude termina explicitamente como `UNRESOLVED`.

### M5 — UI de maturação

Hierarquia principal:

```text
Forma Atual
→ O que descobrimos
→ Caminhos considerados
→ Incerteza / próximo passo
→ Decisões abertas
```

Detalhes epistêmicos ficam no laboratório.

Última baseline V1.2 M5 conhecida: **637 passed, 0 failed, 1 warning conhecido**, com validação visual offline em desktop/tablet/mobile.

---

## 9. O que AINDA NÃO foi provado

M1–M5 estão implementados e testados estruturalmente, mas:

> **não existe ainda evidência suficiente de que a V1.2 melhora a maturação real da Fiobase.**

A autópsia posterior identificou o gargalo principal:

### Gargalo: cobertura semântica independente

O pipeline ainda não prova independentemente que todas as intenções relevantes da fonte chegam à `Current Form`.

O próprio modelo que transforma a ideia também produz parte da representação usada para checar preservação. Isso pode criar um ponto cego.

A direção de longo prazo, caso a evidência confirme perda real, é separar:

```text
IDEIA ORIGINAL
     ↓
SOURCE CONTRACT
     ↓
MATURATION ENGINE
     ↓
DETERMINISTIC COMPILER
     ↓
SEMANTIC COVERAGE
     ↓
PRESENTATION
```

**Não implementar essa arquitetura inteira antes de observar um artefato V1.2 válido e medir a perda.**

---

## 10. FioCorpus e pesquisa aplicada

Foi construído localmente um **FioCorpus v0.1** a partir de falhas e contrastes históricos.

Estado resumido:

- FC-001 a FC-007;
- PAIR-001;
- corpus validado por hashes;
- nenhum caso deve ser inventado para preencher lacunas;
- `TRAINING_READY = 0` na v0.1.

Uso pretendido:

- regressão;
- benchmark interno;
- futura avaliação;
- potencial especialização/fine-tuning quando houver dados suficientes.

**Política de privacidade:** corpus e evidências privadas ficam localmente, fora de Git e fora de uploads externos. Este repositório guarda somente conclusões e contratos públicos apropriados.

Conclusão da autópsia R1 do corpus:

> O gargalo sustentado é a cobertura semântica fonte → forma atual; M1–M5 ainda não provaram ganho real na Fiobase.

---

## 11. Pesquisas/modelos — decisões já fechadas

Não repetir automaticamente pesquisas encerradas.

### Local inference para release V1.2

- Qwen 3.5 4B genérico: **KILL para release**; pode ter valor apenas diagnóstico.
- Qwen 3.5 9B genérico: **KILL para release**.
- Tev1 4B decision model zero-shot: **KILL / NO_USEFUL_SIGNAL**.
- Ollama como infraestrutura futura: **KEEP/DEFER**, mas fora do release path atual.

### Providers observados

- Cerebras: tentativa real bloqueada por HTTP 402.
- NVIDIA NIM: rota observada com HTTP 410.
- Groq + `openai/gpt-oss-120b`: autenticação e geração real funcionaram. O bloqueio atual é de **contrato de structured output**, não indisponibilidade do modelo.

Não iniciar peregrinação de providers. Reabrir caminho fechado somente com nova evidência material e missão explícita.

---

## 12. Última evidência real relevante — Groq

Uma execução prospectiva real da Fiobase usando Groq / `openai/gpt-oss-120b`:

- completou a geração sem truncamento;
- retornou JSON parseável;
- não usou retry ou reparo oculto;
- falhou antes do M3 porque o wire permitiu valores livres incompatíveis com enums canônicos, por exemplo:
  - `importance = "high"`;
  - `status = "captured"`.

A mesma classe de falha já havia aparecido com outro modelo local usando valores diferentes.

Conclusão sustentada:

> Há uma fragilidade provider-neutral: o schema apresentado ao modelo está mais frouxo que o domínio aceito pelo runtime.

Isso é defeito de contrato, não motivo para normalização silenciosa.

---

## 13. Direção IMEDIATA — R3

**Próximo trabalho recomendado e ainda não concluído:**

### R3 — Strict Domain Wire Contract

Objetivo:

```text
CANONICAL DOMAIN ENUM
        ↓
MODEL WIRE TYPE
        ↓
STRICT JSON SCHEMA
        ↓
CONSTRAINED STRUCTURED OUTPUT
        ↓
RUNTIME VALIDATION
```

Regras:

- usar os enums já existentes como fonte única;
- nenhum alias como `high`, `Alta`, `captured`, `ACTIVE`;
- nenhuma normalização silenciosa;
- nenhuma mudança no significado da maturação;
- provider-neutral;
- colher implementação experimental anterior apenas quando generalizável;
- preferir Structured Outputs estritos/constrained decoding quando suportado;
- testar offline antes de nova inferência real.

Depois de R3:

> executar **uma única Fiobase real**, obter um artefato V1.2 válido e então medir semanticamente fonte → ledger → current form.

Somente essa evidência decidirá:

- **V1.2 candidata a release**, se houver ganho e cobertura satisfatórios; ou
- **V1.3 Source Contract**, se perda semântica material for comprovada.

---

## 14. Nova condução tecnológica

Tecnologia nova só entra se melhorar diretamente o motor ou a capacidade de prová-lo.

### ADOPT / HARVEST

- strict structured outputs / constrained decoding;
- schema canônico derivado do domínio;
- eval-driven development;
- FioCorpus como base de regressão;
- provider call accounting explícito;
- raw evidence preservation antes de validação destrutiva.

### EXPERIMENT depois da prova V1.2

- harness de avaliação externo/local (ex.: Promptfoo ou equivalente), se reduzir trabalho manual;
- otimização automática de prompts/programas apenas depois que a métrica for confiável;
- especialização/fine-tuning estilo “modelo aprende o contrato do produto” somente quando houver corpus suficiente.

### DEFER

- vLLM/XGrammar/llama.cpp como infraestrutura local futura;
- decision models novos;
- fine-tuning precoce;
- arquitetura completa Source Contract antes de evidência prospectiva.

### KILL / NÃO REABRIR SEM EVIDÊNCIA NOVA

- “mais agentes = melhor”;
- pipeline longo fixo por padrão;
- tentativa de compensar modelo fraco afrouxando contrato;
- scores arbitrários de “qualidade”;
- provider hopping sem hipótese;
- tuning sem benchmark confiável.

---

## 15. Protocolo obrigatório para qualquer novo chat/agente

Antes de propor qualquer missão:

1. Leia esta bússola.
2. Verifique `main`, branch ativa e HEADs no GitHub; não confie somente neste snapshot.
3. Leia apenas o contexto necessário:
   - `docs/GOVERNANCE-INVARIANTS.md`;
   - `docs/DECISIONS-LEDGER.md`;
   - `docs/context/CURRENT-STATE.md`;
   - `docs/context/ACTIVE-QUEUE.md`;
   - specs/testes diretamente relacionados à missão.
4. Diferencie `CURRENT / TARGET / RESEARCH`.
5. Declare:
   - `target_uncertainty`;
   - `target_decision`;
   - `stop_condition`.
6. Antes de inventar, procure o que já existe no repo, histórico e pesquisas.
7. Para mudanças reversíveis, prefira o caminho simples.
8. Para decisões difíceis de reverter, exija evidência mais forte.
9. Não faça nova inferência real, upload privado, mudança de custo ou envio de ideia privada sem a autorização correspondente.
10. Preserve raw evidence antes de validadores que possam descartá-la.
11. Uma única execução experimental significa uma única execução; não regenere até gostar do resultado.
12. Ao fechar um marco, atualize a continuidade documental.

---

## 16. Hierarquia de leitura

### Entrada mínima

1. **`docs/PROJECT-COMPASS.md` — este arquivo.**
2. `AI-START-HERE.md`.
3. `docs/context/CURRENT-STATE.md`.
4. `docs/context/ACTIVE-QUEUE.md`.

### Se houver mudança arquitetural

5. `docs/GOVERNANCE-INVARIANTS.md`.
6. `docs/DECISIONS-LEDGER.md`.
7. `docs/SOURCE-OF-TRUTH.md`.
8. specs, código e testes relevantes.

### Se houver pesquisa

9. `docs/intelligence/FINDINGS.md`.
10. `docs/research/`.

Não carregue o repositório inteiro sem necessidade. **Minimum sufficient context.**

---

## 17. Regras de atualização desta bússola

Atualizar quando ocorrer um dos seguintes eventos:

- release ou mudança de branch canônica;
- nova arquitetura aceita;
- experimento que mude uma decisão;
- novo KILL/ADOPT relevante;
- mudança do principal gargalo;
- alteração do próximo passo operacional.

Toda atualização deve:

- ser datada;
- distinguir fato de hipótese;
- manter resultados fechados;
- não copiar material privado;
- apontar para evidência/versionamento;
- remover instrução operacional obsoleta sem apagar a história original dos ADRs/findings.

---

## 18. Norte

O FioIdeias não existe para produzir a resposta mais longa, mais confiante ou mais sofisticada.

Ele existe para que uma pessoa possa escrever:

> “Eu pensei numa coisa...”

e receber de volta **a mesma intenção reconhecível, mas mais madura**: com mecanismos melhores, alternativas reais, contradições visíveis, incertezas honestas, decisões preservadas e um próximo passo que mereça existir.

Quando uma tecnologia, arquitetura ou pesquisa não ajuda nessa direção, ela é secundária.

**Norte atual: provar que a V1.2 consegue fazer isso com Fiobase antes de aumentar novamente a arquitetura.**
