from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import HandlerAdviceChainType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            id='testAlias',
            expression_attribute="'foo'",
            input_channel='literalExpressionInput'
        ),
        ServiceActivator(
            expression_attribute='@testBean.caps(payload)',
            input_channel='beanAsTargetInput'
        ),
        ServiceActivator(
            expression_attribute='payload.getSimpleClassName(@testBean)',
            input_channel='beanAsArgumentInput'
        ),
        ServiceActivator(
            expression_attribute="payload.concat(@testBean.caps('foo'))",
            input_channel='beanInvocationResultInput'
        ),
        ServiceActivator(
            expression_attribute="@testBean.concat('foo', 'bar')",
            input_channel='multipleLiteralArgsInput'
        ),
        ServiceActivator(
            expression_attribute='@testBean.concat(payload.firstName, payload.lastName)',
            input_channel='multipleArgsFromPayloadInput'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.config.xml.ServiceActivatorParserTests$TestBean'
        ),
        ServiceActivator(
            id='withAdvice',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        Bean(
                            class_value='org.springframework.integration.config.xml.ServiceActivatorParserTests$BarAdvice'
                        ),
                    ]
                ),
            ],
            expression_attribute="'foo'",
            input_channel='advisedInput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
