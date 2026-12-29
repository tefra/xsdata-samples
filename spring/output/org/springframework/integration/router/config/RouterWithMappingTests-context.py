from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import MappingValueChannelType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Router


obj = Beans(
    choice=[
        Channel(
            id='fooChannelForExpression',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='barChannelForExpression',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='defaultChannelForExpression',
            choice=QueueType(
                capacity='1'
            )
        ),
        Router(
            id='spelRouter',
            default_output_channel='defaultChannelForExpression',
            resolution_required=False,
            expression_attribute='payload.name',
            mapping=[
                MappingValueChannelType(
                    value='foo',
                    channel='fooChannelForExpression'
                ),
                MappingValueChannelType(
                    value='bar',
                    channel='barChannelForExpression'
                ),
            ],
            input_channel='expressionRouter'
        ),
        Channel(
            id='fooChannelForPojo',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='barChannelForPojo',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='defaultChannelForPojo',
            choice=QueueType(
                capacity='1'
            )
        ),
        Router(
            id='pojoRouterEndpoint',
            default_output_channel='defaultChannelForPojo',
            resolution_required=False,
            ref='testBean',
            mapping=[
                MappingValueChannelType(
                    value='foo',
                    channel='fooChannelForPojo'
                ),
                MappingValueChannelType(
                    value='bar',
                    channel='barChannelForPojo'
                ),
            ],
            input_channel='pojoRouter'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.router.config.RouterWithMappingTests$TestRouter'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
