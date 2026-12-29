from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Delayer
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='messageStore',
            choice=[
                ConstructorArg(
                    value_attribute='#{T (org.springframework.integration.redis.RedisContainerTest).connectionFactory() }'
                ),
            ],
            class_value='org.springframework.integration.redis.store.RedisMessageStore'
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Delayer(
            default_delay='1000',
            message_store='messageStore',
            id='#{T (org.springframework.integration.redis.store.DelayerHandlerRescheduleIntegrationTests).DELAYER_ID}',
            output_channel='output',
            input_channel='input'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd  http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
