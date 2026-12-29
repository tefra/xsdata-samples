from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import InnerExpressionType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            id='test',
            choice=[
                InnerExpressionType(
                    key='foo'
                ),
            ],
            expression_attribute="'foo'",
            input_channel='literalExpressionInput'
        ),
        Bean(
            id='expressionSource',
            class_value='org.springframework.integration.expression.ReloadableResourceBundleExpressionSource'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
