from __future__ import annotations

from dataclasses import dataclass

from aixm.models.polar_csproperty_type import PolarCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PolarCs2(PolarCspropertyType):
    """
    gml:polarCS is an association role to the polar coordinate system used
    by this CRS.
    """

    class Meta:
        name = "polarCS"
        namespace = "http://www.opengis.net/gml/3.2"
