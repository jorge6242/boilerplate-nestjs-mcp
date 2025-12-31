# 🛡️ Functional Requirements Document (FRD-03)
**Project:** NestJS CRUD Products Boilerplate  
**Document:** Authentication and Security with JWT  
**Version:** v1.0  
**Author:** Jorge Gómez  
**Status:** Draft

---

## 1. Purpose

Establish a secure authentication layer based on **JWT + Passport**, incorporating an `Auth` module and a `Users` module, with registration logic, login, credential validation, token generation and protection of internal routes with **Guards** and **centralized middleware**.

---

## 2. Scope

### 2.1 In-Scope

- Creation of `users` module with `User` entity and minimal fields:
  - `id` (uuid)
  - `email` (string, unique)
  - `passwordHash` (string, encrypted with bcrypt)
- Creation of `auth` module with:
  - Authentication service
  - `LocalStrategy` strategy
  - `JwtStrategy` strategy
  - `JwtService` service configured globally
- Mandatory endpoints:
  - `POST /auth/register`
  - `POST /auth/login`
- JWT generation with defined `expiresIn`.
- Use of Guards in `products` to protect all endpoints:
  - `@UseGuards(JwtAuthGuard)`
- Middleware to validate Authorization header before passing to controller.
- Centralized JWT configuration (secret + expiration) in `src/config/jwt.ts`.

### 2.2 Out-of-Scope
- Roles, advanced permissions or RBAC.
- Refresh tokens.
- Token revocation.
- Administrative endpoints.
- OAuth or social login.

---

## 3. Security Setup

### 3.1 Dependencies
From the project root:

```bash
npm install @nestjs/passport passport passport-local passport-jwt @nestjs/jwt bcrypt
```

### 3.2 Centralized JWT configuration

Create file:

```
src/config/jwt.ts
```

This file must export a reusable factory `getJwtConfig(configService)` that defines:

- `secret`
- `signOptions` with expiration
- Use of environment variables: `JWT_SECRET`, `JWT_EXPIRES_IN`

### 3.2.1 JWT config typing + validation (hard requirement)

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---:|---|
| FR-AUTH-3.2.1 | `getJwtConfig()` MUST return `expiresIn` typed as `JwtSignOptions['expiresIn']` (not a plain `string`). | High | `npm run build` succeeds (no TS error on `expiresIn`). |
| FR-AUTH-3.2.2 | If `JWT_SECRET` is missing/empty, the app MUST fail-fast at startup with a clear error. | High | Running without `JWT_SECRET` stops startup with explicit message. |
| FR-AUTH-3.2.3 | If `JWT_EXPIRES_IN` exists but is invalid, the app MUST fail-fast at startup. | High | Invalid `JWT_EXPIRES_IN` stops startup with explicit message. |
| FR-AUTH-3.2.4 | If `JWT_EXPIRES_IN` is missing, the app MUST fallback to a deterministic default (e.g. `"24h"`). | Medium | App starts and tokens expire using the default. |


---

## 4. Users Module

### 4.1 User Entity

Create file:

```
src/users/user.entity.ts
```

Fields:

- id (uuid PK)
- email (unique)
- passwordHash (string)
- createdAt
- updatedAt

### 4.2 Custom repository

```
src/users/user.repository.ts
```

Must include:
- findByEmail(email)
- createAndSave(dto) with password hash

### 4.3 UsersService

Mandatory functions:
- registerUser(dto)
- findByEmail()
- validateCredentials()

---

## 5. Auth Module

### 5.1 Endpoints
```
POST /auth/register
POST /auth/login
```

### 5.2 AuthService

Must:
- Validate user
- Compare password (bcrypt)
- Generate JWT token
- Return `{ accessToken }`

### 5.3 Strategies

#### LocalStrategy
Allows validating credentials at login.

#### JwtStrategy
Validates token in protected requests.

---

## 6. Middleware and Guards

### 6.1 Global Middleware
Create file:

```
src/common/middleware/auth.middleware.ts
```

Must:
- Detect `Authorization: Bearer <token>`
- Send error if not present
- Allow passage if token exists (complete validation is done with guard)

### 6.2 Guards

```
src/auth/jwt-auth.guard.ts
```

Must protect all `products` endpoints.

Add to each controller:

```ts
@UseGuards(JwtAuthGuard)
```

---

## 7. Migrations

Create migration:

```
migrations/XXXXXXXXXXXX-CreateUsersTable.ts
```

Must generate the `users` table with all indicated fields.

Execute:

```bash
npm run migration:run
```

### 7.1 Users email uniqueness (migration rule)

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---:|---|
| FR-AUTH-7.1.1 | `users.email` MUST be unique at DB level (unique index or unique constraint). | High | Duplicate email insert/register fails deterministically. |
| FR-AUTH-7.1.2 | Migration files MUST NOT use `new Index(...)` nor decorator `Index(...)`. | High | `npm run build` succeeds (no TS errors in migration). |
| FR-AUTH-7.1.3 | Index/constraint MUST be created via `TableIndex` + `queryRunner.createIndex(...)`, `Table` indices, or SQL. | High | `npm run migration:run` succeeds. |
| FR-AUTH-7.1.4 | The unique index/constraint name MUST be deterministic (e.g. `IDX_USERS_EMAIL_UNIQUE`). | Low | Index name is stable across environments. |

### 7.2 Evidence (required)

The implementation MUST include evidence that uniqueness exists:
- SQLite: `PRAGMA index_list('users')`
- Postgres: check `pg_indexes` or `\d users`


---

## 8. Acceptance Criteria

- Registration creates a user in the database with a hashed password.
- Login returns `{ accessToken }`.
- All `products` endpoints are protected.
- Access without token → 401.
- Invalid token → 401.
- Valid token → normal CRUD.
- Centralized JWT configuration is used (not duplicated across modules).


---

## 9. Expected Result

After executing this FRD:

- The API has robust JWT.
- The `User` entity persists correctly.
- `products` becomes a private module.
- The agent can authenticate, authorize and protect routes.
