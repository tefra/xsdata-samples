from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import ChainElementsGroupChain
from spring.models.org.springframework.schema.integration import LoggingChannelAdapterTypeChain


obj = Beans(
    choice=[
        Chain(
            choice=[
                ChainElementsGroupChain(
                    outbound_channel_adapter_or_logging_channel_adapter=LoggingChannelAdapterTypeChain(

                    )
                ),
                LoggingChannelAdapterTypeChain(

                ),
            ],
            input_channel='invalidNestedChain'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
