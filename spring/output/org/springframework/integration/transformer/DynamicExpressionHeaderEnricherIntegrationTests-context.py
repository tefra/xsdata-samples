from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import InnerExpressionType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    other_element_or_expression=InnerExpressionType(
                        key='test.header'
                    ),
                    name='testHeader'
                ),
            ],
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='expressionSource',
            choice=[
                Property(
                    name='basename',
                    value_attribute='org/springframework/integration/transformer/expressions'
                ),
            ],
            class_value='org.springframework.integration.expression.ReloadableResourceBundleExpressionSource'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
