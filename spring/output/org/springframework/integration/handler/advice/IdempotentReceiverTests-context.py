from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HandlerAdviceChainType
from spring.models.org.springframework.schema.integration import IdempotentReceiver
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Bean(
            id='advice',
            class_value='org.springframework.integration.handler.advice.IdempotentReceiverTests$TestAdvice'
        ),
        Bean(
            id='store',
            class_value='org.springframework.integration.metadata.SimpleMetadataStore'
        ),
        Bean(
            id='store2',
            class_value='org.springframework.integration.metadata.SimpleMetadataStore'
        ),
        IdempotentReceiver(
            id='idempotentReceiverInterceptor',
            endpoint='my*, output',
            metadata_store='store',
            key_expression='payload',
            throw_exception_on_rejection='true'
        ),
        IdempotentReceiver(
            id='idempotentReceiverInterceptor2',
            endpoint='myService2',
            metadata_store='store2',
            key_expression='payload.toUpperCase()'
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        ServiceActivator(
            id='myService',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        HandlerAdviceChainType.Ref(
                            bean='advice'
                        ),
                    ]
                ),
            ],
            expression_attribute='payload',
            output_channel='output',
            input_channel='input'
        ),
        ServiceActivator(
            id='myService2',
            expression_attribute='payload',
            output_channel='output',
            input_channel='input2'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans     https://www.springframework.org/schema/beans/spring-beans.xsd     http://www.springframework.org/schema/integration     https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
