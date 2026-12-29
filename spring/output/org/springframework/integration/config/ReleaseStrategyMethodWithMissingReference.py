from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel


obj = Beans(
    choice=[
        Aggregator(
            id='aggregator',
            ref='adderBean',
            method='add',
            release_strategy='testReleaseStrategy',
            output_channel='replyChannel',
            input_channel='input-channel'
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
            id='ReleaseStrategyBean',
            class_value='org.springframework.integration.config.TestReleaseStrategy'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
