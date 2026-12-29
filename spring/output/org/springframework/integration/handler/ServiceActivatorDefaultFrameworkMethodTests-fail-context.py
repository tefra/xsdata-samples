from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        ServiceActivator(
            id='optimizedRefReplyingHandlerTestService1',
            ref='testReplyingMessageHandler',
            input_channel='optimizedRefReplyingHandlerTestInputChannel'
        ),
        ServiceActivator(
            id='optimizedRefReplyingHandlerTestService2',
            ref='testReplyingMessageHandler',
            input_channel='optimizedRefReplyingHandlerTestInputChannel'
        ),
        Bean(
            id='testReplyingMessageHandler',
            class_value='org.springframework.integration.handler.ServiceActivatorDefaultFrameworkMethodTests$TestReplyingMessageHandler'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
