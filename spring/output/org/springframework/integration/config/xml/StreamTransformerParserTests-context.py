from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import StreamTransformer
from spring.models.org.springframework.schema.integration import StreamTransformerType


obj = Beans(
    choice=[
        Channel(
            id='directInput'
        ),
        Channel(
            id='queueInput',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='1'
            )
        ),
        StreamTransformer(
            output_channel='output',
            input_channel='directInput'
        ),
        StreamTransformer(
            poller=Poller(
                fixed_delay='1'
            ),
            output_channel='output',
            input_channel='queueInput'
        ),
        Chain(
            choice=[
                StreamTransformerType(
                    id='withCharset',
                    charset='UTF-8'
                ),
            ],
            output_channel='output',
            input_channel='charsetChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
