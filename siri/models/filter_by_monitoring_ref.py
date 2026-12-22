from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FilterByMonitoringRef:
    """
    Whether results can be filtered by Monitoring point (LOGICAL DISPLAY).

    Fixed as 'true'.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: bool = field(init=False, default=True)
