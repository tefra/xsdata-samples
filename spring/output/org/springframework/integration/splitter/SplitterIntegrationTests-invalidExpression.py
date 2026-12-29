from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='out',
            choice=QueueType(

            )
        ),
        Splitter(
            expression_attribute="'foo,bar'",
            delimiters=',',
            output_channel='out',
            input_channel='in'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
