from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            expression_attribute='new org.springframework.integration.expression.ForeignClassloaderTests$Foo()',
            output_channel='bar',
            input_channel='foo'
        ),
        Channel(
            id='bar',
            choice=QueueType(

            )
        ),
        Bean(
            id='integrationEvaluationContext',
            choice=[
                Property(
                    choice=Bean(
                        choice=[
                            ConstructorArg(
                                value_attribute='#{beanFactory.beanClassLoader}'
                            ),
                        ],
                        class_value='org.springframework.expression.spel.support.StandardTypeLocator'
                    ),
                    name='typeLocator'
                ),
            ],
            class_value='org.springframework.integration.config.IntegrationEvaluationContextFactoryBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
