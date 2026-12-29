from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import HeaderEnricherType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        HeaderEnricher(
            choice=[
                HeaderEnricherType.HeaderChannelsToString(

                ),
            ],
            output_channel='next',
            input_channel='input'
        ),
        HeaderEnricher(
            choice=[
                HeaderEnricherType.HeaderChannelsToString(
                    time_to_live_expression='120000'
                ),
            ],
            output_channel='next',
            input_channel='inputTtl'
        ),
        HeaderEnricher(
            choice=[
                HeaderEnricherType.HeaderChannelsToString(
                    time_to_live_expression="headers['channelTTL'] ?: 240000"
                ),
            ],
            output_channel='next',
            input_channel='inputCustomTtl'
        ),
        Transformer(
            choice=[
                Bean(
                    class_value='org.springframework.integration.channel.registry.HeaderChannelRegistryTests$Foo'
                ),
            ],
            input_channel='next'
        ),
        Channel(
            id='inputPolled',
            choice=QueueType(

            )
        ),
        HeaderEnricher(
            choice=[
                HeaderEnricherType.HeaderChannelsToString(

                ),
                BasePollerType(
                    fixed_delay='100'
                ),
            ],
            output_channel='nextPolled',
            input_channel='inputPolled'
        ),
        Transformer(
            choice=[
                Bean(
                    class_value='org.springframework.integration.channel.registry.HeaderChannelRegistryTests$Foo'
                ),
            ],
            input_channel='nextPolled'
        ),
        Channel(
            id='alreadyAString',
            choice=QueueType(

            )
        ),
        Channel(
            id='alreadyAnotherString',
            choice=QueueType(

            )
        ),
        Gateway(
            id='gatewayNoReplyChannel',
            service_interface='org.springframework.integration.channel.registry.HeaderChannelRegistryTests$Gateway',
            default_request_channel='inputGateNoReplyChannel'
        ),
        Channel(
            id='inputGateNoReplyChannel'
        ),
        HeaderEnricher(
            choice=[
                HeaderEnricherType.HeaderChannelsToString(

                ),
            ],
            output_channel='nextGateNoReplyChannel',
            input_channel='inputGateNoReplyChannel'
        ),
        Transformer(
            choice=[
                Bean(
                    class_value='org.springframework.integration.channel.registry.HeaderChannelRegistryTests$Foo'
                ),
            ],
            input_channel='nextGateNoReplyChannel'
        ),
        Gateway(
            id='gatewayExplicitReplyChannel',
            service_interface='org.springframework.integration.channel.registry.HeaderChannelRegistryTests$Gateway',
            default_request_channel='inputGateExplicitReplyChannel',
            default_reply_channel='reply'
        ),
        Channel(
            id='inputGateExplicitReplyChannel'
        ),
        HeaderEnricher(
            choice=[
                HeaderEnricherType.HeaderChannelsToString(

                ),
            ],
            output_channel='nextGateExplicitReplyChannel',
            input_channel='inputGateExplicitReplyChannel'
        ),
        Transformer(
            choice=[
                Bean(
                    class_value='org.springframework.integration.channel.registry.HeaderChannelRegistryTests$Foo'
                ),
            ],
            output_channel='reply',
            input_channel='nextGateExplicitReplyChannel'
        ),
        Channel(
            id='reply'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
