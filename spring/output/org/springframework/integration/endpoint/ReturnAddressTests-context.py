from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Poller(
            fixed_delay='50',
            id='poller',
            default=True
        ),
        Channel(
            id='channel1'
        ),
        Channel(
            id='channel2',
            choice=QueueType(
                capacity='5'
            )
        ),
        Channel(
            id='channel3'
        ),
        Channel(
            id='channel4'
        ),
        Channel(
            id='channel5',
            choice=QueueType(
                capacity='5'
            )
        ),
        Channel(
            id='replyChannel',
            choice=QueueType(
                capacity='5'
            )
        ),
        ServiceActivator(
            ref='testBean',
            method='duplicate',
            output_channel='channel2',
            input_channel='channel1'
        ),
        ServiceActivator(
            ref='testBean',
            method='duplicate',
            output_channel='channel3',
            input_channel='channel2'
        ),
        ServiceActivator(
            ref='testBean',
            method='duplicate',
            input_channel='channel3'
        ),
        ServiceActivator(
            ref='testBean',
            method='duplicate',
            output_channel='replyChannel',
            input_channel='channel4'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.endpoint.TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
