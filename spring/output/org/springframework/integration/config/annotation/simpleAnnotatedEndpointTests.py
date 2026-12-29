from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AnnotationConfig
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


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
                capacity='5'
            )
        ),
        Bean(
            id='endpoint',
            class_value='org.springframework.integration.config.annotation.AnnotatedTestServiceWithAdvice'
        ),
        Channel(
            id='advisedIn'
        ),
        Channel(
            id='advisedOut',
            choice=QueueType(
                capacity='1'
            )
        ),
        Bean(
            id='advice',
            class_value='org.springframework.integration.config.annotation.MessagingAnnotationPostProcessorTests$ServiceActivatorAdvice'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
