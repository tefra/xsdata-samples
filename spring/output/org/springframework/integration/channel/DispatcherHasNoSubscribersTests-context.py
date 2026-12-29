from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel


obj = Beans(
    choice=[
        Channel(
            id='subscribedChannel'
        ),
        Bridge(
            output_channel='noSubscribersChannel',
            input_channel='subscribedChannel'
        ),
        Channel(
            id='noSubscribersChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
