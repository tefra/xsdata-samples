from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_exchange_request_structure import (
    SituationExchangeRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeRequest1(SituationExchangeRequestStructure):
    """
    Request for information about Facilities status.
    """

    class Meta:
        name = "SituationExchangeRequest"
        namespace = "http://www.siri.org.uk/siri"
