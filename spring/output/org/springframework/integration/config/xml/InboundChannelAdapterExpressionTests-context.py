from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HeaderSubElementType
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import InnerExpressionType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='fixedDelayChannel'
        ),
        Channel(
            id='fixedRateChannel'
        ),
        Channel(
            id='cronChannel'
        ),
        Channel(
            id='headerExpressionsChannel'
        ),
        Channel(
            id='triggerRefChannel',
            choice=QueueType(

            )
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='1234'
                ),
            ],
            expression_attribute="'fixedDelayTest'",
            id='fixedDelayProducer',
            channel='fixedDelayChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='5678'
                ),
            ],
            expression_attribute="'fixedRateTest'",
            id='fixedRateProducer',
            channel='fixedRateChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    cron='7 6 5 4 3 ?'
                ),
            ],
            expression_attribute="'cronTest'",
            id='cronProducer',
            channel='cronChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='99'
                ),
            ],
            header=[
                HeaderSubElementType(
                    name='foo',
                    expression='6 * 7'
                ),
                HeaderSubElementType(
                    name='bar',
                    value='x'
                ),
            ],
            expression_attribute="'headerExpressionsTest'",
            id='headerExpressionsProducer',
            channel='headerExpressionsChannel',
            auto_startup=False
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    trigger='customTrigger'
                ),
            ],
            expression_attribute="'triggerRefTest'",
            id='triggerRefProducer',
            channel='triggerRefChannel'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='1000'
                ),
                InnerExpressionType(
                    key='test.greeting'
                ),
            ],
            id='expressionElement',
            channel='triggerRefChannel',
            auto_startup=False
        ),
        Bean(
            id='expressionSource',
            choice=[
                Property(
                    name='basename',
                    value_attribute='org/springframework/integration/expression/expressions'
                ),
            ],
            class_value='org.springframework.integration.expression.ReloadableResourceBundleExpressionSource'
        ),
        Bean(
            id='customTrigger',
            choice=[
                ConstructorArg(
                    value_attribute='9999'
                ),
            ],
            class_value='org.springframework.scheduling.support.PeriodicTrigger'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
