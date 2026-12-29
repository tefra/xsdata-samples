from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Entry
from spring.models.org.springframework.schema.beans import Map
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Router


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        Channel(
            id='strings',
            choice=QueueType(

            )
        ),
        Channel(
            id='discard',
            choice=QueueType(

            )
        ),
        Bean(
            id='payloadTypeRouter',
            choice=[
                Property(
                    name='resolutionRequired',
                    value_attribute='true'
                ),
                Property(
                    choice=Map(
                        entry=[
                            Entry(
                                key_attribute='java.lang.String',
                                value_attribute='strings'
                            ),
                        ]
                    ),
                    name='channelMappings'
                ),
            ],
            class_value='org.springframework.integration.router.PayloadTypeRouter'
        ),
        Router(
            id='router',
            default_output_channel='discard',
            ref='payloadTypeRouter',
            input_channel='input'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
