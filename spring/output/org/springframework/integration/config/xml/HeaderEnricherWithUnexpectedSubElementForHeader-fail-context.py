from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Ref
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    other_element_or_expression=Ref(
                        bean='testBean'
                    ),
                    name='testHeader'
                ),
            ]
        ),
        Bean(
            id='testBean',
            choice=[
                ConstructorArg(
                    value_attribute='testBean'
                ),
            ],
            class_value='org.springframework.integration.config.xml.HeaderEnricherTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
