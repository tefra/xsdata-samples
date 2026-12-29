from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Router


obj = Beans(
    choice=[
        Router(
            default_output_channel='discard-channel',
            ref='errorRouter',
            input_channel='input-channel'
        ),
        Channel(
            id='discard-channel'
        ),
        Bean(
            id='errorRouter',
            class_value='org.springframework.integration.router.config.RfbFixRouter'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
