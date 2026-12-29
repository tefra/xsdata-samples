from spring.models.org.springframework.schema.beans import Array
from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Value
from spring.models.org.springframework.schema.integration import InboundChannelAdapter


obj = Beans(
    choice=[
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                Bean(
                    choice=[
                        ConstructorArg(
                            value_attribute='a'
                        ),
                        ConstructorArg(
                            choice=Array(
                                choice=[
                                    Value(
                                        content=[
                                            'b',
                                        ]
                                    ),
                                    Value(
                                        content=[
                                            'c',
                                        ]
                                    ),
                                ]
                            )
                        ),
                    ],
                    class_value='org.springframework.integration.test.mock.MockIntegration',
                    factory_method='mockMessageSource'
                ),
            ],
            id='inboundChannelAdapter',
            channel='results'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd       http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
