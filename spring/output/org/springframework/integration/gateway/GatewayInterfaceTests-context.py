from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import DelayerType
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import HeaderEnricherType
from spring.models.org.springframework.schema.integration import HeaderSubElementType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='errorChannel',
            choice=QueueType(

            )
        ),
        Gateway(
            default_header=[
                HeaderSubElementType(
                    name='name',
                    expression='method.name'
                ),
                HeaderSubElementType(
                    name='string',
                    expression='method.toString()'
                ),
                HeaderSubElementType(
                    name='object',
                    expression='method'
                ),
            ],
            method=[
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='name',
                            value='overrideGlobal'
                        ),
                    ],
                    name='baz'
                ),
            ],
            id='sampleGateway',
            service_interface='org.springframework.integration.gateway.GatewayInterfaceTests$Bar',
            default_request_channel='requestChannelBaz',
            error_channel='errorChannel'
        ),
        Chain(
            choice=[
                HeaderEnricherType(
                    choice=[
                        HeaderEnricherType.ErrorChannel(
                            ref='errorChannel',
                            overwrite=True
                        ),
                    ]
                ),
                DelayerType(
                    default_delay='1000',
                    id='delayer'
                ),
            ],
            input_channel='lateReplyChannel'
        ),
        Channel(
            id='requestChannelFoo'
        ),
        Channel(
            id='requestChannelBar'
        ),
        Channel(
            id='requestChannelBaz'
        ),
        Gateway(
            id='customMappedGateway',
            service_interface='org.springframework.integration.gateway.GatewayInterfaceTests$Baz',
            default_request_channel='requestChannelBaz',
            mapper='mapper'
        ),
        Bean(
            id='mapper',
            class_value='org.springframework.integration.gateway.GatewayInterfaceTests$BazMapper'
        ),
        Gateway(
            id='sampleGateway2',
            service_interface='org.springframework.integration.gateway.GatewayInterfaceTests$NoArgumentsGateway',
            default_payload_expression="'foo'",
            default_request_channel='requestChannelBar'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
