from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans


obj = Beans(
    choice=[
        Bean(
            id='integrationConversionService',
            class_value='org.springframework.context.support.ConversionServiceFactoryBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
