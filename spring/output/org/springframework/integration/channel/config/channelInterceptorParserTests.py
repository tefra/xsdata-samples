from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptorsType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='channelWithInterceptorRef',
            choice=QueueType(
                capacity='5'
            ),
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    ChannelInterceptorsType.Ref(
                        bean='interceptor'
                    ),
                ]
            )
        ),
        Channel(
            id='channelWithInterceptorInnerBean',
            choice=QueueType(
                capacity='5'
            ),
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    Bean(
                        class_value='org.springframework.integration.channel.config.ChannelParserTests$TestInterceptor'
                    ),
                ]
            )
        ),
        Bean(
            id='interceptor',
            class_value='org.springframework.integration.config.TestChannelInterceptor'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
