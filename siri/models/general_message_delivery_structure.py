from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.general_message import GeneralMessage
from siri.models.general_message_cancellation import GeneralMessageCancellation

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Delivery for General Message.

    :ivar general_message:
    :ivar general_message_cancellation:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    general_message: list[GeneralMessage] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_cancellation: list[GeneralMessageCancellation] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessageCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
