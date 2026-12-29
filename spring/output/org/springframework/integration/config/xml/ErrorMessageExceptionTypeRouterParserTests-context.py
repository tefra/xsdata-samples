from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ExceptionTypeRouter
from spring.models.org.springframework.schema.integration import MappingExceptionTypeChannelType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        ExceptionTypeRouter(
            default_output_channel='defaultChannel',
            mapping=[
                MappingExceptionTypeChannelType(
                    exception_type='java.lang.IllegalArgumentException',
                    channel='illegalChannel'
                ),
                MappingExceptionTypeChannelType(
                    exception_type='java.lang.NullPointerException',
                    channel='npeChannel'
                ),
            ],
            input_channel='inputChannel'
        ),
        Channel(
            id='defaultChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='illegalChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='npeChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
