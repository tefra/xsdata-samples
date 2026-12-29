from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='pojoOutput',
            choice=QueueType(

            )
        ),
        Channel(
            id='defaultOutput',
            choice=QueueType(

            )
        ),
        Splitter(
            output_channel='pojoAggregator',
            input_channel='pojoInput'
        ),
        Aggregator(
            method='aggregate',
            poller_or_other_element=[
                Bean(
                    class_value='org.springframework.integration.aggregator.integration.MethodInvokingAggregatorReturningMessageTests$TestAggregator'
                ),
            ],
            output_channel='pojoOutput',
            input_channel='pojoAggregator'
        ),
        Splitter(
            output_channel='defaultAggregator',
            input_channel='defaultInput'
        ),
        Aggregator(
            output_channel='defaultOutput',
            input_channel='defaultAggregator'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
