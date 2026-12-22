from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_delivery_structure import (
    ControlActionDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionDelivery(ControlActionDeliveryStructure):
    """
    Delivery for Control Action Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
