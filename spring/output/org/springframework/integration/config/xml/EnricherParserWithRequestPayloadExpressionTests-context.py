from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Enricher
from spring.models.org.springframework.schema.integration import PropertySubElementType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Channel(
            id='requests'
        ),
        Enricher(
            property=[
                PropertySubElementType(
                    name='name',
                    expression="'Name as SpEL'"
                ),
                PropertySubElementType(
                    name='age',
                    expression='payload.sourceName'
                ),
            ],
            request_channel='requests',
            request_payload_expression='payload.age',
            id='enricher',
            output_channel='output',
            input_channel='input',
            order='99'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
