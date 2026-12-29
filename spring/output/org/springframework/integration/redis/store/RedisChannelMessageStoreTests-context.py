from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PriorityQueueType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='redisConnectionFactory',
            class_value='org.springframework.integration.redis.RedisContainerTest',
            factory_method='connectionFactory'
        ),
        Bean(
            id='cms',
            choice=[
                ConstructorArg(
                    ref_attribute='redisConnectionFactory'
                ),
            ],
            class_value='org.springframework.integration.redis.store.RedisChannelMessageStore'
        ),
        Channel(
            id='testChannel1',
            choice=QueueType(
                message_store='cms'
            )
        ),
        Channel(
            id='testChannel2',
            choice=QueueType(
                message_store='cms'
            )
        ),
        Bean(
            id='priorityCms',
            choice=[
                ConstructorArg(
                    ref_attribute='redisConnectionFactory'
                ),
            ],
            class_value='org.springframework.integration.redis.store.RedisChannelPriorityMessageStore'
        ),
        Channel(
            id='testChannel3',
            choice=PriorityQueueType(
                message_store='priorityCms'
            )
        ),
        Channel(
            id='testChannel4',
            choice=PriorityQueueType(
                message_store='priorityCms'
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
