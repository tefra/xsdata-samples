from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DistributorVisitNumber:
    """
    Sequence of visit to Distributor stop within Distributor JOURNEY
    PATTERN.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: int = field()
