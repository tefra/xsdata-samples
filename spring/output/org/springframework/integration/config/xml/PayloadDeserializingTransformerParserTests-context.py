from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PayloadDeserializingTransformer
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='directInput'
        ),
        Channel(
            id='queueInput',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='customDeserializerInput'
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='1'
            )
        ),
        PayloadDeserializingTransformer(
            allow_list='*',
            id='direct',
            output_channel='output',
            input_channel='directInput'
        ),
        PayloadDeserializingTransformer(
            poller=[
                Poller(
                    fixed_delay='10000'
                ),
            ],
            allow_list='org.springframework.integration.config.xml.*',
            output_channel='output',
            input_channel='queueInput'
        ),
        PayloadDeserializingTransformer(
            deserializer='customDeserializer',
            output_channel='output',
            input_channel='customDeserializerInput'
        ),
        Bean(
            id='customDeserializer',
            class_value='org.springframework.integration.config.xml.PayloadDeserializingTransformerParserTests$TestDeserializer'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
