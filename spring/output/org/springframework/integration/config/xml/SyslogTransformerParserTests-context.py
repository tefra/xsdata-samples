from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import SpecializedTransformerType
from spring.models.org.springframework.schema.integration import SyslogToMapTransformer


obj = Beans(
    choice=[
        SyslogToMapTransformer(
            id='toMap',
            output_channel='out',
            input_channel='toMapChannel'
        ),
        SyslogToMapTransformer(
            poller=Poller(
                fixed_delay='50000'
            ),
            id='withPollerContextLoads',
            output_channel='nullChannel',
            input_channel='nullChannel'
        ),
        Chain(
            choice=[
                SpecializedTransformerType(

                ),
            ],
            output_channel='out',
            input_channel='toMapChannel'
        ),
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
