from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='in',
            choice=QueueType(

            )
        ),
        Bridge(
            other_element_or_poller=[
                Poller(
                    fixed_rate='5000'
                ),
            ],
            output_channel='store',
            input_channel='in'
        ),
        Channel(
            id='store',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans            https://www.springframework.org/schema/beans/spring-beans.xsd            http://www.springframework.org/schema/integration            https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
