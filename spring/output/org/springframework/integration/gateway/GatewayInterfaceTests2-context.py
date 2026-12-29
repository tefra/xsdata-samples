from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import HeaderSubElementType


obj = Beans(
    choice=[
        Gateway(
            default_header=[
                HeaderSubElementType(
                    name='name',
                    expression='method.name'
                ),
                HeaderSubElementType(
                    name='string',
                    expression='method.toString()'
                ),
                HeaderSubElementType(
                    name='object',
                    expression='method'
                ),
            ],
            method=[
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='name',
                            value='overrideGlobal'
                        ),
                    ],
                    name='baz'
                ),
            ],
            id='sampleGateway',
            service_interface='org.springframework.integration.gateway.GatewayInterfaceTests.Bar',
            default_payload_expression="'foo'",
            default_request_channel='requestChannelBaz'
        ),
        Channel(
            id='requestChannelFoo'
        ),
        Channel(
            id='requestChannelBar'
        ),
        Channel(
            id='requestChannelBaz'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
