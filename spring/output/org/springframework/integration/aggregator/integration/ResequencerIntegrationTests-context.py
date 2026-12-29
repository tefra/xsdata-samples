from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Resequencer
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Resequencer(
            id='resequencerLight',
            release_partial_sequences='true',
            output_channel='outputChannel',
            input_channel='resequencerLightInput'
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(

            )
        ),
        Resequencer(
            id='resequencerDeep',
            release_partial_sequences='true',
            output_channel='outputChannel',
            input_channel='resequencerDeepInput'
        ),
        ServiceActivator(
            id='customResequencer',
            ref='resequencer',
            output_channel='outputChannel',
            input_channel='inputChannel'
        ),
        Bean(
            id='resequencer',
            choice=[
                ConstructorArg(
                    name='releaseStrategy',
                    ref_attribute='releaseStrategy'
                ),
                ConstructorArg(
                    name='processor',
                    ref_attribute='customResequencerMessageGroupProcessor'
                ),
                ConstructorArg(
                    name='store',
                    ref_attribute='testMessageStore'
                ),
                ConstructorArg(
                    name='correlationStrategy',
                    ref_attribute='customCorrelationStrategy'
                ),
                Property(
                    name='sendPartialResultOnExpiry',
                    value_attribute='true'
                ),
            ],
            class_value='org.springframework.integration.aggregator.ResequencingMessageHandler'
        ),
        Bean(
            id='customResequencerMessageGroupProcessor',
            class_value='org.springframework.integration.aggregator.ResequencingMessageGroupProcessor'
        ),
        Bean(
            id='releaseStrategy',
            class_value='org.springframework.integration.config.ResequencerParserTests.TestReleaseStrategy'
        ),
        Bean(
            id='customCorrelationStrategy',
            choice=[
                ConstructorArg(
                    name='attributeName',
                    value_attribute='correlationId'
                ),
            ],
            class_value='org.springframework.integration.aggregator.HeaderAttributeCorrelationStrategy'
        ),
        Bean(
            id='testMessageStore',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
