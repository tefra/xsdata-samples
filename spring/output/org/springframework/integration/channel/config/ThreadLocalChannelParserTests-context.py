from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Entry
from spring.models.org.springframework.schema.beans import Map
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.beans import Ref
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptorsType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            choice=[
                Property(
                    choice=Map(
                        entry=[
                            Entry(
                                key_attribute='thread',
                                value_attribute='org.springframework.context.support.SimpleThreadScope'
                            ),
                        ]
                    ),
                    name='scopes'
                ),
            ],
            class_value='org.springframework.beans.factory.config.CustomScopeConfigurer'
        ),
        Channel(
            id='simpleChannel',
            scope='thread',
            choice=QueueType(

            )
        ),
        Channel(
            id='channelWithInterceptor',
            scope='thread',
            choice=QueueType(

            ),
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    Ref(
                        bean='interceptor'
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
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/aop https://www.springframework.org/schema/aop/spring-aop.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
