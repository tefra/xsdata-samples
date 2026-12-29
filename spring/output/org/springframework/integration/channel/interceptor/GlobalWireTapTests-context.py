from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import MessageHistory
from spring.models.org.springframework.schema.integration import PublishSubscribeChannel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import WireTap


obj = Beans(
    choice=[
        MessageHistory(

        ),
        Channel(
            id='channel'
        ),
        Channel(
            id='wiretap-single',
            choice=QueueType(

            )
        ),
        Channel(
            id='wiretap-all',
            choice=QueueType(

            )
        ),
        Channel(
            id='wiretap-all2',
            choice=QueueType(

            )
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Channel(
            id='random-channel'
        ),
        Bridge(
            output_channel='output',
            input_channel='channel'
        ),
        Bridge(
            output_channel='output',
            input_channel='random-channel'
        ),
        WireTap(
            id='wiretap-single-channel',
            channel='wiretap-single',
            pattern='channel',
            order=0
        ),
        WireTap(
            id='wiretap-all-channels',
            channel='wiretap-all2'
        ),
        WireTap(
            id='wiretap-all-channels',
            channel='wiretap-all'
        ),
        PublishSubscribeChannel(
            id='unnamedGlobalWireTaps'
        ),
        WireTap(
            channel='unnamedGlobalWireTaps',
            pattern='channel'
        ),
        WireTap(
            channel='unnamedGlobalWireTaps',
            pattern='channel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
