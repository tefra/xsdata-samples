from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import HeaderValueRouter
from spring.models.org.springframework.schema.integration import MappingValueChannelType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='channel1',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel2',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='routingChannelA'
        ),
        HeaderValueRouter(
            header_name='testHeader',
            input_channel='routingChannelA'
        ),
        Channel(
            id='routingChannelB'
        ),
        HeaderValueRouter(
            header_name='testHeader',
            mapping=[
                MappingValueChannelType(
                    value='1',
                    channel='channel1'
                ),
                MappingValueChannelType(
                    value='2',
                    channel='channel2'
                ),
            ],
            input_channel='routingChannelB'
        ),
        Gateway(
            id='testServiceA',
            service_interface='org.springframework.integration.router.config.HeaderValueRouterParserTests$TestServiceA',
            default_request_channel='routingChannelA'
        ),
        Gateway(
            id='testServiceB',
            service_interface='org.springframework.integration.router.config.HeaderValueRouterParserTests$TestServiceB',
            default_request_channel='routingChannelB'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
