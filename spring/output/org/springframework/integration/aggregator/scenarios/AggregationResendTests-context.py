from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='input_for_aggregator_with_explicit_timeout'
        ),
        Channel(
            id='input_for_aggregator_without_explicit_timeout'
        ),
        Channel(
            id='aggregator_with_explicit_timeout_channel'
        ),
        Channel(
            id='aggregator_without_explicit_timeout_channel'
        ),
        Channel(
            id='reply',
            choice=QueueType(
                capacity='10'
            )
        ),
        Splitter(
            id='splitter_to_aggregator_with_explicit_timeout',
            output_channel='aggregator_with_explicit_timeout_channel',
            input_channel='input_for_aggregator_with_explicit_timeout'
        ),
        Splitter(
            id='splitter_to_aggregator_without_explicit_timeout',
            output_channel='aggregator_without_explicit_timeout_channel',
            input_channel='input_for_aggregator_without_explicit_timeout'
        ),
        Aggregator(
            id='aggregator_without_explicit_timeout',
            input_channel='aggregator_without_explicit_timeout_channel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans             https://www.springframework.org/schema/beans/spring-beans.xsd             http://www.springframework.org/schema/integration             https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
