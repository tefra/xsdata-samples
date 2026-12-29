from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='zzz',
                    name='other'
                ),
            ],
            ref='testBean',
            method='enrich',
            input_channel='input'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.config.xml.HeaderEnricherMethodInvokingTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
