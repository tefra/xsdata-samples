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
                    expression='payload.sourceName'
                ),
                PropertySubElementType(
                    name='age',
                    value='42'
                ),
            ],
            request_channel='requests',
            request_timeout='1234',
            reply_timeout='9876',
            requires_reply=False,
            should_clone_payload=True,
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
