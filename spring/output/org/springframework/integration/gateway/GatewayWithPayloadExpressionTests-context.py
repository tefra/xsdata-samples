from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Gateway(
            method=[
                Gateway.Method(
                    name='send1',
                    payload_expression="args[0] + 'bar'",
                    request_channel='input'
                ),
                Gateway.Method(
                    name='send2',
                    payload_expression='@testBean.sum(args[0])',
                    request_channel='input'
                ),
                Gateway.Method(
                    name='send3',
                    payload_expression='method.name',
                    request_channel='input'
                ),
            ],
            id='gateway',
            service_interface='org.springframework.integration.gateway.GatewayWithPayloadExpressionTests$SampleGateway'
        ),
        Gateway(
            id='annotatedGateway',
            service_interface='org.springframework.integration.gateway.GatewayWithPayloadExpressionTests$SampleAnnotatedGateway',
            default_request_channel='input'
        ),
        Channel(
            id='input',
            choice=QueueType(

            )
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.gateway.GatewayWithPayloadExpressionTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
