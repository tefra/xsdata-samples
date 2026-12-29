from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import LoggingChannelAdapter
from spring.models.org.springframework.schema.integration import LoggingLevel
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        ServiceActivator(
            expression_attribute="'nextA'",
            output_channel='nextA',
            input_channel='input'
        ),
        ServiceActivator(
            expression_attribute="'nextB'",
            output_channel='nextB',
            input_channel='nextA'
        ),
        ServiceActivator(
            expression_attribute="'nextC'",
            output_channel='nextC',
            input_channel='nextB'
        ),
        LoggingChannelAdapter(
            id='nextC',
            level=LoggingLevel.DEBUG,
            log_full_message='true'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
