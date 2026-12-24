from __future__ import annotations

from dataclasses import dataclass

from aixm.models.linear_csproperty_type import LinearCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class LinearCs2(LinearCspropertyType):
    """
    gml:linearCS is an association role to the linear coordinate system
    used by this CRS.
    """

    class Meta:
        name = "linearCS"
        namespace = "http://www.opengis.net/gml/3.2"
