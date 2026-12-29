from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='redisConnectionFactory',
            class_value='org.springframework.integration.redis.RedisContainerTest',
            factory_method='connectionFactory'
        ),
        Aggregator(
            release_strategy='latching',
            lock_registry='redisLockRegistry',
            message_store='sms',
            expire_groups_upon_completion=True,
            output_channel='out',
            input_channel='in'
        ),
        Bean(
            id='latching',
            class_value='org.springframework.integration.redis.util.AggregatorWithRedisLocksTests$LatchingReleaseStrategy'
        ),
        Bean(
            id='redisLockRegistry',
            choice=[
                ConstructorArg(
                    ref_attribute='redisConnectionFactory'
                ),
                ConstructorArg(
                    value_attribute='aggregatorWithRedisLocksTests'
                ),
            ],
            class_value='org.springframework.integration.redis.util.RedisLockRegistry'
        ),
        Bean(
            id='sms',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
        Aggregator(
            release_strategy='latching',
            lock_registry='redisLockRegistry2',
            message_store='sms',
            expire_groups_upon_completion=True,
            output_channel='out',
            input_channel='in2'
        ),
        Bean(
            id='redisLockRegistry2',
            choice=[
                ConstructorArg(
                    ref_attribute='redisConnectionFactory'
                ),
                ConstructorArg(
                    value_attribute='aggregatorWithRedisLocksTests'
                ),
            ],
            class_value='org.springframework.integration.redis.util.RedisLockRegistry'
        ),
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
