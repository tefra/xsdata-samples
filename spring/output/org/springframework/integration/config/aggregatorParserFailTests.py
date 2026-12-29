from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel


obj = Beans(
    choice=[
        Channel(
            id='aggregatorWithExpressionsAndPojoAggregatorInput'
        ),
        Aggregator(
            id='aggregatorWithExpressionsAndPojoAggregator',
            ref='aggregatorBean',
            correlation_strategy_expression="headers['foo']",
            release_strategy='releaseStrategy',
            release_strategy_expression='size() == 2',
            input_channel='aggregatorWithExpressionsAndPojoAggregatorInput'
        ),
        Bean(
            id='aggregatorBean',
            class_value='org.springframework.integration.config.TestAggregatorBean'
        ),
        Bean(
            id='releaseStrategy',
            class_value='org.springframework.integration.config.TestReleaseStrategy'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
