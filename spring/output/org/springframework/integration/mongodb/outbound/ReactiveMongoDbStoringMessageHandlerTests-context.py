from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        Bean(
            id='input',
            class_value='org.springframework.integration.channel.FluxMessageChannel'
        ),
        ServiceActivator(
            choice=[
                Bean(
                    choice=[
                        ConstructorArg(
                            value_attribute='#{T (org.springframework.integration.mongodb.outbound.ReactiveMongoDbStoringMessageHandlerTests).REACTIVE_MONGO_DATABASE_FACTORY}'
                        ),
                    ],
                    class_value='org.springframework.integration.mongodb.outbound.ReactiveMongoDbStoringMessageHandler'
                ),
            ],
            input_channel='input'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
