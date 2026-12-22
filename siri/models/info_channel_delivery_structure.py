from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.info_channel import InfoChannel

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoChannelDeliveryStructure(AbstractDiscoveryDeliveryStructure):
    """
    Type for Response with Info channels categories available to make
    requests.

    :ivar info_channel:
    :ivar extensions:
    :ivar version: Version number of response. Fixed.
    """

    info_channel: list[InfoChannel] = field(
        default_factory=list,
        metadata={
            "name": "InfoChannel",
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
