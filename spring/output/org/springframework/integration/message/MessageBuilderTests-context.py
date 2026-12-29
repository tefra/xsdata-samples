from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PublishSubscribeChannel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='in'
        ),
        ServiceActivator(
            choice=[
                Bean(
                    class_value='org.springframework.integration.message.MessageBuilderAtConfigTests.RequestHeaderCopyingEchoHandler'
                ),
            ],
            output_channel='pub',
            input_channel='in'
        ),
        PublishSubscribeChannel(
            id='pub'
        ),
        Bridge(
            output_channel='out',
            input_channel='pub'
        ),
        Bridge(
            output_channel='out',
            input_channel='pub'
        ),
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
        Bean(
            id='messageBuilderFactory',
            class_value='org.springframework.integration.support.MutableMessageBuilderFactory'
        ),
        Bean(
            id='integrationEvaluationContext',
            class_value='org.springframework.expression.spel.support.StandardEvaluationContext'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
