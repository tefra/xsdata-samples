from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import ServiceActivatorType


obj = Beans(
    choice=[
        Bean(
            id='abstractParent',
            choice=[
                Property(
                    choice=Chain(
                        choice=[
                            ServiceActivatorType(
                                ref='service'
                            ),
                        ]
                    ),
                    name='chain'
                ),
            ],
            class_value='org.springframework.integration.config.xml.NestedChainParserTests$ParentTestBean',
            abstract=True
        ),
        Bean(
            id='concreteParent1',
            parent='abstractParent'
        ),
        Bean(
            id='concreteParent2',
            parent='abstractParent'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.config.xml.NestedChainParserTests$ChildTestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
