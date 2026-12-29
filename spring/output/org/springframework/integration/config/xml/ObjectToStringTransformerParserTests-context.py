from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ObjectToStringTransformer
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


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
        ObjectToStringTransformer(
            output_channel='output',
            input_channel='directInput'
        ),
        ObjectToStringTransformer(
            poller=Poller(
                fixed_delay='10000'
            ),
            output_channel='output',
            input_channel='queueInput'
        ),
        ObjectToStringTransformer(
            id='withCharset',
            charset='FOO',
            output_channel='nullChannel',
            input_channel='charsetChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
