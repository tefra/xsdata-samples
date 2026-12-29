from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import HeaderEnricherType
from spring.models.org.springframework.schema.integration import MessageHistory
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        Gateway(
            id='sampleGateway',
            service_interface='org.springframework.integration.history.MessageHistoryIntegrationTests.SampleGateway',
            default_request_channel='bridgeInChannel'
        ),
        Channel(
            id='bridgeInChannel',
            choice=QueueType(

            )
        ),
        Bridge(
            other_element_or_poller=[
                Poller(
                    fixed_delay='100',
                    max_messages_per_poll='1'
                ),
            ],
            output_channel='headerEnricherChannel',
            input_channel='bridgeInChannel',
            id='testBridge'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='foo',
                    name='foo'
                ),
            ],
            id='testHeaderEnricher',
            output_channel='chainChannel',
            input_channel='headerEnricherChannel'
        ),
        Chain(
            choice=[
                HeaderEnricherType(
                    choice=[
                        UserDefinedHeaderType(
                            value='baz',
                            name='baz'
                        ),
                    ]
                ),
            ],
            output_channel='filterChannel',
            input_channel='chainChannel',
            id='sampleChain'
        ),
        Filter(
            id='testFilter',
            expression_attribute="payload.equals('hello')",
            output_channel='splitterChannel',
            input_channel='filterChannel'
        ),
        Splitter(
            id='testSplitter',
            output_channel='aggregatorChannel',
            input_channel='splitterChannel'
        ),
        Aggregator(
            id='testAggregator',
            output_channel='endOfThePipeChannel',
            input_channel='aggregatorChannel'
        ),
        Channel(
            id='endOfThePipeChannel'
        ),
        MessageHistory(

        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
