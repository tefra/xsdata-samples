from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import HeaderSubElementType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Gateway(
            method=[
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='foo',
                            value='#{stringValueFoo}'
                        ),
                        HeaderSubElementType(
                            name='bar',
                            value='bar'
                        ),
                    ],
                    name='sendString',
                    request_channel='channel'
                ),
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='foo',
                            value='foo'
                        ),
                        HeaderSubElementType(
                            name='bar',
                            value='bar'
                        ),
                    ],
                    name='sendInteger',
                    request_channel='channel'
                ),
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='foo',
                            value='foo'
                        ),
                        HeaderSubElementType(
                            name='bar',
                            value='bar'
                        ),
                    ],
                    name='sendStringWithParameterHeaders',
                    request_channel='channel'
                ),
            ],
            id='gatewayWithHeaderValues',
            service_interface='org.springframework.integration.gateway.HeaderEnrichedGatewayTests$SampleGateway'
        ),
        Gateway(
            method=[
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='foo',
                            expression='6 * 7'
                        ),
                        HeaderSubElementType(
                            name='bar',
                            expression="'foobar'"
                        ),
                    ],
                    name='sendString',
                    request_channel='channel'
                ),
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='foo',
                            expression='42'
                        ),
                        HeaderSubElementType(
                            name='bar',
                            expression='@stringValueFoo + @stringValueBar'
                        ),
                    ],
                    name='sendInteger',
                    request_channel='channel'
                ),
                Gateway.Method(
                    header=[
                        HeaderSubElementType(
                            name='foo',
                            expression='@stringValueFoo.length() + 39'
                        ),
                        HeaderSubElementType(
                            name='bar',
                            expression="'foo' + @stringValueBar"
                        ),
                    ],
                    name='sendStringWithParameterHeaders',
                    request_channel='channel'
                ),
            ],
            id='gatewayWithHeaderExpressions',
            service_interface='org.springframework.integration.gateway.HeaderEnrichedGatewayTests$SampleGateway'
        ),
        Bean(
            id='stringValueFoo',
            choice=[
                ConstructorArg(
                    value_attribute='foo'
                ),
            ],
            class_value='java.lang.String'
        ),
        Bean(
            id='stringValueBar',
            choice=[
                ConstructorArg(
                    value_attribute='bar'
                ),
            ],
            class_value='java.lang.String'
        ),
        Channel(
            id='channel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
