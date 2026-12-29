from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='foo'
        ),
        ServiceActivator(
            id='fooService',
            expression_attribute="'foo'",
            output_channel='nullChannel',
            input_channel='foo'
        ),
        ServiceActivator(
            id='fooServiceExplicit',
            expression_attribute="'foo'",
            output_channel='nullChannel',
            input_channel='foo',
            auto_startup=True
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans                   https://www.springframework.org/schema/beans/spring-beans.xsd                   http://www.springframework.org/schema/integration                   https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
