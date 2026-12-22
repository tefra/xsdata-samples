from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FilterByVehicleRef:
    """
    Whether results can be filtered by VEHICLE.

    Default is 'false'.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: bool = field(default=False)
