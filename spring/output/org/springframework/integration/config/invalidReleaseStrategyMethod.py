from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel


obj = Beans(
    choice=[
        Aggregator(
            id='aggregatorWithPojoReleaseStrategy',
            ref='adderBean',
            method='add',
            release_strategy='releaseStrategy',
            release_strategy_method='invalidMethodName',
            output_channel='replyChannel',
            input_channel='inputChannel'
        ),
        Channel(
            id='inputChannel'
        ),
        Channel(
            id='replyChannel'
        ),
        Bean(
            id='adderBean',
            class_value='org.springframework.integration.config.Adder'
        ),
        Bean(
            id='releaseStrategy',
            class_value='org.springframework.integration.config.TestReleaseStrategy'
        ),
        Bean(
            id='pojoReleaseStrategy',
            choice=[
                ConstructorArg(
                    value_attribute='10'
                ),
            ],
            class_value='org.springframework.integration.config.MaxValueReleaseStrategy'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
