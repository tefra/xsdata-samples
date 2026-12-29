from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AnnotationConfig
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        AnnotationConfig(

        ),
        Channel(
            id='inputChannel'
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(
                capacity='1'
            )
        ),
        ServiceActivator(
            ref='testBean',
            output_channel='outputChannel',
            input_channel='inputChannel'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.config.annotation.ServiceActivatorTestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
