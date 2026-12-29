from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Gateway(
            method=[
                Gateway.Method(
                    name='echo',
                    request_channel='inputA',
                    request_timeout='200',
                    reply_timeout='2'
                ),
                Gateway.Method(
                    name='echoUpperCase',
                    request_channel='inputB'
                ),
                Gateway.Method(
                    name='echoViaDefault'
                ),
            ],
            id='myGateway',
            service_interface='org.springframework.integration.gateway.MultiMethodGatewayConfigTests$TestGateway',
            default_request_channel='inputC'
        ),
        Channel(
            id='inputA'
        ),
        ServiceActivator(
            method='echo',
            choice=[
                Bean(
                    class_value='org.springframework.integration.gateway.MultiMethodGatewayConfigTests$TestBeanA'
                ),
            ],
            input_channel='inputA'
        ),
        Channel(
            id='inputB'
        ),
        ServiceActivator(
            method='echo',
            choice=[
                Bean(
                    class_value='org.springframework.integration.gateway.MultiMethodGatewayConfigTests$TestBeanB'
                ),
            ],
            input_channel='inputB'
        ),
        Channel(
            id='inputC'
        ),
        ServiceActivator(
            method='echo',
            choice=[
                Bean(
                    class_value='org.springframework.integration.gateway.MultiMethodGatewayConfigTests$TestBeanC'
                ),
            ],
            input_channel='inputC'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
