from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Ref
from spring.models.org.springframework.schema.integration import AdviceChainType
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import InboundChannelAdapter


obj = Beans(
    choice=[
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                Bean(
                    class_value='org.springframework.integration.endpoint.PollerAdviceTests.Source'
                ),
                BasePollerType(
                    transactional_or_advice_chain=AdviceChainType(
                        ref_or_other_element=[
                            Bean(
                                choice=[
                                    ConstructorArg(
                                        ref_attribute='compoundTrigger'
                                    ),
                                    ConstructorArg(
                                        ref_attribute='secondary'
                                    ),
                                ],
                                class_value='org.springframework.integration.aop.CompoundTriggerAdvice'
                            ),
                            Ref(
                                bean='otherAdvice'
                            ),
                        ]
                    ),
                    trigger='compoundTrigger'
                ),
            ],
            channel='nullChannel',
            auto_startup=False
        ),
        Bean(
            id='compoundTrigger',
            choice=[
                ConstructorArg(
                    ref_attribute='primary'
                ),
            ],
            class_value='org.springframework.integration.util.CompoundTrigger'
        ),
        Bean(
            id='primary',
            choice=[
                ConstructorArg(
                    value_attribute='10'
                ),
            ],
            class_value='org.springframework.scheduling.support.PeriodicTrigger'
        ),
        Bean(
            id='secondary',
            choice=[
                ConstructorArg(
                    value_attribute='10'
                ),
            ],
            class_value='org.springframework.scheduling.support.PeriodicTrigger'
        ),
        Bean(
            id='otherAdvice',
            class_value='org.springframework.integration.endpoint.PollerAdviceTests.OtherAdvice'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
