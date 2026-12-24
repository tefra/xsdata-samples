from __future__ import annotations

from dataclasses import dataclass

from aixm.models.cylindrical_csproperty_type import CylindricalCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CylindricalCs2(CylindricalCspropertyType):
    """
    gml:cylindricalCS is an association role to the cylindrical coordinate
    system used by this CRS.
    """

    class Meta:
        name = "cylindricalCS"
        namespace = "http://www.opengis.net/gml/3.2"
