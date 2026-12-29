from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import PublishSubscribeChannel
from spring.models.org.springframework.schema.integration import Router
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Gateway(
            id='gatewayA',
            service_interface='org.springframework.integration.gateway.MultipleEndpointGatewayTests$SampleGateway',
            default_request_channel='routingChannel'
        ),
        Gateway(
            id='gatewayB',
            service_interface='org.springframework.integration.gateway.MultipleEndpointGatewayTests$SampleGateway',
            default_request_channel='routingChannel',
            default_reply_channel='outputChannel'
        ),
        PublishSubscribeChannel(
            id='outputChannel'
        ),
        Router(
            expression_attribute='payload',
            input_channel='routingChannel'
        ),
        ServiceActivator(
            ref='service',
            method='echoAsMessage',
            output_channel='echoAsMessageChannelA',
            input_channel='echoAsMessageChannel'
        ),
        ServiceActivator(
            ref='service',
            method='echoAsMessage',
            input_channel='echoAsMessageChannelA'
        ),
        ServiceActivator(
            ref='service',
            method='echoAsMessage',
            output_channel='echoAsMessageChannelIgnoreDefOutChannelB',
            input_channel='echoAsMessageChannelIgnoreDefOutChannel'
        ),
        ServiceActivator(
            ref='service',
            method='echoAsMessage',
            input_channel='echoAsMessageChannelIgnoreDefOutChannelB'
        ),
        ServiceActivator(
            ref='service',
            method='echoAsMessage',
            output_channel='echoAsMessageChannelDefaultOutputChannelB',
            input_channel='echoAsMessageChannelDefaultOutputChannel'
        ),
        ServiceActivator(
            ref='service',
            method='echoAsMessage',
            output_channel='outputChannel',
            input_channel='echoAsMessageChannelDefaultOutputChannelB'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.gateway.MultipleEndpointGatewayTests$SampleEchoService'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
