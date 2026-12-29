from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Delayer
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import TransactionalType


obj = Beans(
    choice=[
        Bean(
            id='messageStore',
            choice=[
                ConstructorArg(
                    value_attribute='#{T (org.springframework.integration.jdbc.DelayerHandlerRescheduleIntegrationTests).dataSource}'
                ),
                Property(
                    name='lazyLoadMessageGroups',
                    value_attribute='false'
                ),
            ],
            class_value='org.springframework.integration.jdbc.store.JdbcMessageStore'
        ),
        Bean(
            id='transactionManager',
            class_value='org.springframework.jdbc.datasource.DataSourceTransactionManager',
            other_attributes={
                '{http://www.springframework.org/schema/p}dataSource': '#{T (org.springframework.integration.jdbc.DelayerHandlerRescheduleIntegrationTests).dataSource}',
            }
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Delayer(
            default_delay='1000',
            message_store='messageStore',
            id='#{T (org.springframework.integration.jdbc.DelayerHandlerRescheduleIntegrationTests).DELAYER_ID}',
            output_channel='output',
            input_channel='input'
        ),
        Channel(
            id='transactionalDelayerOutput'
        ),
        Delayer(
            expression_or_transactional_or_advice_chain=TransactionalType(

            ),
            default_delay='50',
            message_store='messageStore',
            id='transactionalDelayer',
            output_channel='transactionalDelayerOutput',
            input_channel='transactionalDelayerInput'
        ),
        ServiceActivator(
            ref='exceptionHandler',
            input_channel='transactionalDelayerOutput'
        ),
        Bean(
            id='exceptionHandler',
            class_value='org.springframework.integration.jdbc.DelayerHandlerRescheduleIntegrationTests$ExceptionMessageHandler'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd  http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
