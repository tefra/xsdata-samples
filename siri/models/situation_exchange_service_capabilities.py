from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_exchange_service_capabilities_structure import (
    SituationExchangeServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeServiceCapabilities(
    SituationExchangeServiceCapabilitiesStructure
):
    """
    Capabilities of Situation Exchange Service.

    Answers a SituationExchangeCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
