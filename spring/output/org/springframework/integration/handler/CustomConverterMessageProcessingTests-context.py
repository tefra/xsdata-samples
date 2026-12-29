from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Router
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import Splitter
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        ServiceActivator(
            ref='testService',
            method='test',
            input_channel='serviceActivatorChannel'
        ),
        Transformer(
            ref='testService',
            method='test',
            input_channel='transformerChannel'
        ),
        Router(
            ref='testService',
            method='test',
            input_channel='routerChannel'
        ),
        Splitter(
            ref='testService',
            method='test',
            input_channel='splitterChannel'
        ),
        Filter(
            ref='testService',
            method='filter',
            input_channel='filterChannel'
        ),
        Channel(
            id='ROUTER_TARGET_CHANNEL',
            choice=QueueType(

            )
        ),
        Bean(
            id='testService',
            class_value='org.springframework.integration.handler.CustomConverterMessageProcessingTests$TestService'
        ),
        Bean(
            id='integrationConversionService',
            choice=[
                Property(
                    choice=Bean(
                        class_value='org.springframework.integration.handler.CustomConverterMessageProcessingTests$TestConverter'
                    ),
                    name='converters'
                ),
            ],
            class_value='org.springframework.context.support.ConversionServiceFactoryBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans             https://www.springframework.org/schema/beans/spring-beans.xsd             http://www.springframework.org/schema/integration             https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
