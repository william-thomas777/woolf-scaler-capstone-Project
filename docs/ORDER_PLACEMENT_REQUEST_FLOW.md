# Request Flow: User Places an Order

## 1. API endpoint

- **Public URL (via Kong):** `POST /api/orders`
- **Internal (order-service):** `POST /` (Kong strips `/api/orders` and forwards to [order-service](kong/kong.yml) at `http://order-service:8086`)
- **Request body:** [CreateOrderRequest](order-service/src/main/java/com/dembasiby/orderservice/dto/request/CreateOrderRequest.java): `shippingAddress` (optional), `items` (required list of `CreateOrderItemRequest`: `productId`, `productName`, `quantity`, `price`)
- **Auth:** JWT required; `userId` is taken from `Authentication.getPrincipal()` (e.g. `"1"`)

---

## 2. Controller

- **Class:** [OrderController](order-service/src/main/java/com/dembasiby/orderservice/controller/OrderController.java) (no class-level `@RequestMapping`; path is effectively `/` after gateway)
- **Method:** `createOrder(Authentication authentication, @Valid @RequestBody CreateOrderRequest request)`
- **Behavior:** Extracts `userId` from authentication, delegates to `orderService.createOrder(request, userId)`, returns `201 CREATED` with [OrderDto](order-service/src/main/java/com/dembasiby/orderservice/dto/response/OrderDto.java) in the body.

---

## 3. Service layer

- **Interface:** [OrderService](order-service/src/main/java/com/dembasiby/orderservice/service/OrderService.java) — `createOrder(CreateOrderRequest request, String userId)`
- **Implementation:** [OrderServiceImpl.createOrder](order-service/src/main/java/com/dembasiby/orderservice/service/OrderServiceImpl.java):
  1. **Map:** `OrderMapper.toOrder(request, userId)` builds an [Order](order-service/src/main/java/com/dembasiby/orderservice/model/Order.java) with `OrderStatus.PENDING`, computes `totalAmount` from items, sets `shippingAddress` and linked [OrderItem](order-service/src/main/java/com/dembasiby/orderservice/model/OrderItem.java)s.
  2. **Persist:** `orderRepository.save(order)` (see Repository layer).
  3. **Publish:** `publishEvent(savedOrder, OrderEventType.ORDER_CREATED)` (see Kafka section).
  4. **Return:** `OrderMapper.toOrderDto(savedOrder)` as the response DTO.

---

## 4. Repository layer

- **Interface:** [OrderRepository](order-service/src/main/java/com/dembasiby/orderservice/repository/OrderRepository.java) extends `JpaRepository<Order, Long>`
- **Used in create flow:** `save(Order order)` — persists the order and its cascade `OrderItem` entities to MySQL (`orders` / `order_items` tables). No custom query for create; `findByUserIdOrderByCreatedAtDesc` is used elsewhere (e.g. "my orders").

---

## 5. Kafka events triggered

- **On place order:** A single event is published: **ORDER_CREATED**.
- **Producer:** [OrderEventProducer](order-service/src/main/java/com/dembasiby/orderservice/service/OrderEventProducer.java) — `publish(OrderEvent event)` sends to topic `order-events` with key `event.getUserId()` and value [OrderEvent](order-service/src/main/java/com/dembasiby/orderservice/dto/response/event/OrderEvent.java) (serialized as JSON): `eventId`, `type`, `orderId`, `userId`, `totalAmount`, `timestamp`.
- **Topic:** Created via [KafkaConfig](order-service/src/main/java/com/dembasiby/orderservice/config/KafkaConfig.java) (`order-events`).

---

## 6. Payment service interaction (on "place order")

- **Consumer:** [OrderEventListener](payment-service/src/main/java/com/dembasiby/paymentservice/service/OrderEventListener.java) — `@KafkaListener(topics = "order-events", groupId = "payment-group")`.
- **Behavior:** It only acts when `type == "ORDER_CONFIRMED"`. For **ORDER_CREATED** (emitted when the user places an order), it does **nothing** — no payment is initiated at placement time.
- **When payment is triggered:** When the order is later updated to CONFIRMED (e.g. via `PUT /api/orders/{orderId}/status` with `CONFIRMED`), order-service publishes **ORDER_CONFIRMED**; payment-service then builds [CreatePaymentRequest](payment-service/src/main/java/com/dembasiby/paymentservice/dto/request/CreatePaymentRequest.java) and calls `paymentService.createPayment(request, userId)`.

---

## 7. Notification service interaction (on "place order")

- **Consumer:** [OrderEventListener](notification-service/src/main/java/com/dembasiby/notificationservice/service/OrderEventListener.java) — `@KafkaListener(topics = "order-events", groupId = "notification-group")`.
- **Behavior:** It only sends email for `ORDER_CONFIRMED`, `ORDER_SHIPPED`, `ORDER_DELIVERED`, and `ORDER_CANCELLED`. For **ORDER_CREATED**, it falls into the `default` branch and **returns without sending** any notification.
- **Summary:** Placing an order does **not** trigger any notification; notifications are sent on confirm/ship/deliver/cancel.

---

## Full request lifecycle (diagram)

```mermaid
sequenceDiagram
    participant Client
    participant Kong
    participant OrderController
    participant OrderService
    participant OrderRepository
    participant MySQL
    participant OrderEventProducer
    participant Kafka as Kafka order-events
    participant PaymentListener as Payment OrderEventListener
    participant NotificationListener as Notification OrderEventListener

    Client->>Kong: POST /api/orders + JWT + CreateOrderRequest
    Kong->>OrderController: POST / (strip path)
    OrderController->>OrderService: createOrder(request, userId)
    OrderService->>OrderService: OrderMapper.toOrder() -> Order PENDING
    OrderService->>OrderRepository: save(order)
    OrderRepository->>MySQL: persist Order + OrderItems
    MySQL-->>OrderRepository: saved entity
    OrderRepository-->>OrderService: savedOrder
    OrderService->>OrderEventProducer: publish(ORDER_CREATED event)
    OrderEventProducer->>Kafka: send(order-events, userId, OrderEvent)
    OrderService->>OrderService: OrderMapper.toOrderDto(savedOrder)
    OrderService-->>OrderController: OrderDto
    OrderController-->>Kong: 201 CREATED + OrderDto
    Kong-->>Client: 201 + OrderDto

    Kafka->>PaymentListener: ORDER_CREATED
    PaymentListener->>PaymentListener: ignore (only ORDER_CONFIRMED)
    Kafka->>NotificationListener: ORDER_CREATED
    NotificationListener->>NotificationListener: ignore (default branch)
```

---

## Summary table

| Layer / Component | Role in "User places an order"                                                                  |
| ----------------- | ----------------------------------------------------------------------------------------------- |
| **API**           | `POST /api/orders` (Kong) → `POST /` (order-service), JWT auth.                                 |
| **Controller**    | Extracts `userId`, validates body, calls service, returns 201 + OrderDto.                       |
| **Service**       | Maps request → Order (PENDING), saves, publishes ORDER_CREATED, returns DTO.                    |
| **Repository**    | `save(order)` to MySQL (orders + order_items).                                                  |
| **Kafka**         | One event: ORDER_CREATED on topic `order-events`.                                               |
| **Payment**       | Consumes event but does nothing for ORDER_CREATED (only ORDER_CONFIRMED).                       |
| **Notification**  | Consumes event but does nothing for ORDER_CREATED (only CONFIRMED/SHIPPED/DELIVERED/CANCELLED). |

Payment and notification are triggered later when the order status is updated (e.g. to CONFIRMED), not at the moment the user places the order.
