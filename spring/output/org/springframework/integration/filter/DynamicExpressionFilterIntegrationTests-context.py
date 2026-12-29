from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import InnerExpressionType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='positives',
            choice=QueueType(

            )
        ),
        Channel(
            id='negatives',
            choice=QueueType(

            )
        ),
        Filter(
            poller_or_expression_or_other_element=[
                InnerExpressionType(
                    key='filter.positive',
                    source='testExpressionSource'
                ),
            ],
            discard_channel='negatives',
            output_channel='positives',
            input_channel='input'
        ),
        Bean(
            id='testExpressionSource',
            choice=[
                Property(
                    name='basename',
                    value_attribute='org/springframework/integration/filter/expressions'
                ),
            ],
            class_value='org.springframework.integration.expression.ReloadableResourceBundleExpressionSource'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
