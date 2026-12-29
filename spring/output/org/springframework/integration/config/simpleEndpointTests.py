from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='endpointParserTestInput',
            choice=QueueType(
                capacity='50'
            )
        ),
        ServiceActivator(
            ref='testHandler',
            choice=[
                BasePollerType(
                    fixed_delay='100'
                ),
            ],
            input_channel='endpointParserTestInput'
        ),
        Bean(
            id='testHandler',
            choice=[
                ConstructorArg(
                    value_attribute='1'
                ),
            ],
            class_value='org.springframework.integration.config.TestHandler'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
