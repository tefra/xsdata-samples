from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import MapToObjectTransformer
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
        MapToObjectTransformer(
            ref='person',
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='person',
            class_value='org.springframework.integration.config.xml.MapToObjectTransformerParserTests$Person'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
