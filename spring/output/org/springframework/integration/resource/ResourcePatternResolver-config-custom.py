from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ResourceInboundChannelAdapter


obj = Beans(
    choice=[
        ResourceInboundChannelAdapter(
            poller=BasePollerType(
                fixed_rate='1000'
            ),
            id='resourceAdapterDefault',
            channel='resultChannel',
            pattern='/**/*',
            pattern_resolver='customResolver',
            auto_startup=False
        ),
        Bean(
            id='customResolver',
            class_value='org.springframework.core.io.support.PathMatchingResourcePatternResolver'
        ),
        Channel(
            id='resultChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
