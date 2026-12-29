from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Import
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Gateway
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Import(
            resource='common-context.xml'
        ),
        Channel(
            id='input'
        ),
        Gateway(
            id='gateway',
            service_interface='org.springframework.integration.monitor.MBeanExporterIntegrationTests$Service',
            default_request_channel='input'
        ),
        ServiceActivator(
            id='explicit',
            ref='service',
            method='execute',
            input_channel='input'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.monitor.MBeanExporterIntegrationTests$SimpleService'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/context https://www.springframework.org/schema/context/spring-context.xsd',
    }
)
