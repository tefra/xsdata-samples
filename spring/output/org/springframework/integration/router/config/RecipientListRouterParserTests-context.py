from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import RecipientListRouter
from spring.models.org.springframework.schema.integration import RecipientSelectorExpressionChannelType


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
            id='routingChannelA'
        ),
        Channel(
            id='routingChannelB'
        ),
        Channel(
            id='routingChannelC'
        ),
        RecipientListRouter(
            id='simpleRouter',
            recipient=[
                RecipientSelectorExpressionChannelType(
                    channel='channel1'
                ),
                RecipientSelectorExpressionChannelType(
                    channel='channel2'
                ),
            ],
            input_channel='routingChannelA'
        ),
        RecipientListRouter(
            id='customRouter',
            send_timeout='1234',
            ignore_send_failures=True,
            apply_sequence=True,
            recipient=[
                RecipientSelectorExpressionChannelType(
                    channel='channel1'
                ),
                RecipientSelectorExpressionChannelType(
                    channel='channel2'
                ),
            ],
            input_channel='routingChannelB'
        ),
        RecipientListRouter(
            id='simpleDynamicRouter',
            recipient=[
                RecipientSelectorExpressionChannelType(
                    selector_expression='true',
                    channel='channel1'
                ),
                RecipientSelectorExpressionChannelType(
                    selector_expression='false',
                    channel='channel2'
                ),
                RecipientSelectorExpressionChannelType(
                    selector_expression='@testBean.accept(payload)',
                    channel='channel3'
                ),
            ],
            input_channel='simpleDynamicInput'
        ),
        RecipientListRouter(
            id='noSelectorMatchRouter',
            default_output_channel='channel1',
            recipient=[
                RecipientSelectorExpressionChannelType(
                    selector_expression='false',
                    channel='channel2'
                ),
            ],
            input_channel='noSelectorMatchInput'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.router.config.RecipientListRouterParserTests.TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
