from __future__ import annotations

from dataclasses import dataclass

from aixm.models.time_csproperty_type import TimeCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeCs2(TimeCspropertyType):
    """
    gml:timeCS is an association role to the time coordinate system used by
    this CRS.
    """

    class Meta:
        name = "timeCS"
        namespace = "http://www.opengis.net/gml/3.2"
