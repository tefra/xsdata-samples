from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptorsType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='requestChannel'
        ),
        Channel(
            id='replyChannel',
            choice=QueueType(
                capacity='100'
            ),
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    ChannelInterceptorsType.Ref(
                        bean='interceptor'
                    ),
                ]
            )
        ),
        ServiceActivator(
            ref='handler',
            output_channel='replyChannel',
            input_channel='requestChannel'
        ),
        Bean(
            id='proxy',
            choice=[
                ConstructorArg(
                    value_attribute='org.springframework.integration.gateway.TestService'
                ),
                Property(
                    name='defaultRequestChannel',
                    ref_attribute='requestChannel'
                ),
                Property(
                    name='defaultReplyChannel',
                    ref_attribute='replyChannel'
                ),
                Property(
                    name='defaultRequestTimeout',
                    value_attribute='10000'
                ),
                Property(
                    name='defaultReplyTimeout',
                    value_attribute='10000'
                ),
            ],
            class_value='org.springframework.integration.gateway.GatewayProxyFactoryBean'
        ),
        Bean(
            id='handler',
            class_value='org.springframework.integration.gateway.TestHandler'
        ),
        Bean(
            id='interceptor',
            class_value='org.springframework.integration.gateway.TestChannelInterceptor'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
