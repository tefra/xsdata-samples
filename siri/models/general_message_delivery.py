from __future__ import annotations

from dataclasses import dataclass

from siri.models.general_message_delivery_structure import (
    GeneralMessageDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageDelivery(GeneralMessageDeliveryStructure):
    """
    Delivery for General Message Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
