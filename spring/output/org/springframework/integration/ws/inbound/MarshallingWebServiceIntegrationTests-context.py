from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AnnotationConfig
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        AnnotationConfig(

        ),
        Bean(
            class_value='org.springframework.integration.ws.inbound.MarshallingWebServiceInboundGateway',
            other_attributes={
                '{http://www.springframework.org/schema/p}requestChannel-ref': 'requests',
                '{http://www.springframework.org/schema/p}marshaller-ref': 'marshaller',
                '{http://www.springframework.org/schema/p}unmarshaller-ref': 'marshaller',
            }
        ),
        Bean(
            id='marshaller',
            class_value='org.springframework.integration.ws.inbound.MarshallingWebServiceIntegrationTests$StubMarshaller'
        ),
        Channel(
            id='requests'
        ),
        ServiceActivator(
            ref='endpointStub',
            input_channel='requests'
        ),
        Bean(
            id='endpointStub',
            class_value='org.springframework.integration.ws.inbound.MarshallingWebServiceIntegrationTests$StubEndpoint'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd    http://www.springframework.org/schema/integration/ws    https://www.springframework.org/schema/integration/spring-integration-ws.xsd',
    }
)
