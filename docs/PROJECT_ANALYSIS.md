# Project Analysis: Woolf Scaler Capstone E-Commerce Platform

---

## 1. Project Title

**Microservices-Based E-Commerce Platform** (Woolf Scaler Capstone)

- **Repository/artifact:** `woolf-scaler-capstone`
- **Parent POM name:** Woolf Scaler Capstone Parent
- **Context:** Applied Software Engineering Master's capstone at Woolf University (Scaler Neovarsity College)

---

## 2. High-Level Description of the System

The system is a **cloud-native, event-driven e-commerce backend** built with a microservices architecture. It provides:

- **Single entry point:** Kong API Gateway (port 8000) routes traffic to six Spring Boot microservices.
- **Inter-service communication:** REST for synchronous calls; Apache Kafka for asynchronous events (order created, payment completed, user registered, product updates, etc.).
- **Domain separation:** Each business capability (users, products, cart, orders, payments, notifications) runs in its own service with dedicated persistence and optional cache/search.
- **Security:** JWT issued by the user-service; all other services validate the same JWT via a shared secret and `JwtAuthenticationFilter`.
- **Deployment:** Docker Compose for local/CI; README describes AWS (EC2, VPC, RDS, ELB, Elastic Beanstalk, SES) for production.

---

## 3. Problem the System Solves

- **Scalable e-commerce backend:** Supports user management, product catalog and search, shopping cart, order lifecycle, payments, and email notifications without a monolith.
- **Loose coupling and resilience:** Event-driven flows (Kafka) allow payment and notification handling to be decoupled from order creation; product updates can propagate to cart/search.
- **Performance:** Redis caching for cart, Elasticsearch for product search, and Kong proxy-cache for GET responses reduce latency and database load.
- **Security and compliance:** JWT auth, hashed passwords (BCrypt), and API gateway centralize access control (RBAC-ready).
- **Academic and real-world readiness:** Demonstrates distributed design, clean architecture, and deployment patterns suitable for evaluation and adaptation.

---

## 4. List of Microservices

| # | Service | Port | Purpose |
|---|---------|------|---------|
| 1 | **user-service** | 8081 | Registration, login, profile, password reset, JWT issuance, Kafka user/password-reset events |
| 2 | **product-service** | 8082 | Product CRUD, categories, specifications, Elasticsearch sync, Kafka product-events |
| 3 | **cart-service** | 8084 | Cart CRUD, Redis cache, MongoDB persistence, listens to product-updates |
| 4 | **order-service** | 8086 | Order create/read/status/cancel, publishes order-events to Kafka |
| 5 | **payment-service** | 8088 | Stripe PaymentIntent creation, payment records, consumes order-events, publishes payment-events |
| 6 | **notification-service** | 8090 | Send notifications (email via SES), consumes order-events and payment-events |

**Gateway:** Kong 3.6 — public port 8000, admin 8001.

---

## 5. Major Features Implemented

- **User management:** Register, login (JWT), get/update/delete profile, password reset (request + confirm), get user by ID.
- **Product catalog:** CRUD products, categories CRUD, product specifications (add/remove), list by category, pagination/sort.
- **Product search:** Elasticsearch-backed browse, keyword search, filter by category (product-service; path `/api/search/products`).
- **Cart:** Get cart, add item, update quantity, remove item (user-scoped; Redis + MongoDB).
- **Orders:** Create order, get by ID, list my orders, update status, cancel.
- **Payments:** Create payment (Stripe PaymentIntent), get by ID, by order ID, list my payments.
- **Notifications:** Send notification, get by ID, list my notifications; email delivery via Amazon SES.
- **Event-driven flows:** User events, password-reset events, product-events (search index), product-updates (cart invalidation), order-events (payment + notification), payment-events (notification).
- **API gateway:** Kong with declarative config ([kong/kong.yml](../kong/kong.yml)), proxy-cache for GET/200 JSON (60s TTL).
- **Observability:** Spring Boot Actuator health/info on each service.

---

## 6. Databases Used

| Database | Version | Used By | Purpose |
|----------|---------|---------|---------|
| **MySQL** | 8.0 | user-service, product-service, order-service, payment-service, notification-service | Primary relational store per service |
| **MongoDB** | 7.0 | cart-service | Flexible cart document store |
| **Redis** | 7.2-alpine | cart-service | Cart cache (fast retrieval) |

Each MySQL instance is a separate container (user-mysql, product-mysql, order-mysql, payment-mysql, notification-mysql) with dedicated volumes.

---

## 7. Messaging Systems Used

| System | Purpose |
|--------|---------|
| **Apache Kafka** | 7.4.0 (Confluent), with Zookeeper — async event bus |
| **Kafka topics (implemented):** | |
| | `user-events` — user lifecycle (user-service producer) |
| | `password-reset-events` — password reset (user-service producer) |
| | `product-events` — product sync to Elasticsearch (product-service producer; product-search-group consumer) |
| | `product-updates` — product updates for cart (product-service; cart-service consumer) |
| | `order-events` — new/updated orders (order-service producer; payment-service, notification-service consumers) |
| | `payment-events` — payment status (payment-service producer; notification-service consumer) |
| | `notification-events` — notification requests (notification-service producer) |

---

## 8. Caching Systems Used

| System | Where | Purpose |
|--------|--------|---------|
| **Redis** | cart-service (cart-redis container) | Cache cart data for fast read/update |
| **Kong proxy-cache** | Gateway | In-memory cache for GET requests, 200 JSON responses, 60s TTL |

---

## 9. Search Systems Used

| System | Where | Purpose |
|--------|--------|---------|
| **Elasticsearch** | 9.2.0, product-service | Full-text product search and browse; index updated via Kafka `product-events` consumer |

---

## 10. Authentication Mechanism Used

- **Method:** JWT (HS256-style, symmetric secret).
- **Issuer:** user-service on `/login` and `/register`; returns access token in response body.
- **Validation:** Each service (user, product, cart, order, payment, notification) uses a `JwtAuthenticationFilter` and shared `jwt.secret` (env `JWT_SECRET`) to validate Bearer token and set `Authentication` (principal = userId as Long or String).
- **Password storage:** BCrypt hashing in user-service (`PasswordEncoder`).
- **Public endpoints (typical):** Registration, login, password-reset request/confirm; product/category listing and search may be configured per SecurityConfig.
- **RBAC:** README states "RBAC ready"; fine-grained roles are not fully implemented in the reviewed code.

---

## 11. External Integrations

| Integration | Service | Purpose |
|-------------|---------|---------|
| **Stripe** | payment-service | Create PaymentIntent for payments; `STRIPE_API_KEY`, `STRIPE_WEBHOOK_SECRET` for webhooks |
| **Amazon SES** | notification-service | Send email notifications; `AWS_REGION`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SES_SENDER_EMAIL`; falls back to logging if SES client not configured |

---

## 12. REST APIs Implemented (High-Level)

Access via **Kong**: `http://localhost:8000/api/<resource>/...` (strip_path forwards remainder to service).

**User service** (`/api/users`)

- `POST /register`, `POST /login`
- `GET /me`, `PUT /me`, `DELETE /me`
- `POST /password-reset/request`, `POST /password-reset/confirm`
- `GET /{id}`

**Product service** (`/api/products`)

- `POST /`, `GET /`, `GET /{id}`, `GET /{id}/details`, `GET /{id}/specifications`, `GET /categories/{categoryId}`
- `POST /{id}/specifications`, `PUT /{id}`, `DELETE /{id}`, `DELETE /{productId}/specifications/{specId}`

**Categories** (same service, path under product-service)

- `POST /categories`, `GET /categories`, `GET /categories/{id}`, `PUT /categories/{id}`, `DELETE /categories/{id}`
- (Via Kong: `/api/products/categories`...; exact mapping depends on strip_path and service base path.)

**Product search** (product-service, not routed by Kong; use service port 8082)

- `GET /api/search/products` (browse), `GET /api/search/products/query?keyword=...`, `GET /api/search/products/category/{category}`

**Cart service** (`/api/carts`)

- `GET /`, `POST /items`, `PUT /items/{productId}?quantity=...`, `DELETE /items/{productId}`

**Order service** (`/api/orders`)

- `POST /`, `GET /{orderId}`, `GET /my`, `PUT /{orderId}/status`, `PUT /{orderId}/cancel`

**Payment service** (`/api/payments`)

- `POST /`, `GET /{paymentId}`, `GET /order/{orderId}`, `GET /my`

**Notification service** (`/api/notifications`)

- `POST /`, `GET /{notificationId}`, `GET /my`

Swagger/OpenAPI per service: `http://localhost:{port}/swagger-ui.html` (e.g. 8081–8090).

---

## 13. Deployment Configuration

- **Docker:**
  - [docker-compose.yaml](../docker-compose.yaml) defines network `capstone-network`, persistent volumes for each DB and Redis, and services: Kong, Zookeeper, Kafka, Elasticsearch, MySQL x5, MongoDB, Redis, and all six microservices.
  - Each microservice has a **Dockerfile** (e.g. [user-service/Dockerfile](../user-service/Dockerfile)): Eclipse Temurin 21 JRE, copy `target/*.jar` as `app.jar`, non-root user, HEALTHCHECK via actuator health, port per service.
  - Build: JAR built on host (or in CI); Compose builds service images from `./<service>`.

- **AWS (documented in README):**
  - EC2 (compute), VPC and Security Groups, Amazon RDS (relational DBs), Redis, Elastic Beanstalk, Amazon SES.
  - No Terraform/CloudFormation or deployment scripts found in the repo; deployment is described conceptually.

- **Config:**
  - Env vars (e.g. `SPRING_DATASOURCE_*`, `KAFKA_BROKER`, `JWT_SECRET`, `STRIPE_*`, `AWS_*`) — no `.env` file in repo; use env or external secret store.

---

## 14. Folder Structure (High-Level)

```
woolf-scaler-capstone-main/
├── pom.xml                          # Parent POM (Spring Boot 4.0, Java 21, modules)
├── README.md
├── docker-compose.yaml              # Kong, Kafka, Zookeeper, ES, MySQL x5, Mongo, Redis, 6 services
├── kong/
│   └── kong.yml                     # Gateway routes + proxy-cache plugin
├── .mvn/
├── .idea/
├── user-service/
│   ├── pom.xml
│   ├── Dockerfile
│   ├── src/main/java/.../userservice/{config,controller,dto,exception,mapper,model,repository,service}
│   └── src/main/resources/application.properties
├── product-service/
│   ├── pom.xml
│   ├── Dockerfile
│   ├── src/main/java/.../productservice/{config,controller,controller/search,document,dto,event,exception,mapper,model,repository,repository/search,service,service/search}
│   └── src/main/resources/application.properties, elasticsearch/
├── cart-service/
│   ├── pom.xml
│   ├── Dockerfile
│   └── src/main/java/.../cartservice/{config,controller,dto,exception,mapper,model,repository,service}
├── order-service/
│   ├── pom.xml
│   ├── Dockerfile
│   └── src/main/java/.../orderservice/{config,controller,dto,exception,mapper,model,repository,service}
├── payment-service/
│   ├── pom.xml
│   ├── Dockerfile
│   └── src/main/java/.../paymentservice/{config,controller,dto,exception,mapper,model,repository,service}
└── notification-service/
    ├── pom.xml
    ├── Dockerfile
    └── src/main/java/.../notificationservice/{config,controller,dto,exception,mapper,model,repository,service}
```

Each service follows: `config` (Security, JWT, Kafka, Stripe/SES if applicable), `controller`, `dto` (request/response/event), `exception` (e.g. GlobalExceptionHandler), `mapper`, `model`/`document`, `repository`, `service` (and optional `event` for Kafka listeners).

---

## Summary Diagram

```mermaid
flowchart LR
  subgraph clients [Clients]
    C[HTTP Client]
  end
  subgraph gateway [Gateway]
    Kong[Kong API Gateway]
  end
  subgraph services [Microservices]
    U[user-service]
    P[product-service]
    Cart[cart-service]
    O[order-service]
    Pay[payment-service]
    N[notification-service]
  end
  subgraph data [Data & Messaging]
    MySQL[(MySQL x5)]
    Mongo[(MongoDB)]
    Redis[(Redis)]
    ES[Elasticsearch]
    Kafka[Kafka]
  end
  C --> Kong
  Kong --> U
  Kong --> P
  Kong --> Cart
  Kong --> O
  Kong --> Pay
  Kong --> N
  U --> MySQL
  P --> MySQL
  P --> ES
  P --> Kafka
  Cart --> Mongo
  Cart --> Redis
  Cart --> Kafka
  O --> MySQL
  O --> Kafka
  Pay --> MySQL
  Pay --> Kafka
  N --> MySQL
  N --> Kafka
  Kafka --> Pay
  Kafka --> N
  Kafka --> P
  Kafka --> Cart
```
