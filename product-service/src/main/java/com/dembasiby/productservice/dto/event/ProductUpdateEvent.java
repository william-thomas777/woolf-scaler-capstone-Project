package com.dembasiby.productservice.dto.event;

import lombok.*;

import java.math.BigDecimal;

/**
 * Event payload for product-updates topic. Shape must match cart-service's
 * ProductUpdateEvent for JSON compatibility.
 */
@Getter
@Setter
@AllArgsConstructor
@NoArgsConstructor
@Builder
public class ProductUpdateEvent {
    private String productId;
    private String title;
    private String description;
    private String imageUrl;
    private BigDecimal price;
    private String categoryName;
    private boolean isDeleted;
}
