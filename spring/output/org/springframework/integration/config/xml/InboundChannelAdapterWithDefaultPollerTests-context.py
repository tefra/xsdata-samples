from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='input',
            choice=QueueType(

            )
        ),
        InboundChannelAdapter(
            expression_attribute="'test'",
            id='adapter',
            channel='input',
            auto_startup=False
        ),
        Poller(
            fixed_rate='12345',
            default=True
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
