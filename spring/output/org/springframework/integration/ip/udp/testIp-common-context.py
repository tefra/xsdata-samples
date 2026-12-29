from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='testIp',
            class_value='org.springframework.integration.ip.TestIp'
        ),
        Channel(
            id='udpOutChannel',
            choice=QueueType(
                capacity='1'
            )
        ),
        Bean(
            id='taskScheduler',
            choice=[
                Property(
                    name='daemon',
                    value_attribute='true'
                ),
                Property(
                    name='phase',
                    value_attribute='1073741823'
                ),
            ],
            class_value='org.springframework.scheduling.concurrent.ThreadPoolTaskScheduler'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd    http://www.springframework.org/schema/integration/stream    https://www.springframework.org/schema/integration/stream/spring-integration-stream.xsd    http://www.springframework.org/schema/integration/ip    https://www.springframework.org/schema/integration/ip/spring-integration-ip.xsd',
    }
)
