package com.dembasiby.productservice.service;

import com.dembasiby.productservice.dto.event.ProductUpdateEvent;
import lombok.RequiredArgsConstructor;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class ProductUpdateEventProducer {

    private static final String TOPIC = "product-updates";

    private final KafkaTemplate<String, Object> kafkaTemplate;

    public void publish(ProductUpdateEvent event) {
        kafkaTemplate.send(TOPIC, event.getProductId(), event);
    }
}
