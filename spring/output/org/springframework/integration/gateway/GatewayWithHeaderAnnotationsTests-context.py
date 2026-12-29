from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Gateway(
            id='gateway',
            service_interface='org.springframework.integration.gateway.GatewayWithHeaderAnnotationsTests$TestService',
            default_request_channel='requestChannel'
        ),
        ServiceActivator(
            expression_attribute='payload + headers.priority + headers.$custom + headers.baz',
            input_channel='requestChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
