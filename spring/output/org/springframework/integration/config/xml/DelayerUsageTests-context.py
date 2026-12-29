from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import AdviceChainType
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Delayer
from spring.models.org.springframework.schema.integration import DelayerType
from spring.models.org.springframework.schema.integration import ExpressionOrInnerEndpointDefinitionAware
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Channel(
            id='inputA'
        ),
        Channel(
            id='outputA',
            choice=QueueType(

            )
        ),
        Delayer(
            default_delay='1000',
            expression_attribute='headers.foo',
            id='delayerWithDefaultScheduler',
            output_channel='outputA',
            send_timeout='1000',
            input_channel='inputA',
            order='99'
        ),
        Channel(
            id='inputB'
        ),
        Channel(
            id='outputB'
        ),
        Channel(
            id='outputB1',
            choice=QueueType(

            )
        ),
        Delayer(
            default_delay='1000',
            scheduler='multiThreadScheduler',
            id='delayerWithCustomScheduler',
            output_channel='outputB',
            send_timeout='20000',
            input_channel='inputB'
        ),
        Chain(
            choice=[
                ExpressionOrInnerEndpointDefinitionAware(
                    expression_attribute='payload.toUpperCase()'
                ),
                DelayerType(
                    expression_or_transactional_or_advice_chain=AdviceChainType(
                        ref_or_other_element=[
                            Bean(
                                choice=[
                                    ConstructorArg(
                                        value_attribute='0'
                                    ),
                                ],
                                class_value='org.springframework.integration.config.xml.TestAdviceBean'
                            ),
                        ]
                    ),
                    default_delay='1000',
                    id='delayerInsideChain'
                ),
                ExpressionOrInnerEndpointDefinitionAware(
                    expression_attribute='payload.toLowerCase()'
                ),
            ],
            output_channel='outputA',
            input_channel='delayerInsideChain'
        ),
        Bean(
            id='multiThreadScheduler',
            class_value='org.springframework.scheduling.concurrent.ThreadPoolTaskScheduler',
            other_attributes={
                '{http://www.springframework.org/schema/p}poolSize': '5',
                '{http://www.springframework.org/schema/p}phase': '1073741823',
                '{http://www.springframework.org/schema/p}waitForTasksToCompleteOnShutdown': 'true',
            }
        ),
        ServiceActivator(
            ref='sampleHandler',
            method='processMessage',
            output_channel='outputB1',
            input_channel='outputB'
        ),
        Bean(
            id='sampleHandler',
            class_value='org.springframework.integration.config.xml.DelayerUsageTests$SampleService'
        ),
        Channel(
            id='inputC'
        ),
        Channel(
            id='outputC',
            choice=QueueType(

            )
        ),
        Bean(
            id='time',
            class_value='java.util.Calendar',
            scope='prototype',
            factory_method='getInstance'
        ),
        Delayer(
            expression_attribute='new java.util.Date(@time.timeInMillis + 1000)',
            id='delayerExpression',
            output_channel='outputC',
            input_channel='inputC'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
