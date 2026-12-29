from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AnnotationConfig
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        AnnotationConfig(

        ),
        AnnotationConfig(

        ),
        Bean(
            id='annotatedEndpoint',
            class_value='org.springframework.integration.config.annotation.AnnotatedEndpointActivationTests.AnnotatedEndpoint'
        ),
        Bean(
            id='annotatedEndpoint2',
            class_value='org.springframework.integration.config.annotation.AnnotatedEndpointActivationTests.AnnotatedEndpoint2'
        ),
        Bean(
            id='annotatedEndpoint3',
            class_value='org.springframework.integration.config.annotation.AnnotatedEndpointActivationTests.AnnotatedEndpoint3'
        ),
        Channel(
            id='input'
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='10'
            )
        ),
        Channel(
            id='inputAsync'
        ),
        Channel(
            id='outputAsync',
            choice=QueueType(
                capacity='10'
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd    http://www.springframework.org/schema/util https://www.springframework.org/schema/util/spring-util.xsd',
    }
)
