from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Transformer(
            id='transformer',
            choice=[
                Bean(
                    class_value='org.springframework.integration.channel.config.TestTransformer'
                ),
            ],
            output_channel='output',
            input_channel='input'
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
