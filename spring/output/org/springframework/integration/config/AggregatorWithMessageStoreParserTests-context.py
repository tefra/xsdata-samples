from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ControlBus
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(
                capacity='5'
            )
        ),
        Channel(
            id='input'
        ),
        Aggregator(
            id='aggregator',
            ref='aggregatorBean',
            message_store='messageStore',
            send_partial_result_on_expiry='true',
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='messageStore',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
        Bean(
            id='aggregatorBean',
            class_value='org.springframework.integration.config.TestAggregatorBean'
        ),
        ControlBus(
            output_channel='nullChannel',
            input_channel='controlBusChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
