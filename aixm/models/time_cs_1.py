from __future__ import annotations

from dataclasses import dataclass

from aixm.models.time_cstype import TimeCstype

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeCs1(TimeCstype):
    """
    gml:TimeCS is a one-dimensional coordinate system containing a time
    axis, used to describe the temporal position of a point in the
    specified time units from a specified time origin.

    A TimeCS shall have one gml:axis property element.
    """

    class Meta:
        name = "TimeCS"
        namespace = "http://www.opengis.net/gml/3.2"
