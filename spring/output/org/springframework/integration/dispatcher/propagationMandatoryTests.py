from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import PropagationEnumeration
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import TransactionalType


obj = Beans(
    choice=[
        Channel(
            id='input',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='output',
            choice=QueueType(
                capacity='1'
            )
        ),
        Channel(
            id='errorChannel',
            choice=QueueType(
                capacity='1'
            )
        ),
        ServiceActivator(
            id='mandatory',
            ref='testBean',
            method='good',
            choice=[
                BasePollerType(
                    transactional_or_advice_chain=TransactionalType(
                        transaction_manager='txManager',
                        propagation=PropagationEnumeration.MANDATORY
                    ),
                    fixed_delay='10000',
                    max_messages_per_poll='1'
                ),
            ],
            output_channel='output',
            input_channel='input'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.dispatcher.TestBean'
        ),
        Bean(
            id='txManager',
            class_value='org.springframework.integration.util.TestTransactionManager'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
