from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InnerExpressionType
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
            expression=InnerExpressionType(
                key='router.oddeven',
                source='testExpressionSource'
            ),
            input_channel='input'
        ),
        Bean(
            id='testExpressionSource',
            choice=[
                Property(
                    name='basename',
                    value_attribute='org/springframework/integration/router/config/expressions'
                ),
            ],
            class_value='org.springframework.integration.expression.ReloadableResourceBundleExpressionSource'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
