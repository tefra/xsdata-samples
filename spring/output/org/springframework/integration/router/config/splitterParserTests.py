from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(
                capacity='10'
            )
        ),
        Splitter(
            id='splitterAdapterWithRefAndMethod',
            ref='splitterBean',
            method='split',
            output_channel='output',
            input_channel='splitterAdapterWithRefAndMethodInput'
        ),
        Splitter(
            id='splitterAdapterWithRefOnly',
            ref='splitterBean',
            output_channel='output',
            input_channel='splitterAdapterWithRefOnlyInput'
        ),
        Splitter(
            id='splitterImplementation',
            ref='splitterImpl',
            output_channel='output',
            input_channel='splitterImplementationInput'
        ),
        Splitter(
            id='splitterImplementationRequiresReply',
            requires_reply=True,
            output_channel='output',
            input_channel='requiresReplyInput'
        ),
        Splitter(
            id='splitterBeanNoSequence',
            ref='splitterBean',
            apply_sequence='false',
            output_channel='output',
            input_channel='noSequenceInput'
        ),
        Bean(
            id='splitterBean',
            class_value='org.springframework.integration.router.config.TestSplitterBean'
        ),
        Bean(
            id='splitterImpl',
            class_value='org.springframework.integration.router.config.TestSplitterImpl'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
