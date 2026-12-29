from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='queueChannel',
            choice=QueueType(
                capacity='1'
            )
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='10000',
                    max_messages_per_poll='1'
                ),
                Bean(
                    class_value='org.springframework.integration.config.ChannelAdapterParserTests$SampleBean'
                ),
            ],
            method='getMessage',
            id='methodInvokingSource',
            channel='queueChannel',
            auto_startup=False
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
