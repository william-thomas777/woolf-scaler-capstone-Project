# Class Diagram Summary — Woolf Scaler Capstone

This document lists major entities, DTOs, services, controllers, and repositories for each microservice in the Woolf Scaler Capstone e-commerce platform. For system overview, deployment, and APIs, see [PROJECT_ANALYSIS.md](PROJECT_ANALYSIS.md).

Package base: `com.dembasiby.<servicepackage>`. Only production source is included; test and config classes are excluded.

---

## Overview (Mermaid)

```mermaid
classDiagram
  direction TB
  subgraph user_service [user-service 8081]
    AppUser
    Role
    PasswordResetToken
    UserController
    UserService
    AppUserRepository
    PasswordResetTokenRepository
  end
  subgraph product_service [product-service 8082]
    Product
    Category
    ProductSpecification
    ProductDocument
    ProductController
    ProductSearchController
    ProductService
    CategoryService
    ProductSearchService
    ProductRepository
    CategoryRepository
    ProductSpecificationRepository
    ProductSearchRepository
  end
  subgraph cart_service [cart-service 8084]
    Cart
    CartItem
    CartController
    CartService
    CartRepository
  end
  subgraph order_service [order-service 8086]
    Order
    OrderItem
    OrderStatus
    OrderController
    OrderService
    OrderRepository
  end
  subgraph payment_service [payment-service 8088]
    Payment
    PaymentStatus
    PaymentController
    PaymentService
    PaymentRepository
  end
  subgraph notification_service [notification-service 8090]
    Notification
    NotificationStatus
    NotificationChannel
    NotificationController
    NotificationService
    NotificationRepository
  end
```

---

## 1. user-service (port 8081)

### Major entities

| Class | Description |
|-------|-------------|
| `AppUser` | User entity (JPA) |
| `Role` | Enum/entity for user role |
| `PasswordResetToken` | JPA entity for password reset tokens |

### DTO classes

- **Request:** `RegisterRequest`, `LoginRequest`, `UpdateProfileRequest`, `PasswordResetRequestDto`, `PasswordResetConfirmDto`
- **Response:** `UserDto`, `AuthResponse`
- **Event:** `UserEvent`, `UserEventType`, `PasswordResetEvent`
- **Error:** `ErrorResponse`

### Service classes

- `UserService` (interface), `UserServiceImpl`
- `JwtService`
- `UserEventProducer` (Kafka producer for user-events, password-reset-events)

### Controller classes

- `UserController`

### Repository classes

- `AppUserRepository` (JpaRepository)
- `PasswordResetTokenRepository` (JpaRepository)

---

## 2. product-service (port 8082)

### Major entities

| Class | Description |
|-------|-------------|
| `Product` | JPA entity (uses `BaseModel` for id, timestamps) |
| `Category` | JPA entity |
| `ProductSpecification` | JPA entity |
| `BaseModel` | MappedSuperclass (id, createdAt, updatedAt) |
| `ProductDocument` | Elasticsearch document; also used as Kafka payload for product-events |

### DTO classes

- **Product:** `CreateProductDto`, `UpdateProductDto`, `ProductDto`, `ProductDetailsDto`, `ProductSpecificationDto`, `ProductCategoryDto`, `CreateProductSpecificationDto`, `ProductSearchDto`
- **Category:** `CategoryDto`, `CreateCategoryDto`, `UpdateCategoryDto`
- **Error:** `ErrorResponse`

### Service classes

- `ProductService` (interface), `ProductServiceImpl`
- `CategoryService` (interface), `CategoryServiceImpl`
- `ProductSearchService` (interface), `ProductSearchServiceImpl`
- `ProductSearchConsumer` (Kafka listener for product-events; in `event` package)

### Controller classes

- `ProductController`
- `ProductSearchController` (under `controller.search`)

### Repository classes

- `ProductRepository` (JpaRepository)
- `CategoryRepository` (JpaRepository)
- `ProductSpecificationRepository` (JpaRepository)
- `ProductSearchRepository` (Elasticsearch; under `repository.search`)

---

## 3. cart-service (port 8084)

### Major entities

| Class | Description |
|-------|-------------|
| `Cart` | MongoDB `@Document`; `userId`, `items`, timestamps |
| `Cart.CartItem` | Inner class: productId, productName, productDescription, imageUrl, price, quantity, categoryName |

### DTO classes

- **Request:** `AddToCartRequest`
- **Response:** `CartDto`, `CartItemDto`, `ProductSummaryDto` (under `dto.response.product`)
- **Event:** `ProductUpdateEvent` (incoming), `CartEvent`, `CartEventType`

### Service classes

- `CartService` (interface), `CartServiceImpl`
- `CartEventProducer` (Kafka)
- `ProductUpdateListener` (Kafka consumer for product-updates)
- `ProductServiceClient` (HTTP client; under `service.client`)

### Controller classes

- `CartController`

### Repository classes

- `CartRepository` (`MongoRepository<Cart, String>`)

---

## 4. order-service (port 8086)

### Major entities

| Class | Description |
|-------|-------------|
| `Order` | JPA entity: userId, status, totalAmount, orderItems |
| `OrderItem` | JPA entity: productId, quantity, price, etc. |
| `OrderStatus` | Enum |

### DTO classes

- **Request:** `CreateOrderRequest`, `CreateOrderItemRequest`, `UpdateOrderStatusRequest`
- **Response:** `OrderDto`, `OrderItemDto`
- **Event:** `OrderEvent`, `OrderEventType`
- **Error:** `ErrorResponse`

### Service classes

- `OrderService` (interface), `OrderServiceImpl`
- `OrderEventProducer` (Kafka producer for order-events)

### Controller classes

- `OrderController`

### Repository classes

- `OrderRepository` (JpaRepository)

---

## 5. payment-service (port 8088)

### Major entities

| Class | Description |
|-------|-------------|
| `Payment` | JPA entity |
| `PaymentStatus` | Enum |

### DTO classes

- **Request:** `CreatePaymentRequest`
- **Response:** `PaymentDto`
- **Event:** `PaymentEvent`, `PaymentEventType`
- **Error:** `ErrorResponse`

### Service classes

- `PaymentService` (interface), `PaymentServiceImpl`
- `StripeService` (Stripe PaymentIntent integration)
- `PaymentEventProducer` (Kafka)
- `OrderEventListener` (Kafka consumer for order-events)

### Controller classes

- `PaymentController`

### Repository classes

- `PaymentRepository` (JpaRepository)

---

## 6. notification-service (port 8090)

### Major entities

| Class | Description |
|-------|-------------|
| `Notification` | JPA entity |
| `NotificationStatus` | Enum |
| `NotificationChannel` | Enum |

### DTO classes

- **Request:** `SendNotificationRequest`
- **Response:** `NotificationDto`
- **Event:** `NotificationEvent`, `NotificationEventType`
- **Error:** `ErrorResponse`

### Service classes

- `NotificationService` (interface), `NotificationServiceImpl`
- `EmailService` (SES integration)
- `NotificationEventProducer` (Kafka)
- `OrderEventListener` (Kafka consumer for order-events)
- `PaymentEventListener` (Kafka consumer for payment-events)

### Controller classes

- `NotificationController`

### Repository classes

- `NotificationRepository` (JpaRepository)
