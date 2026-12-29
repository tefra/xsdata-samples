from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Transformer(
            expression_attribute='payload.toUpperCase()',
            output_channel='outputChannel',
            input_channel='inputChannel'
        ),
        Channel(
            id='outputChannel'
        ),
        Transformer(
            expression_attribute='payload.toUpperCase()',
            output_channel='outputChannel2',
            input_channel='inputChannel2'
        ),
        Channel(
            id='outputChannel2',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
