from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import MappingTypeChannelType
from spring.models.org.springframework.schema.integration import PayloadTypeRouter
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
            id='channel3',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='channel4',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='routingChannel'
        ),
        PayloadTypeRouter(
            id='router',
            mapping=[
                MappingTypeChannelType(
                    type_value='java.lang.String',
                    channel='channel1'
                ),
                MappingTypeChannelType(
                    type_value='java.lang.Integer',
                    channel='channel2'
                ),
                MappingTypeChannelType(
                    type_value='java.lang.Number[]',
                    channel='channel3'
                ),
                MappingTypeChannelType(
                    type_value='java.lang.Long[]',
                    channel='channel4'
                ),
            ],
            input_channel='routingChannel'
        ),
        Gateway(
            id='testService',
            service_interface='org.springframework.integration.router.config.PayloadTypeRouterParserTests$TestService',
            default_request_channel='routingChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
