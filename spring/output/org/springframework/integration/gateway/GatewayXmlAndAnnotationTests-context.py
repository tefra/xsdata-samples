from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Gateway


obj = Beans(
    choice=[
        Gateway(
            method=[
                Gateway.Method(
                    name='explicitTimeoutShouldOverrideDefault',
                    reply_timeout='456'
                ),
            ],
            service_interface='org.springframework.integration.gateway.GatewayXmlAndAnnotationTests$AGateway',
            default_request_channel='nullChannel',
            default_reply_timeout='123'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
