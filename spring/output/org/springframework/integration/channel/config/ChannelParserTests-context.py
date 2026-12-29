from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Converter
from spring.models.org.springframework.schema.integration import DispatcherType
from spring.models.org.springframework.schema.integration import LoadBalancerEnumeration
from spring.models.org.springframework.schema.integration import PublishSubscribeChannel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Converter(
            bean=Bean(
                class_value='org.springframework.integration.channel.config.ChannelParserTests$TestConverter'
            )
        ),
        Channel(
            id='capacityChannel',
            choice=QueueType(
                capacity='10'
            )
        ),
        Channel(
            id='defaultChannel'
        ),
        Channel(
            id='channelWithFailover',
            choice=DispatcherType(
                load_balancer=LoadBalancerEnumeration.NONE,
                failover='true'
            )
        ),
        Channel(
            id='channelWithCustomQueue',
            choice=QueueType(
                ref='customQueue'
            )
        ),
        Bean(
            id='customQueue',
            class_value='java.util.concurrent.LinkedBlockingQueue'
        ),
        PublishSubscribeChannel(
            id='publishSubscribeChannel'
        ),
        PublishSubscribeChannel(
            id='publishSubscribeChannelWithTaskExecutorRef',
            task_executor='taskExecutor'
        ),
        Channel(
            id='integerChannel',
            datatype='java.lang.Integer',
            message_converter='uselessConverter',
            choice=QueueType(
                capacity='10'
            )
        ),
        Bean(
            id='uselessConverter',
            class_value='org.springframework.integration.channel.config.ChannelParserTests$UselessMessageConverter'
        ),
        Channel(
            id='numberChannel',
            datatype='java.lang.Number',
            choice=QueueType(
                capacity='10'
            )
        ),
        Channel(
            id='stringOrNumberChannel',
            datatype='java.lang.String,java.lang.Number',
            message_converter='uselessConverter',
            choice=QueueType(
                capacity='10'
            )
        ),
        Channel(
            id='executorChannel',
            datatype='java.lang.Byte[]',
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
