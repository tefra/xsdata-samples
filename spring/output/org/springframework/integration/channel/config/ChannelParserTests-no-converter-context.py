from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import DispatcherType


obj = Beans(
    choice=[
        Channel(
            id='executorChannel',
            datatype='[B',
            choice=DispatcherType(
                task_executor='taskExecutor'
            )
        ),
        Bean(
            id='taskExecutor',
            class_value='org.springframework.core.task.SimpleAsyncTaskExecutor'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
