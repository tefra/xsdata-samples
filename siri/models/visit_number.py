from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VisitNumber:
    """
    Sequence of visit to SCHEDULED STOP POINT.within VEHICLE JOURNEY.

    Increases monotonically, but not necessarily sequentially.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: int = field()
