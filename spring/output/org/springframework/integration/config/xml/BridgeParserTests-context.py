from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='pollableChannel',
            choice=QueueType(

            )
        ),
        Bridge(
            other_element_or_poller=[
                Poller(
                    fixed_delay='3000',
                    max_messages_per_poll='2'
                ),
            ],
            output_channel='output1',
            input_channel='pollableChannel'
        ),
        Channel(
            id='output1',
            choice=QueueType(

            )
        ),
        Channel(
            id='subscribableChannel'
        ),
        Bridge(
            output_channel='output2',
            input_channel='subscribableChannel'
        ),
        Channel(
            id='output2',
            choice=QueueType(

            )
        ),
        Channel(
            id='stopperChannel'
        ),
        Bridge(
            input_channel='stopperChannel'
        ),
        Bridge(
            send_timeout='1234',
            input_channel='bridgeWithSendTimeoutChannel',
            id='bridgeWithSendTimeout'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
