from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import FilterType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='adapterOutput',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='implementationOutput',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='discardOutput',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='discardAndExceptionOutput',
            choice=QueueType(
                capacity='1'
            )
        ),
        Filter(
            id='advised',
            ref='selectorBean',
            method='hasText',
            request_handler_advice_chain=FilterType.RequestHandlerAdviceChain(
                ref_or_other_element_or_retry_advice=[
                    Bean(
                        class_value='org.springframework.integration.config.FilterParserTests$FooFilter'
                    ),
                ],
                discard_within_advice='false'
            ),
            output_channel='adapterOutput',
            input_channel='adapterInput'
        ),
        Bean(
            id='selectorBean',
            class_value='org.springframework.integration.config.FilterParserTests$TestSelectorBean'
        ),
        Filter(
            id='notAdvised',
            ref='selectorImpl',
            output_channel='implementationOutput',
            input_channel='implementationInput'
        ),
        Filter(
            ref='selectorImpl',
            throw_exception_on_rejection=True,
            output_channel='implementationOutput',
            input_channel='exceptionInput'
        ),
        Bean(
            id='selectorImpl',
            class_value='org.springframework.integration.config.FilterParserTests$TestSelectorImpl'
        ),
        Filter(
            ref='selectorBean',
            method='hasText',
            discard_channel='discardOutput',
            output_channel='adapterOutput',
            input_channel='discardInput'
        ),
        Filter(
            ref='selectorBean',
            method='hasText',
            discard_channel='discardAndExceptionOutput',
            throw_exception_on_rejection=True,
            output_channel='adapterOutput',
            input_channel='discardAndExceptionInput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
