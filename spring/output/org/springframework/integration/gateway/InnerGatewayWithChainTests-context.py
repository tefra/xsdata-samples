from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import InnerGatewayType
from spring.models.org.springframework.schema.integration import PublishSubscribeChannel
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import ServiceActivatorType


obj = Beans(
    choice=[
        Channel(
            id='errorChannelA'
        ),
        ServiceActivator(
            expression_attribute="'ERROR from errorChannelA'",
            input_channel='errorChannelA'
        ),
        Channel(
            id='errorChannelB'
        ),
        ServiceActivator(
            expression_attribute="'ERROR from errorChannelB'",
            input_channel='errorChannelB'
        ),
        Gateway(
            id='testGatewayWithErrorChannelA',
            service_interface='org.springframework.integration.gateway.InnerGatewayWithChainTests.TestGateway',
            default_request_channel='requestChannelA',
            error_channel='errorChannelA'
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    expression_attribute='1/(payload-5)'
                ),
                InnerGatewayType(
                    request_channel='requestChannelB',
                    error_channel='errorChannelB'
                ),
            ],
            input_channel='requestChannelA'
        ),
        Gateway(
            id='testGatewayWithErrorChannelAA',
            service_interface='org.springframework.integration.gateway.InnerGatewayWithChainTests.TestGateway',
            default_request_channel='requestChannelAA',
            error_channel='errorChannelA'
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    expression_attribute='1/(payload-5)'
                ),
                InnerGatewayType(
                    request_channel='requestChannelB'
                ),
            ],
            input_channel='requestChannelAA'
        ),
        Gateway(
            id='testGatewayWithNoErrorChannelAAA',
            service_interface='org.springframework.integration.gateway.InnerGatewayWithChainTests.TestGateway',
            default_request_channel='requestChannelAAA'
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    expression_attribute='1/(payload-5)'
                ),
                InnerGatewayType(
                    request_channel='requestChannelB'
                ),
            ],
            input_channel='requestChannelAAA'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='2000'
                ),
            ],
            expression_attribute='5',
            id='inboundAdapterDefaultErrorChannel',
            channel='requestChannelAAAA',
            auto_startup=False
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    expression_attribute='1/(payload-5)'
                ),
                InnerGatewayType(
                    request_channel='requestChannelB'
                ),
            ],
            input_channel='requestChannelAAAA'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='2000',
                    error_channel='assignedErrorChannel'
                ),
            ],
            expression_attribute='5',
            id='inboundAdapterAssignedErrorChannel',
            channel='requestChannelAAAA',
            auto_startup=False
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    expression_attribute='1/(payload-5)'
                ),
                InnerGatewayType(
                    request_channel='requestChannelB'
                ),
            ],
            input_channel='requestChannelAAAA'
        ),
        PublishSubscribeChannel(
            id='assignedErrorChannel'
        ),
        ServiceActivator(
            expression_attribute='10/payload',
            input_channel='requestChannelB'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
