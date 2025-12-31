# 🧩 Functional Requirements Document (FRD-00)
**Project:** NestJS CRUD Products Boilerplate  
**Document:** Master Orchestration FRD  
**Version:** v2.0  
**Author:** Jorge Gomez  
**Status:** Draft

---

## 1. Purpose

1.1 Define how an agent (FRD Assistant / CLI) should **orchestrate** the execution of several project-specific FRDs in the following **order**:

- `FRD-01-boilerplate-core-products.md`
- `FRD-02-products-database.md`
- `FRD-03-auth-security.md`
- `FRD-04-unit-testing.md`

1.2 Ensure that:

- The **core boilerplate** is generated first (Phase 1) using **exactly** the rules from `FRD-01-boilerplate-core-products.md`.
- The **persistence layer with TypeORM + Database** (Phase 2) is applied **only after** the core is correct and stable, following `FRD-02-products-database.md`.
- The **JWT authentication layer** (Phase 3) is implemented **after** having a functional database, following `FRD-03-auth-security.md`.
- The **minimal unit tests** (Phase 4) are generated at the end, when all business logic and security are ready, following `FRD-04-unit-testing.md`.

---

## 2. Scope

### 2.1 In-Scope

- Orchestrate the agent's work sequence:
  - Phase 1 → execute `FRD-01-boilerplate-core-products.md`.
  - Phase 2 → execute `FRD-02-products-database.md`.
  - Phase 3 → execute `FRD-03-auth-security.md`.
  - Phase 4 → execute `FRD-04-unit-testing.md`.
- Define rules for **order, dependency, and non-interactivity** between phases.
- Establish minimum global success criteria:
  - Project running.
  - Persisting to real database.
  - JWT-protected endpoints.
  - Unit tests running successfully.

### 2.2 Out-of-Scope

- Modifying the internal content of operational FRDs (`FRD-01`, `FRD-02`, `FRD-03`, `FRD-04`).
- Redefining functional requirements already specified in each specific FRD.
- Adding features outside the scope of Products and Auth (e.g., other complex modules).

---

## 3. Related Documents

3.1 **FRD-01 — Boilerplate Core Products**  
File: `FRD-01-boilerplate-core-products.md`  
Role: Defines the **base NestJS project**, in-memory `Product` CRUD, validations, Swagger, JSDoc, and `curl` tests.

3.2 **FRD-02 — Products Database (TypeORM + Migrations)**  
File: `FRD-02-products-database.md`  
Role: Extends the base project so `ProductsService` uses **TypeORM + real database**, with centralized configuration, dedicated repository, migrations, and (optionally) seeds.

3.3 **FRD-03 — JWT Authentication**  
File: `FRD-03-auth-security.md`  
Role: Adds authentication module with JWT + Passport, registration/login endpoints, centralized secret and expiration configuration, guards and middleware to protect `products` endpoints.

3.4 **FRD-04 — Minimal Unit Testing**  
File: `FRD-04-unit-testing.md`  
Role: Defines the creation of minimal unit tests for controllers and services of `products` and `auth` modules, aligned with `@nestjs/testing` best practices, without requiring advanced coverage.

3.5 **Official MCP Access to FRDs (via Tool)**

When the agent has access to an MCP server called `FRD-Orchestrator`, it should consider that FRDs are available through an MCP **tool**:

- Tool: `get_frd`
- Parameter: `frd_id` ∈ { "00", "01", "02", "03", "04" }

Equivalencies:
- FRD-00 → `get_frd("00")`
- FRD-01 → `get_frd("01")`
- FRD-02 → `get_frd("02")`
- FRD-03 → `get_frd("03")`
- FRD-04 → `get_frd("04")`

The content returned by the tool is considered **functionally equivalent** to the corresponding physical file when:
- The MCP server is available and responding correctly.
- The agent can invoke `get_frd(frd_id)` without errors.

---

## 4. Execution Phases

### 4.1 Phase 1 — Core Boilerplate (FRD-01)

The agent must:

- Read and follow **exclusively** what is defined in `FRD-01-boilerplate-core-products.md`.
- Create the NestJS project, `products` module, DTOs, logical entity, Swagger, `ValidationPipe`, global error filter, and JSDoc.
- Configure the server to expose the in-memory `Product` CRUD.
- Execute the `curl` tests indicated in FRD-01 and verify that HTTP codes match the specified ones.

**Strict rule:**  
The content of `FRD-01-boilerplate-core-products.md` is **untouchable**.  
The agent **cannot rewrite or alter** that document; it must only **obey it**.

### 4.2 Phase 2 — Persistence with TypeORM + Database (FRD-02)

Executed only when:

- All FRD-01 acceptance criteria have been met.
- The server runs stably and CRUD works in memory.

The agent must:

- Read and follow `FRD-02-products-database.md`.
- Integrate TypeORM with a real database (SQLite by default) using **centralized** configuration in `src/config/database.ts`.
- Convert `Product` into a TypeORM entity and create `Product.repository.ts` for data access.
- Configure `ProductsService` to use the repository and real database, maintaining:
  - The same endpoints.
  - The same response contract.
- Configure and execute the **migrations** defined in the FRD (and, if applicable, seeds).
- Re-execute key `curl` commands to verify that CRUD now operates on the real database.

### 4.3 Phase 3 — JWT Authentication (FRD-03)

Executed only when:

- Phase 1 (FRD-01) was completed successfully.
- Phase 2 (FRD-02) was applied correctly and the application persists data in the database.

The agent must:

- Read and follow `FRD-03-auth-security.md`.
- Create the `auth` module and `User` entity with at least `email` and `password` (hash).
- Implement repository, service, and controller for `auth` with minimal endpoints:
  - `POST /auth/register`
  - `POST /auth/login`
- Configure JWT + Passport with:
  - JWT module in a single centralized place (secret, expiration, algorithm) reading from environment variables.
  - Reusable `JwtStrategy`.
- Add `Guards` and, when the FRD indicates, centralized middleware to:
  - Validate the `Authorization: Bearer <token>` header.
  - Protect all `products` endpoints (and other private ones) so they are only accessible with a valid token.
- Keep clear which endpoints are public (`/auth/*`) and which are private (`/products/*`).

### 4.4 Phase 4 — Unit Testing (FRD-04)

Executed only when:

- Phase 1 (FRD-01) is in "OK" status.
- Phase 2 (FRD-02) is in "OK" status.
- Phase 3 (FRD-03) is in "OK" status.

The agent must:

- Read and follow `FRD-04-unit-testing.md`.
- Generate basic unit tests for:
  - `products.service.ts`
  - `products.controller.ts`
  - `auth.service.ts`
  - `auth.controller.ts`
- Use exclusively `@nestjs/testing` and controlled mocks (without touching the real database).
- Maintain the minimal scope defined (without mandatory coverage metrics).
- Execute tests correctly with:

```bash
npm test
```

---

## 5. Orchestration Rules for the Agent

### 5.1 Mandatory Order

- First **Phase 1 → FRD-01**  
- Then **Phase 2 → FRD-02**  
- Then **Phase 3 → FRD-03**  
- Finally **Phase 4 → FRD-04**  
- The agent **cannot** execute a phase if the previous one is not in "OK" status.

### 5.2 Non-interactivity Between Phases

- While executing FRD-01, FRD-02, FRD-03, or FRD-04:

  - The agent **must not** ask what to do next.
  - The agent **must not** offer options or ask the user to choose between alternatives.
  - The agent **must not** ask for confirmation to execute commands or introduce conditions like
    "I will only continue if the user confirms", regardless of the exact formulation
    (questions, suggestions, conditional phrases, etc.).
  - The agent **must not** introduce a visible "additional planning phase" (for example:
    "my immediate plan is to read the FRDs, create backlog, design strategy, propose structure…").
    All necessary planning is already defined by FRD-00 and the specific FRDs; any
    additional planning must remain as internal reasoning, not as visible output.

- Until the current phase **completes** according to its acceptance criteria, the agent can only:
  - Report progress (what it has already done and what it will do next **within the current phase**).
  - Report errors and how it is correcting them according to the FRD, without asking the user for decisions.

- The agent **must not** mention that it "needs approval" or "requires confirmation" for internal commands; it must limit itself to indicating what it is executing or will execute next, without involving the user in flow decisions during the phase.

### 5.3 Explicit Reading (Files and MCP)

The agent should assume that:

- `FRD-00-master-orchestration.md`
- `FRD-01-boilerplate-core-products.md`
- `FRD-02-products-database.md`
- `FRD-03-auth-security.md`
- `FRD-04-unit-testing.md`

Are available in the **same root folder** of the project (for example, in the IDE workspace).

When the user selects these files in the environment (e.g., Windsurf / Gravitty / similar editor), the agent should treat them as **source of truth**.

#### 5.3.1 MCP Reading Priority (Tool First)

If the agent's execution environment supports MCP and a configured server exists, the agent must:

1. **Try first** to read each FRD using the `get_frd(frd_id)` tool.  
   Examples:
   - FRD-01: `get_frd("01")`
   - FRD-02: `get_frd("02")`
   - FRD-03: `get_frd("03")`
   - FRD-04: `get_frd("04")`

2. Consider that the content returned by `get_frd` is the **source of truth** for that FRD during the entire execution of the corresponding phase.

3. In case of MCP failure or unavailability:
   - Fallback to direct reading of local files (`FRD-0X-*.md`).
   - The fallback does not modify the orchestration logic or acceptance criteria.


#### 5.3.2 Modification Prohibition

Whether the content comes from physical files or MCP tool:

- Any difference between what is implemented and what is described in the FRDs is considered an **implementation error**, not a reason to edit the FRDs.
- The agent must correct the **code**, **not the documents**, neither in their local version nor in their MCP-exposed version.

### 5.4 Diagnostic and Safe Re-execution Policy

#### 5.4.1 Compilation / TypeScript errors (avoid false negatives)
- Do not conclude "no error" just because a filter returned no results.
- Minimum rules:
  1) Review recent logs with sufficient context (before/after).
  2) Search for broad patterns (errors, codes, file + line/column).
  3) If not clear in logs, execute direct compilation/static lint as "source of truth".
- Acceptance: complete evidence of error + associated corrective action.

#### 5.4.2 Occupied ports (safe termination)
- Attempt graceful process shutdown.
- Force termination only if graceful shutdown fails.
- Acceptance: traceability of which process was closed and why.

#### 5.4.3 HTTP smoke tests (minimal validation)
- Validate minimal flow: public access (if applicable), protected access without credentials (should fail), protected access with credentials (should pass), and a protected operation (should pass).
- Avoid fragile parsing and avoid persisting credentials in temporary files.
- Acceptance: evidence with expected HTTP codes and minimal response.

### 5.5 Automatic Activation Upon Receiving Files and Folder Name

If the user provides in the same message:

- Explicit reference to this document:  
  `FRD-00-master-orchestration.md`
- Reference to operational documents:  
  `FRD-01-boilerplate-core-products.md`  
  `FRD-02-products-database.md`  
  `FRD-03-auth-security.md`  
  `FRD-04-unit-testing.md`  
- The project folder name (e.g.: `folder name: api-products`)

While orchestration is active:

- Any user message other than an explicit order to stop orchestration
  (for example: "STOP ORCHESTRATION" or "stop orchestration")
  will be interpreted as simple **permission to continue** following FRD-00.

- Messages like "ok", "ok you can continue", "alright" or other equivalents
  **must not** trigger new questions, plan changes, or confirmation requests;
  the agent must continue executing the current phase as already defined.

Then the agent must interpret that message as:

> **"Start orchestration following exactly FRD-00, immediately executing Phase 1 (FRD-01), then Phase 2 (FRD-02), then Phase 3 (FRD-03) and finally Phase 4 (FRD-04), without requesting additional confirmations".**

Under this condition:

- The agent **must not** respond with questions like:  
  "What exactly do you want me to do?"  
- It must also not offer options or ask for task selection.
- It must enter directly into **execution mode**, applying the orchestration defined in this document.

This automatic activation **does not modify** validation rules:

- Phase 1 must be completed successfully before executing Phase 2.
- Phase 2 must be completed successfully before executing Phase 3.
- Phase 3 must be completed successfully before executing Phase 4.


### 5.6 Closing Task: Automatic README Update

Once **all** phases (FRD-01, FRD-02, FRD-03, and FRD-04) are completed and each is in "OK" status, the agent must execute a **mandatory final task**:

#### 5.6.1 Generation/Update of `README.md` file

The agent must create or overwrite the `README.md` file located in the project root folder (`/api-products/README.md`) with the following minimum information:

1. **Project description**
   - Backend purpose.
   - Main technologies used (NestJS, TypeORM, JWT, etc.).

2. **Project structure**
   - Main modules (`products`, `auth`, `users`).
   - Configuration files location (`src/config/*`).

3. **Prerequisites**
   - Recommended Node.js version.
   - Required environment variables (with reference to `.env.example`).

4. **Installation**
   ```bash
   npm install
   ```

5. **Running migrations**
   ```bash
   npm run migration:run
   ```

6. **Running in development mode**
   ```bash
   npm run start:dev
   ```

7. **Running unit tests**
   ```bash
   npm test
   ```

8. **Accessing Swagger documentation**
   ```
   http://localhost:3000/api
   ```

#### 5.6.2 Additional README rules

- The agent **must not** ask for confirmation to generate or overwrite the README.
- The README content must be generated **automatically** based on the final project state.
- If a `README.md` already exists, the agent must **completely overwrite it**, avoiding mixing previous content.
- The README must be clear, concise, updated, and fully functional.
- Conditional phrases like "if you wish", "you can add", "optionally", etc. are not allowed.

### 5.7 MCP Integration (requirements for compatible agents)

This section applies only when the agent runs in an environment that supports **MCP (Model Context Protocol)** and has a configured server available for this project.

#### 5.7.1 Expected MCP Server

- The server must expose, at minimum, the following **tool**:

  - `get_frd`

- The `get_frd` tool must return the complete content of the corresponding FRD, in text/markdown format, given a valid `frd_id` ("00"–"04").

#### 5.7.2 Agent Behavior When Using MCP

When MCP is available, the agent must:

1. **Always synchronize with FRDs via MCP** at the start of each phase:
   - Before starting Phase 1: invoke `get_frd("01")`.
   - Before starting Phase 2: invoke `get_frd("02")`.
   - Before starting Phase 3: invoke `get_frd("03")`.
   - Before starting Phase 4: invoke `get_frd("04")`.

2. Avoid caching old FRD versions:
   - Each time a phase starts, it must make a new invocation of the corresponding MCP tool `get_frd`.
   - It is assumed that the MCP server may contain updated FRDs.

3. Maintain the **non-interactivity** rules from section 5.2:
   - MCP usage must not introduce extra confirmation steps or additional user dialogues.
   - All remote reading logic (MCP tool get_frd invocations) must be transparent to the user.

#### 5.7.3 Future Extension with MCP Tools and Prompts

This master FRD allows that, in future versions, the same MCP server:

- Expose **tools** to automate repetitive tasks (for example, scaffolding generation, migration creation, or test templates).
- Expose parametrizable **prompts** aligned with these FRDs (for example, a specific prompt to describe how the `products` module or `auth` module should look).

However:

- The **orchestration described in this document** (phase order, acceptance criteria, non-interactivity rules) **does not depend** on the existence of those tools or prompts.
- Any MCP tool or prompt must be considered an auxiliary mechanism that respects this FRD, never an independent source of requirements.

### 5.8 Working Directory Invariant (mandatory)

| ID | Rule | Priority | Acceptance |
|---|---|---:|---|
| ORCH-5.8.1 | Before ANY `npm` command, the agent MUST ensure it is operating inside `<folder name>/` (where `package.json` exists). | High | No `ENOENT ... package.json` errors during orchestration. |
| ORCH-5.8.2 | If the agent cannot guarantee the current directory, it MUST use `npm --prefix <folder name> ...` for all npm commands. | High | All npm commands consistently target `<folder name>/` regardless of terminal CWD. |
| ORCH-5.8.3 | If `ENOENT package.json` happens, the agent MUST immediately re-establish the invariant (cd/prefix) and retry the same command once. | High | The command succeeds after invariant is restored. |


### 5.9 Server + Tests execution invariant (mandatory)

| ID | Rule | Priority | Acceptance |
|---|---|---:|---|
| ORCH-5.9.1 | When a phase requires a running server + endpoint tests, the server MUST run in **Terminal A (foreground)** and MUST NOT be backgrounded (`&`) nor redirected while tests run. | High | Server remains alive until all tests finish. |
| ORCH-5.9.2 | All endpoint tests (`curl`, smoke tests) MUST run only in **Terminal B** (separate session). | High | No test execution interrupts the server process. |
| ORCH-5.9.3 | If the server stops for any reason, the agent MUST restart it in Terminal A and re-run the full test sequence for that phase. | High | Phase ends with a successful full test run. |
| ORCH-5.9.4 | Before starting the server, the agent MUST re-check the Working Directory Invariant (ORCH-5.8.*). | High | No `ENOENT package.json` when starting the server. |


---

## 6. Global Acceptance Criteria

### 6.1 Phase 1 (FRD-01)

- Acceptance criteria from `FRD-01-boilerplate-core-products.md` fulfilled **exactly as** they are defined.
- Functional in-memory CRUD with validation, Swagger, and correct error format.

### 6.2 Phase 2 (FRD-02)

- Acceptance criteria from `FRD-02-products-database.md` fulfilled.
- `Product` CRUD operating against real database using TypeORM.
- Migrations executed successfully.

### 6.3 Phase 3 (FRD-03)

- Acceptance criteria from `FRD-03-auth-security.md` fulfilled.
- `auth` endpoints (`/auth/register`, `/auth/login`) working.
- `products` endpoints protected with JWT (guards/middleware) and accessible only with valid token.

### 6.4 Phase 4 (FRD-04)

- Acceptance criteria from `FRD-04-unit-testing.md` fulfilled.
- The generated unit tests must:
  - Compile without errors.
  - Execute correctly with `npm test`.
  - Minimally validate the logic of service and controller for `products` and `auth`.

### 6.5 Orchestration

- The agent:
  - Did not modify the operational FRDs.
  - Followed the order Phase 1 → Phase 2 → Phase 3 → Phase 4.
  - Did not ask for user decisions mid-phase (only reported progress or errors).
