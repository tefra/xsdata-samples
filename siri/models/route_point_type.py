from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.route_point_type_enumeration import RoutePointTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RoutePointType:
    """
    Type for ROUTE POINT.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: RoutePointTypeEnumeration = field(
        default=RoutePointTypeEnumeration.UNKNOWN
    )
