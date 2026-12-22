from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_delivery import ControlActionDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionDeliveriesStructure:
    """
    Type for Deliveries for Control Action Service.

    Used in WSDL.

    :ivar control_action_delivery: Delivery for Stop Event service.
    """

    control_action_delivery: list[ControlActionDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
