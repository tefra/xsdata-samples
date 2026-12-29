from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PriorityQueueType


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=PriorityQueueType(
                comparator='comparator',
                message_store='messageStore'
            )
        ),
        Bean(
            id='messageStore',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
        Bean(
            id='comparator',
            class_value='org.springframework.integration.aggregator.MessageSequenceComparator'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
