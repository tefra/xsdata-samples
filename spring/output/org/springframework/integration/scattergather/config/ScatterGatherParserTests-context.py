from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import AggregatorType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import RecipientSelectorExpressionChannelType
from spring.models.org.springframework.schema.integration import ScatterGather
from spring.models.org.springframework.schema.integration import ScatterGatherType


obj = Beans(
    choice=[
        ScatterGather(
            id='scatterGather1',
            scatter_channel='scatterChannel',
            input_channel='input1'
        ),
        Bean(
            id='reaper',
            choice=[
                Property(
                    name='messageGroupStore',
                    value_attribute="#{@'scatterGather1.gatherer'.messageStore}"
                ),
            ],
            class_value='org.springframework.integration.store.MessageGroupStoreReaper'
        ),
        Bean(
            id='messageStore',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
        ScatterGather(
            scatterer_or_gatherer=[
                ScatterGatherType.Scatterer(
                    id='myScatterer',
                    recipient=[
                        RecipientSelectorExpressionChannelType(
                            channel='distributionChannel'
                        ),
                    ]
                ),
                AggregatorType(
                    id='myGatherer',
                    message_store='messageStore'
                ),
            ],
            id='scatterGather2',
            gather_channel='gatherChannel',
            gather_timeout='100',
            input_channel='input2'
        ),
        Channel(
            id='gatherChannel'
        ),
        Channel(
            id='distributionChannel'
        ),
        Channel(
            id='scatterChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd     http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
