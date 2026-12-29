from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import TransactionSynchronizationFactory
from spring.models.org.springframework.schema.integration import TransactionalType


obj = Beans(
    choice=[
        Bean(
            id='transactionManager',
            class_value='org.springframework.integration.transaction.PseudoTransactionManager'
        ),
        Bean(
            id='service',
            class_value='org.springframework.integration.channel.TransactionSynchronizationQueueChannelTests$Service'
        ),
        Channel(
            id='queueChannel',
            choice=QueueType(

            )
        ),
        ServiceActivator(
            ref='service',
            method='handle',
            choice=[
                BasePollerType(
                    transactional_or_advice_chain=TransactionalType(
                        synchronization_factory='txSyncFactory'
                    ),
                    fixed_delay='1',
                    receive_timeout='-1',
                    max_messages_per_poll='1'
                ),
            ],
            input_channel='queueChannel'
        ),
        TransactionSynchronizationFactory(
            after_commit=TransactionSynchronizationFactory.AfterCommit(
                channel='good'
            ),
            after_rollback=TransactionSynchronizationFactory.AfterRollback(
                expression="'retry:' + payload",
                channel='queueChannel'
            ),
            id='txSyncFactory'
        ),
        Channel(
            id='good',
            choice=QueueType(

            )
        ),
        Channel(
            id='queueChannel2',
            choice=QueueType(

            )
        ),
        ServiceActivator(
            ref='service',
            method='handle',
            choice=[
                BasePollerType(
                    transactional_or_advice_chain=TransactionalType(
                        synchronization_factory='txSyncFactory2'
                    ),
                    fixed_delay='1',
                    receive_timeout='-1',
                    max_messages_per_poll='1'
                ),
            ],
            input_channel='queueChannel2'
        ),
        TransactionSynchronizationFactory(
            after_commit=TransactionSynchronizationFactory.AfterCommit(
                expression="payload + ' processed ok from ' + #inputChannel.componentName",
                channel='good'
            ),
            id='txSyncFactory2'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
