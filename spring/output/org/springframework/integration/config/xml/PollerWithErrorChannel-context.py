from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HeaderSubElementType
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='1000'
                ),
            ],
            header=[
                HeaderSubElementType(
                    name='eChannel',
                    value='eChannel'
                ),
            ],
            expression_attribute='5/0',
            id='withErrorHeader',
            channel='serviceChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='1000',
                    error_channel='eChannel'
                ),
            ],
            expression_attribute='5/0',
            id='withErrorChannel',
            channel='serviceChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='1000',
                    error_channel='eChannel'
                ),
            ],
            header=[
                HeaderSubElementType(
                    name='errorChannel',
                    value='errChannel'
                ),
            ],
            expression_attribute='5/0',
            id='withErrorChannelAndHeader',
            channel='serviceChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='1000',
                    error_channel='eChannel'
                ),
            ],
            header=[
                HeaderSubElementType(
                    name='errorChannel',
                    value='errChannel'
                ),
            ],
            expression_attribute='5',
            id='withErrorChannelAndHeaderErrorOnSend',
            channel='serviceChannel',
            auto_startup=False
        ),
        Channel(
            id='serviceChannel'
        ),
        ServiceActivator(
            expression_attribute='payload/0',
            input_channel='serviceChannel'
        ),
        Channel(
            id='serviceWithPollerChannel',
            choice=QueueType(

            )
        ),
        ServiceActivator(
            choice=[
                BasePollerType(
                    fixed_rate='1000',
                    error_channel='serviceErrorChannel'
                ),
            ],
            expression_attribute='5/0',
            input_channel='serviceWithPollerChannel'
        ),
        Channel(
            id='eChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='errChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='serviceErrorChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/task https://www.springframework.org/schema/task/spring-task.xsd',
    }
)
