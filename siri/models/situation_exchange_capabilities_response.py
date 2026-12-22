from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_exchange_capabilities_response_structure import (
    SituationExchangeCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeCapabilitiesResponse(
    SituationExchangeCapabilitiesResponseStructure
):
    """
    Capabilities for Situation Exchange Service.

    Answers a VehicleMontoringCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
