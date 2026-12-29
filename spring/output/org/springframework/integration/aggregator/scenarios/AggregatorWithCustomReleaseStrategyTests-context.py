from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Bean(
            id='executor',
            class_value='java.util.concurrent.Executors',
            destroy_method='shutdown',
            factory_method='newCachedThreadPool'
        ),
        Splitter(
            output_channel='aggregationChannelFromSplitter',
            input_channel='in'
        ),
        Aggregator(
            release_strategy_expression='size() == 2',
            expire_groups_upon_completion=True,
            output_channel='resultChannel',
            input_channel='aggregationChannelFromSplitter'
        ),
        Aggregator(
            correlation_strategy_expression='headers.correlation',
            release_strategy_expression='size() == 2',
            expire_groups_upon_completion=True,
            output_channel='resultChannel',
            input_channel='aggregationChannelCustomCorrelation'
        ),
        Channel(
            id='resultChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
