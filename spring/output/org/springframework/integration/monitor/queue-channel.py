from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Import
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Import(
            resource='common-context.xml'
        ),
        Channel(
            id='queue',
            choice=QueueType(

            )
        ),
        Poller(
            fixed_rate='10',
            default=True
        ),
        ServiceActivator(
            ref='service',
            input_channel='queue'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.monitor.MessageChannelsMonitorIntegrationTests$Service'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/context https://www.springframework.org/schema/context/spring-context.xsd',
    }
)
