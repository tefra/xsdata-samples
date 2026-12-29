from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import Router
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import Splitter
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        ServiceActivator(
            id='serviceActivator',
            ref='mock',
            method='test',
            send_timeout='123',
            input_channel='input'
        ),
        Router(
            id='router',
            send_timeout='123',
            expression_attribute="'someChannel'",
            input_channel='routerInput'
        ),
        Filter(
            id='filter',
            expression_attribute="'true'",
            send_timeout='123',
            input_channel='filterInput'
        ),
        Transformer(
            id='transformer',
            expression_attribute="'foo'",
            send_timeout='123',
            input_channel='transformerInput'
        ),
        Splitter(
            id='splitter',
            expression_attribute='payload.values',
            send_timeout='123',
            input_channel='splitterInput'
        ),
        Bean(
            id='mock',
            choice=[
                ConstructorArg(
                    type_value='java.lang.Class',
                    value_attribute='org.springframework.integration.handler.MockHandlerTests$TestInterface'
                ),
            ],
            class_value='org.mockito.Mockito',
            factory_method='mock'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans             https://www.springframework.org/schema/beans/spring-beans.xsd             http://www.springframework.org/schema/integration             https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
