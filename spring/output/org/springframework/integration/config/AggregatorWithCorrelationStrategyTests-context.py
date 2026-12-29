from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='correlationStrategy',
            class_value='org.springframework.integration.config.AggregatorWithCorrelationStrategyTests$FirstLetterCorrelationStrategy'
        ),
        Bean(
            id='pojoCorrelationStrategy',
            class_value='org.springframework.integration.config.AggregatorWithCorrelationStrategyTests$PojoCorrelationStrategy'
        ),
        Bean(
            id='releaseStrategy',
            choice=[
                ConstructorArg(
                    value_attribute='3'
                ),
            ],
            class_value='org.springframework.integration.config.AggregatorWithCorrelationStrategyTests$MessageCountReleaseStrategy'
        ),
        Bean(
            name='aggregator',
            class_value='org.springframework.integration.config.AggregatorWithCorrelationStrategyTests$SimpleAggregator'
        ),
        Channel(
            id='inputChannel'
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(
                capacity='10'
            )
        ),
        Channel(
            id='pojoInputChannel'
        ),
        Channel(
            id='pojoOutputChannel',
            choice=QueueType(
                capacity='10'
            )
        ),
        Aggregator(
            ref='aggregator',
            correlation_strategy='correlationStrategy',
            release_strategy='releaseStrategy',
            output_channel='outputChannel',
            input_channel='inputChannel'
        ),
        Aggregator(
            ref='aggregator',
            correlation_strategy='pojoCorrelationStrategy',
            correlation_strategy_method='correlate',
            release_strategy='releaseStrategy',
            output_channel='pojoOutputChannel',
            input_channel='pojoInputChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
