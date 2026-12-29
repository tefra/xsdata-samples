from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HeaderSubElementType
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import OutboundChannelAdapter
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='queueChannel',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='queueChannelForHeadersTest',
            choice=QueueType(
                capacity='1'
            )
        ),
        OutboundChannelAdapter(
            id='outboundWithImplicitChannel',
            auto_startup=False,
            phase='-1',
            ref='consumer'
        ),
        OutboundChannelAdapter(
            id='methodInvokingConsumer',
            ref='testBean',
            method='store'
        ),
        OutboundChannelAdapter(
            id='expressionConsumer',
            expression='@testBean.store(payload)'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='10000',
                    max_messages_per_poll='1'
                ),
            ],
            ref='testBean',
            method='getMessage',
            id='methodInvokingSource',
            channel='queueChannel',
            auto_startup=False,
            phase='-1'
        ),
        Channel(
            id='withTimeoutChannel',
            choice=QueueType(

            )
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='800',
                    max_messages_per_poll='1'
                ),
            ],
            ref='testBean',
            method='getMessage',
            id='methodInvokingSourceWithTimeout',
            channel='withTimeoutChannel',
            auto_startup=False,
            send_timeout='999'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='10000',
                    max_messages_per_poll='1'
                ),
            ],
            header=[
                HeaderSubElementType(
                    name='foo',
                    value='ABC'
                ),
                HeaderSubElementType(
                    name='bar',
                    expression='new Integer(123)'
                ),
            ],
            ref='testBean',
            method='getMessage',
            id='methodInvokingSourceWithHeaders',
            channel='queueChannelForHeadersTest',
            auto_startup=False
        ),
        Bean(
            id='consumer',
            class_value='org.springframework.integration.config.TestConsumer'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.config.TestBean'
        ),
        Poller(
            fixed_delay='100',
            max_messages_per_poll='1',
            default=True
        ),
        Channel(
            id='channelAdapter1Channel',
            choice=QueueType(

            )
        ),
        Channel(
            id='channelAdapter2Channel',
            choice=QueueType(

            )
        ),
        Bean(
            id='counter1',
            class_value='java.util.concurrent.atomic.AtomicInteger'
        ),
        Bean(
            id='counter2',
            parent='counter1'
        ),
        InboundChannelAdapter(
            ref='counter1',
            method='incrementAndGet',
            channel='channelAdapter1Channel'
        ),
        InboundChannelAdapter(
            ref='counter2',
            method='incrementAndGet',
            channel='channelAdapter2Channel'
        ),
        Bean(
            id='testMessageSource',
            class_value='org.springframework.integration.config.TestSource'
        ),
        Channel(
            id='messageSourceRefChannel',
            choice=QueueType(

            )
        ),
        InboundChannelAdapter(
            ref='testMessageSource',
            id='adapterWithMessageSourceRef',
            channel='messageSourceRefChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
