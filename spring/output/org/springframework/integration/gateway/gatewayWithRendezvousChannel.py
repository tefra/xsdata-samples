from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='requestChannel'
        ),
        ServiceActivator(
            ref='testHandler',
            input_channel='requestChannel'
        ),
        Bean(
            id='proxy',
            choice=[
                ConstructorArg(
                    value_attribute='org.springframework.integration.gateway.TestService'
                ),
                Property(
                    name='defaultRequestChannel',
                    ref_attribute='requestChannel'
                ),
            ],
            class_value='org.springframework.integration.gateway.GatewayProxyFactoryBean'
        ),
        Bean(
            id='testHandler',
            class_value='org.springframework.integration.gateway.TestHandler'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
