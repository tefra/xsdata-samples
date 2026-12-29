from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AggregatorType
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Router
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import Splitter
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Channel(
            id='input'
        ),
        ServiceActivator(
            id='sa',
            method='printWithPrefix',
            choice=[
                Bean(
                    class_value='org.springframework.integration.config.xml.PNamespaceTests$TestBean',
                    other_attributes={
                        '{http://www.springframework.org/schema/p}fname': 'paris',
                        '{http://www.springframework.org/schema/p}lname': 'hilton',
                    }
                ),
            ],
            input_channel='input'
        ),
        Splitter(
            id='sp',
            method='printWithPrefix',
            choice=[
                Bean(
                    class_value='org.springframework.integration.config.xml.PNamespaceTests$TestBean',
                    other_attributes={
                        '{http://www.springframework.org/schema/p}fname': 'paris',
                        '{http://www.springframework.org/schema/p}lname': 'hilton',
                    }
                ),
            ],
            input_channel='input'
        ),
        Transformer(
            id='tr',
            method='printWithPrefix',
            choice=[
                Bean(
                    class_value='org.springframework.integration.config.xml.PNamespaceTests$TestBean',
                    other_attributes={
                        '{http://www.springframework.org/schema/p}fname': 'paris',
                        '{http://www.springframework.org/schema/p}lname': 'hilton',
                    }
                ),
            ],
            input_channel='input'
        ),
        Router(
            id='rt',
            method='printWithPrefix',
            other_element=Bean(
                class_value='org.springframework.integration.config.xml.PNamespaceTests$TestBean',
                other_attributes={
                    '{http://www.springframework.org/schema/p}fname': 'paris',
                    '{http://www.springframework.org/schema/p}lname': 'hilton',
                }
            ),
            input_channel='input'
        ),
        Chain(
            choice=[
                AggregatorType(
                    poller_or_other_element=[
                        Bean(
                            class_value='org.springframework.integration.config.xml.PNamespaceTests.SampleAggregator',
                            other_attributes={
                                '{http://www.springframework.org/schema/p}name': 'Bill',
                            }
                        ),
                    ]
                ),
            ],
            input_channel='input',
            id='sampleChain'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
