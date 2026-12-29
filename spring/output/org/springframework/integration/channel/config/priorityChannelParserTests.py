from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PriorityQueueType


obj = Beans(
    choice=[
        Channel(
            id='priorityChannelWithDefaultComparator',
            choice=PriorityQueueType(
                capacity='10'
            )
        ),
        Channel(
            id='priorityChannelWithCustomComparator',
            choice=PriorityQueueType(
                capacity='10',
                comparator='payloadComparator'
            )
        ),
        Channel(
            id='integerOnlyPriorityChannel',
            datatype='java.lang.Integer',
            choice=PriorityQueueType(
                capacity='10',
                comparator='payloadComparator'
            )
        ),
        Bean(
            id='payloadComparator',
            class_value='org.springframework.integration.channel.MessagePayloadTestComparator'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
