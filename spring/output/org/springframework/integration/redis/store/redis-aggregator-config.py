from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Aggregator(
            message_store='redisStore',
            output_channel='outputChannel',
            input_channel='inputChannel'
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(

            )
        ),
        Bean(
            id='redisStore',
            choice=[
                ConstructorArg(
                    value_attribute='#{T (org.springframework.integration.redis.RedisContainerTest).connectionFactory()}'
                ),
            ],
            class_value='org.springframework.integration.redis.store.RedisMessageStore'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
