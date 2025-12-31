# 🧩 Functional Requirements Document (FRD)
**Project:** NestJS CRUD Products Boilerplate  
**Version:** v1.0 (minimal version)  
**Author:** Jorge Gomez  
**Status:** Draft

---

## 1. Purpose
Create a **NestJS base project** that exposes a **REST CRUD** for the `Product` entity, with **validation**, **Swagger** and **modular structure** ready to extend.

---

## 2. Scope

### 2.1 In-Scope
- NestJS project created with `nest new`.
- `products` module with CRUD endpoints.
- Validations with `class-validator`.
- Automatic documentation with Swagger at `/api`.
- Documentation with JSDoc

### 2.2 Out-of-Scope
- Authentication / authorization.
- Real persistence in database (can use in-memory array).
- Advanced CI/CD.

---

## 3. Minimal Setup

### 3.1 Requirements
- Node.js ≥ 18  
- npm ≥ 9  
- Global Nest CLI: `npm i -g @nestjs/cli`

### 3.2 Mandatory sequence (automatic execution)
The agent **must execute in this order** and continue if the previous command finished with code `0`:

```bash
nest new <folder name> --package-manager npm
cd <folder name>
npm install class-validator class-transformer @nestjs/config @nestjs/swagger swagger-ui-express
```

> **Automatic advance rule:**  
> If `nest new <folder name> --package-manager npm` ends with exit code `0`, the agent **must not** ask "Continue waiting…?" or wait for more user interaction. It must continue immediately with the next command in the sequence (`cd <folder name>` and then `npm install ...`).

> If the folder `<folder name>/` already exists, the agent should only execute the missing steps (install deps).

### Execution policy (mandatory)

- Follow **FRD-00** rules: **ORCH-5.8.* (Working Directory Invariant)** and **ORCH-5.9.* (Server + Tests execution invariant)**.
- Phase 1 is considered complete only if the server is kept alive (Terminal A) while endpoint tests run from a separate session (Terminal B), per ORCH rules.

---

## 4. Expected minimal structure

```text
<folder name>/
  package.json
  src/
    main.ts
    app.module.ts
    products/
      products.module.ts
      products.controller.ts
      products.service.ts
      dto/
        create-product.dto.ts
        update-product.dto.ts
      product.entity.ts
```

> **Generation validation:**  
> After completing the sequence from §3.2, the agent must verify that **all** the paths indicated in this section exist. If any is missing (`products.service.ts`, `products.controller.ts`, or any DTO), it must generate it immediately before continuing with `npm run start:dev`.

---

## 5. App Bootstrap

Edit `src/main.ts` to ALWAYS include:

1. **Global ValidationPipe** with:
   - `whitelist: true`
   - `forbidNonWhitelisted: true`
   - `transform: true`

2. **Swagger** at `/api`.

3. **ConfigModule** must be usable from `main.ts`.

**Requirement (no code example):**
- `main.ts` must be able to access application configuration values through Nest’s configuration system.
- Configuration loading must happen **before** any feature that depends on config values (e.g., Swagger setup, global pipes options if they are config-driven, port selection).
- If configuration is missing or invalid, the application must fail fast with a clear startup error message.

**Acceptance Criteria:**
- The application starts successfully with configuration enabled and does not throw dependency/config resolution errors from `main.ts`.
- Configuration values referenced during bootstrap are resolved deterministically (same inputs → same resolved values).

> **Pre-test verification:**  
> Before executing `curl`, the agent must confirm that the app is running (for example, detecting the log: `Nest] Server running on http://localhost:3000`).  
> If the server is not active, **restart** `npm run start:dev` in Terminal A and **try again** the tests.

---

## 6. Entity and DTOs

### 6.1 Canonical Entity (`product.entity.ts`)
```ts
export class Product {
  id: string;
  name: string;
  description?: string;
  isPremium: boolean;
  price?: number;
  createdAt: Date;
  updatedAt: Date;
}
```

### 6.2 `create-product.dto.ts`
- `name`: string, required, not empty
- `description`: string, optional
- `isPremium`: boolean, required
- `price`: number, required **only if** `isPremium = true`

### 6.3 `update-product.dto.ts`
- Same fields as create, all optional.

---

## 7. Required endpoints

Base: `http://localhost:3000/products`

| Method | Route             | Description                     | Responses |
|--------|-------------------|---------------------------------|-----------|
| GET    | `/products`       | List all products               | 200 OK    |
| GET    | `/products/:id`   | Get a product by id             | 200 / 404 |
| POST   | `/products`       | Create a product                | 201       |
| PUT    | `/products/:id`   | Update a complete product       | 200 / 404 |
| DELETE | `/products/:id`   | Delete a product                | 204 / 404 |

### 7.1 Minimal rules
- `POST` and `PUT` must validate DTO → if it fails, 400.
- `GET /products/:id`, `PUT /products/:id`, `DELETE /products/:id` → if it doesn't exist, 404.
- ID will be `uuid` generated in memory.
- JSDoc comments must be included for the logic that is generated.

### 7.2 Test commands (execution in Terminal B, with server active in Terminal A)

```bash
# Create valid product
curl -X POST http://localhost:3000/products \
  -H 'Content-Type: application/json' \
  -d '{"name":"Café Premium","isPremium":true,"price":25.5}'

# List products
curl -X GET http://localhost:3000/products

# Validation error (missing "name")
curl -X POST http://localhost:3000/products \
  -H 'Content-Type: application/json' \
  -d '{"isPremium":true,"price":25.5}'
```
Rule: These three commands must be executed in that order and the agent must record the exit code of each curl.
---

## 8. Error format (uniform)

All error responses must follow this format:

```json
{
  "statusCode": 400,
  "message": ["field X is required"],
  "error": "Bad Request",
  "timestamp": "2025-10-26T10:00:00.000Z",
  "path": "/products"
}
```

The exact text of `message[]` is not mandatory, but it must be an **array of strings**.

---

## 9. ProductsService (in memory)

The service must keep products in an in-memory array (`private products: Product[] = []`) and expose methods:

- `findAll(...)`
- `findOne(id: string)`
- `create(dto)`
- `update(id: string, dto)`
- `remove(id: string)`

---

## 10. Swagger

- The controller `products.controller.ts` must have `@ApiTags('products')`.
- Each endpoint must appear in `/api`.

---

## 11. Minimal scripts in `package.json`

```json
{
  "scripts": {
    "start": "nest start",
    "start:dev": "nest start --watch",
    "build": "nest build"
  }
}
```

---

## 12. Acceptance Criteria

-1. Once the server is running in Terminal A, the agent **must automatically execute** the `curl` tests from §7 from Terminal B, **without requesting confirmation** or offering options. It should only report results.
1. The project starts with `npm run start:dev` without errors.
0. While all steps from §3.2 have not been executed and the structure from §4 does not exist, the agent **must not** ask for additional instructions from the user or offer options ("do you want me to validate…?"). It must complete the minimal setup first.
2. `/api` shows the `products` controller.
3. `POST /products` creates a product and returns an `id` (uuid).
4. `GET /products` returns an array (empty or with data).
5. Invalid requests return the error format from §8.
6. If during generation the agent reports messages like `problems found` about created files (`products.module.ts`, `products.service.ts`, DTOs), the process **is not considered complete**. The agent must correct or regenerate those files and re-evaluate them until no `problems found` exist before reporting success.
7. During execution of tests from §7.2, the `npm run start:dev` process **must remain active**. If it stops (by manual closure or other reason), the agent **cannot** declare success: it must restart the server and **retry** the `curl` commands until completing them.
6. The agent must **print a compact report** of the tests with the format:
   - `[TEST] POST /products → <HTTP_STATUS>`  
   - `[TEST] GET /products → <HTTP_STATUS>`  
   - `[TEST] POST /products (invalid) → <HTTP_STATUS>`  
   Without additional questions or prompts.
