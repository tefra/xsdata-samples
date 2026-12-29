from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import OutboundChannelAdapter
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Channel(
            id='in',
            fixed_subscriber=True
        ),
        Transformer(
            expression_attribute='payload.toUpperCase()',
            output_channel='out',
            input_channel='in',
            auto_startup=False
        ),
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
        Channel(
            id='ocaFixedChannel',
            fixed_subscriber=True
        ),
        OutboundChannelAdapter(
            channel='ocaFixedChannel',
            expression="'foo'"
        ),
        Transformer(
            expression_attribute='payload.toUpperCase()',
            output_channel='out',
            input_channel='afterHandler',
            auto_startup=False
        ),
        Channel(
            id='afterHandler',
            fixed_subscriber=True
        ),
        OutboundChannelAdapter(
            channel='ocaFixedChannelAfter',
            expression="'foo'"
        ),
        Channel(
            id='ocaFixedChannelAfter',
            fixed_subscriber=True
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
