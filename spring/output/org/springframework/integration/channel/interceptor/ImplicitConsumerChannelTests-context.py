from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptor
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import WireTap


obj = Beans(
    choice=[
        WireTap(
            channel='bar'
        ),
        ServiceActivator(
            expression_attribute="'foo'",
            input_channel='bar'
        ),
        ChannelInterceptor(
            any_element=Bean(
                choice=[
                    Property(
                        name='channel',
                        ref_attribute='foo'
                    ),
                ],
                class_value='org.springframework.integration.channel.interceptor.ImplicitConsumerChannelTests$Interceptor1'
            )
        ),
        ChannelInterceptor(
            any_element=Bean(
                choice=[
                    Property(
                        name='channel',
                        ref_attribute='baz'
                    ),
                ],
                class_value='org.springframework.integration.channel.interceptor.ImplicitConsumerChannelTests$Interceptor2'
            )
        ),
        Channel(
            id='foo'
        ),
        Channel(
            id='baz'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
