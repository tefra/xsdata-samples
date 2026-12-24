from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassInterchangeRefStructureType(StrEnum):
    DEFAULT_INTERCHANGE = "DefaultInterchange"
    INTERCHANGE_RULE = "InterchangeRule"
    SERVICE_JOURNEY_INTERCHANGE = "ServiceJourneyInterchange"
    SERVICE_JOURNEY_PATTERN_INTERCHANGE = "ServiceJourneyPatternInterchange"
