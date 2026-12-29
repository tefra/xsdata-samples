from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import SelectorChain
from spring.models.org.springframework.schema.integration import SelectorType


obj = Beans(
    choice=[
        SelectorChain(
            selector_or_selector_chain=[
                SelectorType(
                    ref='someBean',
                    method='accept'
                ),
            ],
            id='selector'
        ),
        Bean(
            id='someBean',
            class_value='org.springframework.integration.config.xml.MethodInvokingSelectorParserTests$TestFilter'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
