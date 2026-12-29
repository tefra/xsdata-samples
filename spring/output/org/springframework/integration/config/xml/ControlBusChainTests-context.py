from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ControlBusType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Chain(
            choice=[
                ControlBusType(

                ),
            ],
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.config.xml.ControlBusChainTests$Service'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
