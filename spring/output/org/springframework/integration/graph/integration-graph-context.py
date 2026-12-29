from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import ExpressionOrInnerEndpointDefinitionAware
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import ServiceActivatorType


obj = Beans(
    choice=[
        Chain(
            choice=[
                ExpressionOrInnerEndpointDefinitionAware(
                    expression_attribute='payload'
                ),
                ServiceActivatorType(
                    expression_attribute='payload'
                ),
            ],
            input_channel='chainChannel',
            id='myChain'
        ),
        Chain(
            choice=[
                ExpressionOrInnerEndpointDefinitionAware(
                    expression_attribute='payload'
                ),
                ServiceActivatorType(
                    expression_attribute='payload'
                ),
            ],
            input_channel='polledChannel',
            id='polledChain'
        ),
        Filter(
            id='myFilter',
            expression_attribute='true',
            discard_channel='three',
            input_channel='filterInputChannel'
        ),
        Aggregator(
            id='myAggregator',
            discard_channel='three',
            input_channel='polledChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
