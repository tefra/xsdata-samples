from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import TransactionSynchronizationFactory


obj = Beans(
    choice=[
        TransactionSynchronizationFactory(
            before_commit=TransactionSynchronizationFactory.BeforeCommit(
                channel='beforeCommitChannel'
            ),
            after_commit=TransactionSynchronizationFactory.AfterCommit(
                expression="'afterCommit'"
            ),
            after_rollback=TransactionSynchronizationFactory.AfterRollback(
                expression="'afterRollback'",
                channel='afterRollbackChannel'
            ),
            id='syncFactoryComplete'
        ),
        Channel(
            id='beforeCommitChannel'
        ),
        Channel(
            id='afterRollbackChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
