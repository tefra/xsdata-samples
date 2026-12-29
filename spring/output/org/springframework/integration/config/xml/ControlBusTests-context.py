from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ControlBus
from spring.models.org.springframework.schema.integration import MappingValueChannelType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Router


obj = Beans(
    choice=[
        Bean(
            id='integrationHeaderChannelRegistry',
            choice=[
                ConstructorArg(
                    value_attribute='100'
                ),
            ],
            class_value='org.springframework.integration.channel.DefaultHeaderChannelRegistry'
        ),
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
            auto_startup=True
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.config.xml.ControlBusTests$Service'
        ),
        Router(
            id='router',
            expression_attribute="headers['channel']",
            mapping=[
                MappingValueChannelType(
                    value='foo',
                    channel='bar'
                ),
                MappingValueChannelType(
                    value='baz',
                    channel='qux'
                ),
            ],
            input_channel='routerIn'
        ),
        Channel(
            id='bar'
        ),
        Channel(
            id='qux'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
