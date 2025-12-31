# 🧩 Functional Requirements Document (FRD-02)
**Project:** NestJS CRUD Products Boilerplate  
**Document:** Products Persistence with TypeORM  
**Version:** v1.0  
**Author:** Jorge Gomez  
**Status:** Draft

---

## 1. Purpose

1.1 Extend the boilerplate defined in `FRD-01-boilerplate-core-products.md` so that the `Product` CRUD stops using an in-memory array and moves to using **TypeORM with real Database**, maintaining:

- The same endpoints.
- The same response contract.
- The same `Product` entity at logical level.

1.2 Apply **clean code** with clear separation between:

- Entity (domain/persistence model).
- Repository (data access).
- Service (business rules).
- Controller (HTTP layer).

---

## 2. Scope

### 2.1 In-Scope

- **TypeORM** integration into the NestJS project created in FRD-01.
- Database connection configuration through environment variables.
- `Product` mapping as TypeORM entity.
- Creation of `Product.repository.ts` to abstract data access logic.
- Modification of `ProductsService` to:
  - Use a TypeORM repository instead of in-memory array.
- Minimal adjustments to the controller if necessary (but maintaining routes and responses).
- Maintain **JSDoc** comments in key methods (repository/service).
- Configuration and basic usage of **TypeORM migrations** for the `products` table, using classes and a dedicated `migrations/` folder.

### 2.2 Out-of-Scope

- Authentication / authorization.
- Multiple databases or multi-tenant.
- Complex relationships with other entities.
- Advanced migration mechanisms or schema versioning (can use `synchronize: true` in development environment, as defined here).

---

## 3. Persistence Setup

### 3.1 Requirements

- Existing and functional project according to `FRD-01-boilerplate-core-products.md`.
- Existing or created `.env`, with capability to add new connection variables.

### 3.2 Minimal dependencies

The agent must install, from the project root folder (`<folder name>` already created in FRD-01):

```bash
npm install @nestjs/typeorm typeorm
```

### 3.3 TypeORM centralized configuration
3.3.1 The agent must create the folder: src/config/ , and inside a file called: src/config/database.ts
3.3.2 This file must contain **all** TypeORM configuration, exported as a **reusable factory**, that receives `ConfigService` and returns connection options.

3.3.3 In `app.module.ts`, the agent must import this factory from `config/database.ts` and use it within `TypeOrmModule.forRootAsync`, avoiding including embedded configuration objects directly in the module.

3.3.4 Acceptance criteria:

- `AppModule` must NOT contain inline TypeORM configuration.  
- All configuration resides in `config/database.ts`.  
- `AppModule` only imports and uses the factory.  
- The application must continue to start correctly using the database defined by `DB_PATH` or `products.sqlite`.

### 3.4 Migrations with TypeORM

3.4.1 The agent must configure TypeORM to support **class-based migrations**, ensuring that:

- A `migrations/` folder exists at the project root (for example: `<folder name>/migrations/`).  
- The TypeORM configuration used by the CLI knows:
  - the database connection,
  - the `Product` entity,
  - and the `migrations/` folder path.

3.4.2 The agent must **generate an initial migration** that creates the `products` table in the database, based on the `Product` entity.  

- The migration file must live inside the `migrations/` folder.  
- The migration must be a **TypeORM class**, implementing the standard `up` and `down` methods.  
  - `up`: creates the `products` table with the necessary columns.  
  - `down`: reverts the table creation (for example, by dropping it).

3.4.3 The agent must **execute** the initial `products` migration as part of this persistence phase, before considering FRD-02 complete.

3.4.4 Migration acceptance criteria:

- After executing the migration, the `products` table must exist in the database, with columns consistent with the `Product` entity (`id`, `name`, `description`, `isPremium`, `price`, `createdAt`, `updatedAt`).  
- The migration must be revertible through its `down` method without errors.  
- The `/products` CRUD must work correctly reading/writing to the `products` table created by the migration (not just by `synchronize: true`).
