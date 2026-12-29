from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import RecipientListRouter
from spring.models.org.springframework.schema.integration import RecipientSelectorExpressionChannelType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='splitter'
        ),
        Splitter(
            id='upstream-splitter',
            output_channel='upstream-splits',
            input_channel='splitter'
        ),
        Splitter(
            id='downstream-splitter',
            output_channel='downstream-splits',
            input_channel='upstream-splits'
        ),
        Aggregator(
            id='first-aggregator',
            output_channel='pre-output',
            input_channel='downstream-splits'
        ),
        Aggregator(
            id='second-aggregator',
            input_channel='pre-output'
        ),
        Channel(
            id='router'
        ),
        RecipientListRouter(
            id='upstream-router',
            apply_sequence=True,
            recipient=[
                RecipientSelectorExpressionChannelType(
                    channel='upstream-splits'
                ),
                RecipientSelectorExpressionChannelType(
                    channel='upstream-another'
                ),
            ],
            input_channel='router'
        ),
        Splitter(
            id='downstream-another',
            output_channel='downstream-splits',
            input_channel='upstream-another'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans             https://www.springframework.org/schema/beans/spring-beans.xsd             http://www.springframework.org/schema/integration             https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
