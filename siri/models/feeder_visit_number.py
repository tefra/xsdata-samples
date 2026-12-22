from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FeederVisitNumber:
    """
    Sequence of visit to Feeder stop within Feeder JOURNEY PATTERN.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: int = field()
