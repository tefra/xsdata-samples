from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Router


obj = Beans(
    choice=[
        Channel(
            id='even',
            choice=QueueType(

            )
        ),
        Channel(
            id='odd',
            choice=QueueType(

            )
        ),
        Router(
            expression_attribute="payload.number % 2 == 0 ? 'even' : 'odd'",
            input_channel='simpleInput'
        ),
        Router(
            expression_attribute='@testBean.getChannel(payload % @testBean.number)',
            input_channel='beanResolvingInput'
        ),
        Bean(
            id='testBean',
            choice=[
                ConstructorArg(
                    value_attribute='10'
                ),
            ],
            class_value='org.springframework.integration.router.config.SpelRouterIntegrationTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
