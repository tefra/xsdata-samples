from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InboundChannelAdapter


obj = Beans(
    choice=[
        Channel(
            id='channel'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='1234'
                ),
                Bean(
                    class_value='org.springframework.integration.config.ChannelAdapterParserTests$SampleBean'
                ),
            ],
            method='getMessage',
            expression_attribute="'test'",
            id='pojoWithExpression',
            channel='channel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
