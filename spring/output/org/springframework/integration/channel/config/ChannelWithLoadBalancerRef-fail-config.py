from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import DispatcherType
from spring.models.org.springframework.schema.integration import LoadBalancerEnumeration


obj = Beans(
    choice=[
        Channel(
            id='myChannel',
            choice=DispatcherType(
                load_balancer_ref='lb2',
                load_balancer=LoadBalancerEnumeration.ROUND_ROBIN
            )
        ),
        Bean(
            id='lb',
            class_value='org.springframework.integration.channel.config.DispatchingChannelParserTests.SampleLoadBalancingStrategy'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd                 http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
