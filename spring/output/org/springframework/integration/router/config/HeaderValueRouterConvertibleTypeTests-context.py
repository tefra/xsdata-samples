from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HeaderValueRouter
from spring.models.org.springframework.schema.integration import MappingValueChannelType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='trueChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='falseChannel',
            choice=QueueType(

            )
        ),
        HeaderValueRouter(
            header_name='testHeader',
            mapping=[
                MappingValueChannelType(
                    value='true',
                    channel='trueChannel'
                ),
                MappingValueChannelType(
                    value='false',
                    channel='falseChannel'
                ),
            ],
            input_channel='inputChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
