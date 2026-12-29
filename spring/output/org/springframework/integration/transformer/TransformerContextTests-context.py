from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HandlerAdviceChainType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='50'
            )
        ),
        Transformer(
            id='pojoTransformer',
            ref='testBean',
            method='upperCase',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        Bean(
                            class_value='org.springframework.integration.transformer.TransformerContextTests$FooAdvice'
                        ),
                    ]
                ),
            ],
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.transformer.TestBean'
        ),
        Transformer(
            choice=[
                Bean(
                    class_value='org.springframework.integration.transformer.TransformerContextTests$Bar'
                ),
            ],
            output_channel='output',
            input_channel='direct'
        ),
        Transformer(
            ref='trans',
            method='handleMessage',
            requires_reply=False,
            output_channel='output',
            input_channel='directRef'
        ),
        Bean(
            id='trans',
            class_value='org.springframework.integration.transformer.TransformerContextTests$Bar'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
