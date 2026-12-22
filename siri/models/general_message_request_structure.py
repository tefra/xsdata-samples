from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.info_channel_ref_structure import InfoChannelRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Service Request for General Messages.

    :ivar info_channel_ref: Referenceto an Info Channel for which
        messages are to be returned.
    :ivar language: Preferred languages in which to return text values.
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    info_channel_ref: list[InfoChannelRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "InfoChannelRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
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
