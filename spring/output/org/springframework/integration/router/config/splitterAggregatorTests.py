from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='numbers'
        ),
        Channel(
            id='splits'
        ),
        Channel(
            id='results',
            choice=QueueType(
                capacity='10'
            )
        ),
        Splitter(
            ref='splitter',
            method='split',
            output_channel='splits',
            input_channel='numbers'
        ),
        Aggregator(
            ref='aggregator',
            method='sum',
            output_channel='results',
            input_channel='splits'
        ),
        Bean(
            id='splitter',
            class_value='org.springframework.integration.router.config.NumberSplitter'
        ),
        Bean(
            id='aggregator',
            class_value='org.springframework.integration.router.config.NumberAdder'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
