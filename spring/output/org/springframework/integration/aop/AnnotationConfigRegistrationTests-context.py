from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AnnotationConfig
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='testBean',
            class_value='org.springframework.integration.aop.AnnotationConfigRegistrationTests$TestBean'
        ),
        Channel(
            id='annotationConfigRegistrationTest',
            choice=QueueType(

            )
        ),
        Channel(
            id='defaultChannel',
            choice=QueueType(

            )
        ),
        AnnotationConfig(
            enable_publisher=AnnotationConfig.EnablePublisher(
                default_publisher_channel='defaultChannel'
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
