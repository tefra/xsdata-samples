from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import HandlerAdviceChainType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            id='myService',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        Bean(
                            choice=[
                                Property(
                                    name='threshold',
                                    value_attribute='1'
                                ),
                            ],
                            class_value='org.springframework.integration.handler.advice.RequestHandlerCircuitBreakerAdvice'
                        ),
                    ]
                ),
            ],
            expression_attribute='1 / 0',
            input_channel='input'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
