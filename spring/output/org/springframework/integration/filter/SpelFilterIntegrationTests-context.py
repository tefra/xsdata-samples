from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='positives',
            choice=QueueType(

            )
        ),
        Channel(
            id='negatives',
            choice=QueueType(

            )
        ),
        Channel(
            id='evens',
            choice=QueueType(

            )
        ),
        Channel(
            id='odds',
            choice=QueueType(

            )
        ),
        Filter(
            expression_attribute='payload > 0',
            discard_channel='negatives',
            output_channel='positives',
            input_channel='simpleInput'
        ),
        Filter(
            expression_attribute='@testBean.isEven(payload)',
            discard_channel='odds',
            output_channel='evens',
            input_channel='beanResolvingInput'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.filter.SpelFilterIntegrationTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
