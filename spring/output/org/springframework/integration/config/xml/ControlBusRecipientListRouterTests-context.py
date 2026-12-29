from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ControlBus
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import RecipientListRouter


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        ControlBus(
            output_channel='output',
            send_timeout='100',
            input_channel='input',
            order='1',
            auto_startup=False
        ),
        RecipientListRouter(
            id='simpleRouter',
            input_channel='routingChannelA'
        ),
        Channel(
            id='channel1',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel2',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel3',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel4',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel5',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel6',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel7',
            choice=QueueType(
                capacity='1'
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
