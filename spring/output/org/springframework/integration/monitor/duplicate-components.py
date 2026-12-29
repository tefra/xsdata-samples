from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property


obj = Beans(
    choice=[
        Bean(
            id='integrationExecutions',
            choice=[
                Property(
                    name='server',
                    ref_attribute='mbeanServer'
                ),
            ],
            class_value='org.springframework.integration.monitor.IntegrationMBeanExporter'
        ),
        Bean(
            id='mbeanServer',
            class_value='org.springframework.jmx.support.MBeanServerFactoryBean'
        ),
        Bean(
            id='parent',
            class_value='org.springframework.integration.monitor.MBeanExporterIntegrationTests$BogusEndpoint'
        ),
        Bean(
            id='child',
            choice=[
                Property(
                    name='parent',
                    ref_attribute='parent'
                ),
            ],
            class_value='org.springframework.integration.monitor.MBeanExporterIntegrationTests$BogusEndpoint'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/context https://www.springframework.org/schema/context/spring-context.xsd',
    }
)
