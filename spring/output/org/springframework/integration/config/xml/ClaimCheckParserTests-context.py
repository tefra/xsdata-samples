from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ChannelInterceptorsType
from spring.models.org.springframework.schema.integration import ClaimCheckIn
from spring.models.org.springframework.schema.integration import ClaimCheckOut
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import WireTapType


obj = Beans(
    choice=[
        ClaimCheckIn(
            id='checkin',
            message_store='testMessageStore',
            output_channel='checkoutChannel',
            input_channel='checkinChannel'
        ),
        Channel(
            id='checkoutChannel',
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    WireTapType(
                        channel='wiretap'
                    ),
                ]
            )
        ),
        Channel(
            id='wiretap',
            choice=QueueType(

            )
        ),
        ClaimCheckOut(
            id='checkout',
            message_store='testMessageStore',
            input_channel='checkoutChannel'
        ),
        ClaimCheckIn(
            id='checkinA',
            message_store='testMessageStore',
            output_channel='checkoutChannelA',
            input_channel='checkinChannelA'
        ),
        Channel(
            id='checkoutChannelA',
            interceptors=ChannelInterceptorsType(
                ref_or_wire_tap_or_other_element=[
                    WireTapType(
                        channel='wiretap'
                    ),
                ]
            )
        ),
        ClaimCheckOut(
            id='checkoutWithRemove',
            message_store='testMessageStore',
            remove_message=True,
            input_channel='checkoutChannelA'
        ),
        Bean(
            id='testMessageStore',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
