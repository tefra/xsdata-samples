from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='1'
            )
        ),
        Splitter(
            id='splitter',
            output_channel='aggregatorChannel',
            input_channel='input'
        ),
        Aggregator(
            id='aggregator',
            input_channel='aggregatorChannel',
            auto_startup=True
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
