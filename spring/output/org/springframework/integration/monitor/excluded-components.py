from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='integrationExecutions',
            choice=[
                Property(
                    name='server',
                    ref_attribute='mbeanServer'
                ),
                Property(
                    name='componentNamePatterns',
                    value_attribute='input'
                ),
            ],
            class_value='org.springframework.integration.monitor.IntegrationMBeanExporter'
        ),
        Bean(
            id='mbeanServer',
            class_value='org.springframework.jmx.support.MBeanServerFactoryBean'
        ),
        Channel(
            id='input',
            choice=QueueType(

            )
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='200'
                ),
            ],
            ref='service',
            method='execute',
            id='explicit',
            channel='input'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.monitor.MBeanExporterIntegrationTests$SimpleService'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
