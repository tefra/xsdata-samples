from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptor
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import WireTap


obj = Beans(
    choice=[
        Channel(
            id='inputA'
        ),
        ChannelInterceptor(
            any_element=WireTap(
                channel='wiretap1'
            ),
            id='globalChannelInterceptor'
        ),
        Channel(
            id='wiretap1',
            choice=QueueType(

            )
        ),
        ChannelInterceptor(
            any_element=WireTap(
                channel='wiretap'
            ),
            id='globalChannelInterceptor'
        ),
        Channel(
            id='wiretap',
            choice=QueueType(

            )
        ),
        Bridge(
            output_channel='nullChannel',
            input_channel='inputA'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
