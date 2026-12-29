from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='50',
                    max_messages_per_poll='1'
                ),
            ],
            ref='counter',
            method='next',
            id='inboundEndpoint',
            channel='producerAndConsumerAutoStartupTestChannel'
        ),
        Channel(
            id='producerAndConsumerAutoStartupTestChannel'
        ),
        ServiceActivator(
            id='consumerEndpoint',
            ref='consumer',
            input_channel='producerAndConsumerAutoStartupTestChannel',
            phase='-100'
        ),
        Bean(
            id='counter',
            class_value='org.springframework.integration.endpoint.ProducerAndConsumerAutoStartupTests$Counter'
        ),
        Bean(
            id='consumer',
            class_value='org.springframework.integration.endpoint.ProducerAndConsumerAutoStartupTests$Consumer'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
