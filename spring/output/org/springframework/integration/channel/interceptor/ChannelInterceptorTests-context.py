from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptorsType


obj = Beans(
    choice=[
        Channel(
            id='input',
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    Bean(
                        class_value='org.springframework.integration.channel.interceptor.ChannelInterceptorTests$PreSendReturnsMessageInterceptor',
                        other_attributes={
                            '{http://www.springframework.org/schema/p}foo': 'foo',
                        }
                    ),
                ]
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
