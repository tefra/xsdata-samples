from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import EnricherType
from spring.models.org.springframework.schema.integration import PropertySubElementType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='inputChannel'
        ),
        Channel(
            id='requestChannel'
        ),
        Channel(
            id='replyChannel'
        ),
        Channel(
            id='errChannel'
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(

            )
        ),
        Chain(
            choice=[
                EnricherType(
                    property=[
                        PropertySubElementType(
                            name='name',
                            expression="'Mr. ' + payload.name"
                        ),
                    ],
                    request_channel='requestChannel',
                    reply_channel='replyChannel',
                    error_channel='errChannel',
                    id='enricher'
                ),
            ],
            output_channel='outputChannel',
            input_channel='inputChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
