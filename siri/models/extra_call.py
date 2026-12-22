from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ExtraCall:
    """
    This CALL is an addition to the respective journey in the production
    timetable or to the previously sent prediction.

    If omitted: CALL is planned.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: bool = field(default=False)
