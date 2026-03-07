package com.dembasiby.productservice.dto.product;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.math.BigDecimal;

@Getter
@Setter
@NoArgsConstructor
public class CreateProductDto {
    @NotBlank
    private String title;
    private String description;
    private String imageUrl;

    @NotNull
    @Positive
    private BigDecimal price;

    @NotNull
    private Long categoryId;
}
