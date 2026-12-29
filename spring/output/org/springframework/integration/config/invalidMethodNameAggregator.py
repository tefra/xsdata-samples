from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Channel


obj = Beans(
    choice=[
        Channel(
            id='inputChannel'
        ),
        Channel(
            id='replyChannel'
        ),
        Aggregator(
            id='aggregatorWithReferenceAndMethod',
            ref='adderBean',
            method='substract',
            output_channel='replyChannel',
            input_channel='inputChannel'
        ),
        Bean(
            id='adderBean',
            class_value='org.springframework.integration.config.Adder'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
