from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            id='test',
            choice=[
                Bean(
                    id='testBean',
                    class_value='org.springframework.integration.config.xml.ServiceActivatorParserTests$TestBean'
                ),
            ],
            expression_attribute="'foo'",
            input_channel='literalExpressionInput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
