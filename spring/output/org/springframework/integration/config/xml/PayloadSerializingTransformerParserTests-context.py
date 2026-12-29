from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PayloadSerializingTransformer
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
            id='customSerializerInput'
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='1'
            )
        ),
        PayloadSerializingTransformer(
            output_channel='output',
            input_channel='directInput'
        ),
        PayloadSerializingTransformer(
            poller=[
                Poller(
                    fixed_delay='10000'
                ),
            ],
            output_channel='output',
            input_channel='queueInput'
        ),
        PayloadSerializingTransformer(
            serializer='customSerializer',
            output_channel='output',
            input_channel='customSerializerInput'
        ),
        Bean(
            id='customSerializer',
            class_value='org.springframework.integration.config.xml.PayloadSerializingTransformerParserTests$TestSerializer'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
