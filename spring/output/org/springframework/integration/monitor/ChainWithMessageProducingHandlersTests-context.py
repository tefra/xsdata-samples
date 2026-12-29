from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import ExpressionOrInnerEndpointDefinitionAware
from spring.models.org.springframework.schema.integration import ServiceActivatorType


obj = Beans(
    choice=[
        Bean(
            id='mbeanExporter',
            class_value='org.springframework.integration.monitor.IntegrationMBeanExporter',
            other_attributes={
                '{http://www.springframework.org/schema/p}server-ref': 'mbeanServer',
                '{http://www.springframework.org/schema/p}defaultDomain': 'forum',
            }
        ),
        Bean(
            id='mbeanServer',
            class_value='org.springframework.jmx.support.MBeanServerFactoryBean'
        ),
        Chain(
            choice=[
                ExpressionOrInnerEndpointDefinitionAware(
                    choice=[
                        Bean(
                            class_value='org.springframework.integration.monitor.ChainWithMessageProducingHandlersTests.SampleProducer'
                        ),
                    ]
                ),
                ServiceActivatorType(
                    choice=[
                        Bean(
                            class_value='org.springframework.integration.monitor.ChainWithMessageProducingHandlersTests.SampleService'
                        ),
                    ]
                ),
            ],
            input_channel='inputChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
