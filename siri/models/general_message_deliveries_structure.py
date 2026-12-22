from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.general_message_delivery import GeneralMessageDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageDeliveriesStructure:
    """
    Type for Deliveries.

    Used in WSDL.

    :ivar general_message_delivery: Delivery for general Message
        service.
    """

    general_message_delivery: list[GeneralMessageDelivery] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessageDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
