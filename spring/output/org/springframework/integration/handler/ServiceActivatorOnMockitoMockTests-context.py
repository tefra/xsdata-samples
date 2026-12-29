from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import FilterType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivatorType


obj = Beans(
    choice=[
        Channel(
            id='in'
        ),
        Chain(
            choice=[
                FilterType(
                    expression_attribute="payload == 'singleAnnotatedMethodOnClass'",
                    throw_exception_on_rejection=True
                ),
                ServiceActivatorType(
                    ref='singleAnnotatedMethodOnClass'
                ),
            ],
            output_channel='out',
            input_channel='in'
        ),
        Bean(
            id='singleAnnotatedMethodOnClass',
            choice=[
                ConstructorArg(
                    type_value='java.lang.Class',
                    value_attribute='org.springframework.integration.handler.ServiceActivatorOnMockitoMockTests.SingleAnnotatedMethodOnClass'
                ),
            ],
            class_value='org.mockito.Mockito',
            factory_method='mock'
        ),
        Chain(
            choice=[
                FilterType(
                    expression_attribute="payload == 'SingleMethodOnClass'",
                    throw_exception_on_rejection=True
                ),
                ServiceActivatorType(
                    ref='singleMethodOnClass'
                ),
            ],
            output_channel='out',
            input_channel='in'
        ),
        Bean(
            id='singleMethodOnClass',
            choice=[
                ConstructorArg(
                    type_value='java.lang.Class',
                    value_attribute='org.springframework.integration.handler.ServiceActivatorOnMockitoMockTests.SingleMethodOnClass'
                ),
            ],
            class_value='org.mockito.Mockito',
            factory_method='mock'
        ),
        Chain(
            choice=[
                FilterType(
                    expression_attribute="payload == 'SingleMethodAcceptingHeaderOnClass'",
                    throw_exception_on_rejection=True
                ),
                ServiceActivatorType(
                    ref='singleMethodAcceptingHeaderOnClass'
                ),
            ],
            output_channel='out',
            input_channel='in'
        ),
        Bean(
            id='singleMethodAcceptingHeaderOnClass',
            choice=[
                ConstructorArg(
                    type_value='java.lang.Class',
                    value_attribute='org.springframework.integration.handler.ServiceActivatorOnMockitoMockTests.SingleMethodAcceptingHeaderOnClass'
                ),
            ],
            class_value='org.mockito.Mockito',
            factory_method='mock'
        ),
        Channel(
            id='out',
            choice=QueueType(
                capacity='10'
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
