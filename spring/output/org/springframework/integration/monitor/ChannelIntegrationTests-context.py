from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='requests'
        ),
        Channel(
            id='intermediate',
            choice=QueueType(
                capacity='1'
            )
        ),
        Bridge(
            output_channel='intermediate',
            send_timeout='1',
            input_channel='requests',
            id='bridge'
        ),
        Bean(
            id='mbeanExporter',
            choice=[
                Property(
                    name='server',
                    ref_attribute='mbeanServer'
                ),
                Property(
                    name='defaultDomain',
                    value_attribute='test.ChannelIntegrationTests'
                ),
            ],
            class_value='org.springframework.integration.monitor.IntegrationMBeanExporter'
        ),
        Bean(
            id='mbeanServer',
            class_value='org.springframework.jmx.support.MBeanServerFactoryBean'
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_delay='10'
                ),
            ],
            expression_attribute="''",
            id='source',
            channel='sourceChannel'
        ),
        Channel(
            id='sourceChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
