from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ControlBus
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='input',
            choice=QueueType(

            )
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        ControlBus(
            poller=BasePollerType(
                fixed_rate='100'
            ),
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.config.xml.ControlBusExplicitPollerTests$Service'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
