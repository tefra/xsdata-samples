from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Barrier
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import OutboundChannelAdapter
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='in',
            choice=QueueType(

            )
        ),
        Barrier(
            transactional_or_request_handler_advice_chain_or_poller=[
                Poller(
                    fixed_delay='100'
                ),
            ],
            output_channel='out',
            input_channel='in',
            id='barrier1',
            timeout='10000',
            trigger_timeout='5000',
            requires_reply='true',
            correlation_strategy_expression="'foo'",
            discard_channel='discards'
        ),
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
        Channel(
            id='discards',
            choice=QueueType(

            )
        ),
        Channel(
            id='release'
        ),
        OutboundChannelAdapter(
            channel='release',
            ref='barrier1.handler',
            method='trigger'
        ),
        Barrier(
            transactional_or_request_handler_advice_chain_or_poller=[
                Poller(
                    fixed_delay='1000000'
                ),
            ],
            input_channel='nullChannel',
            auto_startup=False,
            id='barrier2',
            timeout='10000'
        ),
        Barrier(
            input_channel='release',
            auto_startup=False,
            id='barrier3',
            timeout='123',
            requires_reply='true',
            correlation_strategy='cs',
            output_processor='mgp'
        ),
        Bean(
            id='mgp',
            class_value='org.springframework.integration.config.xml.BarrierParserTests$TestMGP'
        ),
        Bean(
            id='cs',
            class_value='org.springframework.integration.config.xml.BarrierParserTests$TestCS'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
