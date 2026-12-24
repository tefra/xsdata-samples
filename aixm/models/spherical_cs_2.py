from __future__ import annotations

from dataclasses import dataclass

from aixm.models.spherical_csproperty_type import SphericalCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SphericalCs2(SphericalCspropertyType):
    """
    gml:sphericalCS is an association role to the spherical coordinate
    system used by this CRS.
    """

    class Meta:
        name = "sphericalCS"
        namespace = "http://www.opengis.net/gml/3.2"
