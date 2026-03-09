# Database Schema Summary

## 4. ORM Framework

- **API**: **Jakarta Persistence (JPA)** — entities use `jakarta.persistence.*` annotations.
- **Implementation**: **Spring Data JPA** (via `spring-boot-starter-data-jpa`), which uses **Hibernate** as the default JPA provider.
- **Database**: **MySQL** in production (per service `pom.xml` comments); **H2** used for tests in user-service.
- **Base class**: Product-service uses a [BaseModel](product-service/src/main/java/com/dembasiby/productservice/model/BaseModel.java) `@MappedSuperclass` with `id`, `createdAt`, `updatedAt`, `isDeleted` and Hibernate `@CreationTimestamp` / `@UpdateTimestamp`.

---

## 1. All Database Tables / Entities

| Service | Table name | Entity class |
|---------|------------|--------------|
| user-service | `app_users` | `AppUser` |
| user-service | `password_reset_tokens` | `PasswordResetToken` |
| product-service | `categories` | `Category` |
| product-service | `products` | `Product` |
| product-service | `product_specifications` | `ProductSpecification` |
| order-service | `orders` | `Order` |
| order-service | `order_items` | `OrderItem` |
| payment-service | `payments` | `Payment` |
| notification-service | `notifications` | `Notification` |

**Note:** Cart-service has no JPA entities (cart data is likely in-memory or external store).

---

## 2. Entity Fields

### user-service

**app_users**

| Field | Type | Constraints |
|-------|------|-------------|
| id | Long | PK, IDENTITY |
| email | String | NOT NULL, UNIQUE |
| password | String | NOT NULL |
| firstName | String | |
| lastName | String | |
| phoneNumber | String | |
| address | String | |
| avatarUrl | String | |
| socialProfile | String | |
| role | Enum (Role) | NOT NULL, default USER |
| isDeleted | Boolean | NOT NULL, default false |
| createdAt | LocalDateTime | NOT NULL (set in @PrePersist) |
| updatedAt | LocalDateTime | (set in @PreUpdate) |

**password_reset_tokens**

| Field | Type | Constraints |
|-------|------|-------------|
| id | Long | PK, IDENTITY |
| token | String | NOT NULL, UNIQUE |
| userId | Long | NOT NULL |
| expiresAt | LocalDateTime | NOT NULL |
| used | Boolean | NOT NULL, default false |
| createdAt | LocalDateTime | NOT NULL (set in @PrePersist) |

### product-service (inherits from BaseModel: id, createdAt, updatedAt, isDeleted)

**categories**

| Field | Type | Constraints |
|-------|------|-------------|
| (from BaseModel) | id, createdAt, updatedAt, isDeleted | |
| name | String | |

**products**

| Field | Type | Constraints |
|-------|------|-------------|
| (from BaseModel) | id, createdAt, updatedAt, isDeleted | |
| title | String | |
| description | String | |
| price | BigDecimal | |
| imageUrl | String | |
| category_id (FK) | Category | ManyToOne |

**product_specifications**

| Field | Type | Constraints |
|-------|------|-------------|
| (from BaseModel) | id, createdAt, updatedAt, isDeleted | |
| product_id (FK) | Product | ManyToOne |
| specificationKey | String | |
| specificationValue | String | |

### order-service

**orders**

| Field | Type | Constraints |
|-------|------|-------------|
| id | Long | PK, IDENTITY |
| userId | String | NOT NULL |
| status | Enum (OrderStatus) | NOT NULL |
| totalAmount | BigDecimal(10,2) | NOT NULL |
| shippingAddress | String | |
| createdAt | LocalDateTime | NOT NULL (@PrePersist) |
| updatedAt | LocalDateTime | (@PreUpdate) |

**order_items**

| Field | Type | Constraints |
|-------|------|-------------|
| id | Long | PK, IDENTITY |
| order_id (FK) | Order | ManyToOne, NOT NULL |
| productId | String | NOT NULL (reference to product-service) |
| productName | String | |
| quantity | Integer | NOT NULL |
| price | BigDecimal(10,2) | NOT NULL |

### payment-service

**payments**

| Field | Type | Constraints |
|-------|------|-------------|
| id | Long | PK, IDENTITY |
| orderId | Long | NOT NULL (reference to order-service) |
| userId | String | NOT NULL |
| amount | BigDecimal(10,2) | NOT NULL |
| currency | String | NOT NULL, default "USD" |
| status | Enum (PaymentStatus) | NOT NULL |
| stripePaymentIntentId | String | |
| createdAt | LocalDateTime | NOT NULL (@PrePersist) |
| updatedAt | LocalDateTime | (@PreUpdate) |

### notification-service

**notifications**

| Field | Type | Constraints |
|-------|------|-------------|
| id | Long | PK, IDENTITY |
| userId | String | NOT NULL |
| recipientEmail | String | NOT NULL |
| channel | Enum (NotificationChannel) | NOT NULL, default EMAIL |
| subject | String | NOT NULL |
| body | String | NOT NULL, TEXT |
| eventType | String | NOT NULL |
| status | Enum (NotificationStatus) | NOT NULL |
| createdAt | LocalDateTime | (@PrePersist) |
| updatedAt | LocalDateTime | (@PreUpdate) |

---

## 3. Relationships Between Tables

```mermaid
erDiagram
    Category ||--o{ Product : "has many"
    Product ||--o{ ProductSpecification : "has many"
    Order ||--|{ OrderItem : "has many"

    Category {
        Long id PK
        String name
        BaseModel fields
    }
    Product {
        Long id PK
        String title
        BigDecimal price
        Long category_id FK
        BaseModel fields
    }
    ProductSpecification {
        Long id PK
        Long product_id FK
        String specificationKey
        String specificationValue
        BaseModel fields
    }
    Order {
        Long id PK
        String userId
        OrderStatus status
        BigDecimal totalAmount
    }
    OrderItem {
        Long id PK
        Long order_id FK
        String productId
        Integer quantity
        BigDecimal price
    }
```

- **Product-service (same DB)**  
  - **Category** → **Product**: `OneToMany` (Category.featuredProducts) / `ManyToOne` (Product.category).  
  - **Product** → **ProductSpecification**: `OneToMany` (Product.productSpecifications) / `ManyToOne` (ProductSpecification.product).  
  - Product uses `CascadeType.PERSIST` on category; Category uses `CascadeType.ALL` and `orphanRemoval = true` on products; ProductSpecification has no cascade from Product.

- **Order-service (same DB)**  
  - **Order** → **OrderItem**: `OneToMany` (Order.items) / `ManyToOne` (OrderItem.order).  
  - Order owns items with `CascadeType.ALL` and `orphanRemoval = true`.

- **Cross-service (logical only, no FK)**  
  - **Order.userId** and **OrderItem.productId** are String/Long IDs referencing user-service and product-service.  
  - **Payment.orderId** and **Payment.userId** reference order-service and user-service.  
  - **Notification.userId** and **PasswordResetToken.userId** reference user-service.  
  - No shared database or JPA associations between services.

---

## 5. Example Entity Classes

- **With base class and associations**: [Product](product-service/src/main/java/com/dembasiby/productservice/model/Product.java) (extends BaseModel, ManyToOne Category, OneToMany ProductSpecification).  
- **With list-owned children**: [Order](order-service/src/main/java/com/dembasiby/orderservice/model/Order.java) (OneToMany OrderItem, cascade all, orphanRemoval).  
- **Standalone with lifecycle callbacks**: [AppUser](user-service/src/main/java/com/dembasiby/userservice/model/AppUser.java), [Payment](payment-service/src/main/java/com/dembasiby/paymentservice/model/Payment.java), [Notification](notification-service/src/main/java/com/dembasiby/notificationservice/model/Notification.java) (id, timestamps via @PrePersist/@PreUpdate, enums).  
- **Base for shared columns**: [BaseModel](product-service/src/main/java/com/dembasiby/productservice/model/BaseModel.java) (id, createdAt, updatedAt, isDeleted; used by Category, Product, ProductSpecification).

---

## 6. Schema Summary

- **Nine tables** across **five services**, each with its own database (no shared DB).
- **ORM**: Jakarta JPA with Spring Data JPA and Hibernate; product-service uses a `BaseModel` and Hibernate timestamp annotations.
- **Only explicit JPA relationships** are inside product-service (Category ↔ Product ↔ ProductSpecification) and order-service (Order ↔ OrderItem). All other links (user, product, order, payment, notification) are **id-based references** between services.
- **Enums** used in DB: Role, OrderStatus, PaymentStatus, NotificationChannel, NotificationStatus (all `@Enumerated(EnumType.STRING)`).
- **Timestamps**: Most entities set `createdAt`/`updatedAt` in `@PrePersist`/`@PreUpdate`; product-service uses `BaseModel` with Hibernate `@CreationTimestamp`/`@UpdateTimestamp`.
