from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ControlBus
from spring.models.org.springframework.schema.integration import InboundChannelAdapter
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        ControlBus(
            input_channel='inputChannel',
            auto_startup=True
        ),
        InboundChannelAdapter(
            poller_or_expression_or_other_element=[
                BasePollerType(
                    fixed_rate='1000'
                ),
                Bean(
                    class_value='org.springframework.integration.config.xml.ControlBusTests.AdapterService'
                ),
            ],
            method='receive',
            id='adapter',
            channel='outputChannel',
            auto_startup=False
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
