from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import DispatcherType
from spring.models.org.springframework.schema.integration import LoadBalancerEnumeration


obj = Beans(
    choice=[
        Channel(
            id='taskExecutorOnly',
            choice=DispatcherType(
                task_executor='taskExecutor'
            )
        ),
        Channel(
            id='failoverFalse',
            choice=DispatcherType(
                failover='false'
            )
        ),
        Channel(
            id='failoverTrue',
            choice=DispatcherType(
                failover='true'
            )
        ),
        Channel(
            id='loadBalancerDisabled',
            choice=DispatcherType(
                load_balancer=LoadBalancerEnumeration.NONE
            )
        ),
        Channel(
            id='loadBalancerDisabledAndTaskExecutor',
            choice=DispatcherType(
                load_balancer=LoadBalancerEnumeration.NONE,
                task_executor='taskExecutor'
            )
        ),
        Channel(
            id='roundRobinLoadBalancerAndTaskExecutor',
            choice=DispatcherType(
                load_balancer=LoadBalancerEnumeration.ROUND_ROBIN,
                task_executor='taskExecutor'
            )
        ),
        Channel(
            id='lbRefChannel',
            choice=DispatcherType(
                load_balancer_ref='lb'
            )
        ),
        Bean(
            id='taskExecutor',
            class_value='org.springframework.core.task.SimpleAsyncTaskExecutor'
        ),
        Bean(
            id='lb',
            class_value='org.springframework.integration.channel.config.DispatchingChannelParserTests.SampleLoadBalancingStrategy'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
