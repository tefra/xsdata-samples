from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ObjectToMapTransformer
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='directInput'
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='1'
            )
        ),
        ObjectToMapTransformer(
            output_channel='output',
            input_channel='directInput'
        ),
        Channel(
            id='nestedInput'
        ),
        Channel(
            id='nestedOutput',
            choice=QueueType(
                capacity='1'
            )
        ),
        ObjectToMapTransformer(
            flatten='false',
            output_channel='nestedOutput',
            input_channel='nestedInput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
