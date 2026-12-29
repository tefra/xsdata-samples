from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilityGeneralInteractionStructure:
    """
    Type for Common Request Policy capabilities.

    Attributes:
        interaction: Interaction capabilities.
        delivery: Delivery capabilities.
        multipart_despatch: Whether the service supports multiple part
            despatch with MoreData flag. Default is 'true'.
        multiple_subscriber_filter: Whether the service supports
            multiple Subscriber Filters. Default is ' false'.
        has_confirm_delivery: Whether the service supports Delivery
            confirm.
        has_heartbeat: Whether the service has a heartbeat message.
            Default is 'false'.
        visit_numberis_order: Whether VisitNumber can be used as a
            strict order number within JOURNEY PATTERN. Default is
            'false'.
    """

    interaction: CapabilityGeneralInteractionStructure.Interaction = field(
        metadata={
            "name": "Interaction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    delivery: CapabilityGeneralInteractionStructure.Delivery = field(
        metadata={
            "name": "Delivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    multipart_despatch: bool = field(
        default=True,
        metadata={
            "name": "MultipartDespatch",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    multiple_subscriber_filter: bool = field(
        default=False,
        metadata={
            "name": "MultipleSubscriberFilter",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    has_confirm_delivery: bool = field(
        default=False,
        metadata={
            "name": "HasConfirmDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    has_heartbeat: bool = field(
        default=False,
        metadata={
            "name": "HasHeartbeat",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    visit_numberis_order: bool | None = field(
        default=None,
        metadata={
            "name": "VisitNumberisOrder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )

    @dataclass(kw_only=True)
    class Interaction:
        """
        Attributes:
            request_response: Whether the service supports Request
                Response Interaction. Default is 'true'.
            publish_subscribe: Whether the service supports Publish
                Subscribe Interaction. Default is 'true'.
        """

        request_response: bool = field(
            default=True,
            metadata={
                "name": "RequestResponse",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        publish_subscribe: bool = field(
            default=True,
            metadata={
                "name": "PublishSubscribe",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class Delivery:
        """
        Attributes:
            direct_delivery: Whether the service supports Direct
                delivery.
            fetched_delivery: Whether the service supports Fetched
                delivery (VDV Style)
        """

        direct_delivery: bool = field(
            metadata={
                "name": "DirectDelivery",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        fetched_delivery: bool = field(
            metadata={
                "name": "FetchedDelivery",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
