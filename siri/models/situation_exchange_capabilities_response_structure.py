from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.situation_exchange_permissions import (
    SituationExchangePermissions,
)
from siri.models.situation_exchange_service_capabilities import (
    SituationExchangeServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Situation Exchange Service.

    :ivar situation_exchange_service_capabilities:
    :ivar situation_exchange_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    situation_exchange_service_capabilities: (
        SituationExchangeServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "SituationExchangeServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_permissions: SituationExchangePermissions | None = (
        field(
            default=None,
            metadata={
                "name": "SituationExchangePermissions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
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
