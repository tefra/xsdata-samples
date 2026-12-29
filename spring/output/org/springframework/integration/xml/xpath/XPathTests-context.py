from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import MappingValueChannelType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import RecipientListRouter
from spring.models.org.springframework.schema.integration import RecipientSelectorExpressionChannelType
from spring.models.org.springframework.schema.integration import Router
from spring.models.org.springframework.schema.integration import Splitter
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Channel(
            id='channelA',
            choice=QueueType(

            )
        ),
        Channel(
            id='channelB',
            choice=QueueType(

            )
        ),
        Channel(
            id='channelZ',
            choice=QueueType(

            )
        ),
        Transformer(
            expression_attribute='#xpath(payload, headers.xpath, @testNodeMapper)',
            output_channel='channelA',
            input_channel='xpathTransformerInput'
        ),
        Filter(
            expression_attribute="#xpath(payload, '/name', 'boolean')",
            discard_channel='channelZ',
            output_channel='channelA',
            input_channel='xpathFilterInput'
        ),
        Splitter(
            expression_attribute="#xpath(payload, '//book', 'document_list')",
            output_channel='channelA',
            input_channel='xpathSplitterInput'
        ),
        Router(
            default_output_channel='channelZ',
            resolution_required=False,
            expression_attribute="#xpath(payload, '/name')",
            mapping=[
                MappingValueChannelType(
                    value='A',
                    channel='channelA'
                ),
                MappingValueChannelType(
                    value='B',
                    channel='channelB'
                ),
            ],
            input_channel='xpathRouterInput'
        ),
        Bean(
            id='testNodeMapper',
            class_value='org.springframework.integration.xml.xpath.XPathTests$TestNodeMapper'
        ),
        RecipientListRouter(
            recipient=[
                RecipientSelectorExpressionChannelType(
                    selector_expression="#xpath(payload, '/passenger/age/text() <= 2', 'boolean')",
                    channel='channelA'
                ),
                RecipientSelectorExpressionChannelType(
                    selector_expression="#xpath(payload, '/passenger/age/text() > 12', 'boolean')",
                    channel='channelB'
                ),
            ],
            input_channel='xpathRecipientsInput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
