from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Import
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import DispatcherType


obj = Beans(
    choice=[
        Bean(
            id='integrationGlobalProperties',
            choice=[
                Property(
                    name='channelsMaxUnicastSubscribers',
                    value_attribute='456'
                ),
                Property(
                    name='channelsMaxBroadcastSubscribers',
                    value_attribute='789'
                ),
            ],
            class_value='org.springframework.integration.context.IntegrationProperties'
        ),
        Import(
            resource='DispatcherMaxSubscribersDefaultConfigurationTests-context.xml'
        ),
        Channel(
            id='oneSub',
            choice=DispatcherType(
                max_subscribers='1'
            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
