from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptorsType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import WireTapType


obj = Beans(
    choice=[
        Channel(
            id='in',
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    WireTapType(
                        channel='out'
                    ),
                ]
            ),
            fixed_subscriber=True
        ),
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
