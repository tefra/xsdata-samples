from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            ref='mock',
            method='test',
            input_channel='input'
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
