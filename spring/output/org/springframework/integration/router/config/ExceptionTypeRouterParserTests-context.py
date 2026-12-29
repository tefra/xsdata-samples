from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ExceptionTypeRouter
from spring.models.org.springframework.schema.integration import MappingExceptionTypeChannelType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        ExceptionTypeRouter(
            default_output_channel='outputChannel',
            mapping=[
                MappingExceptionTypeChannelType(
                    exception_type='java.lang.NullPointerException',
                    channel='nullPointerChannel'
                ),
                MappingExceptionTypeChannelType(
                    exception_type='java.lang.IllegalArgumentException',
                    channel='illegalArgumentChannel'
                ),
            ],
            input_channel='inChannel'
        ),
        Channel(
            id='nullPointerChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='illegalArgumentChannel',
            choice=QueueType(

            )
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
