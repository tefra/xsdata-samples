from __future__ import annotations

from dataclasses import dataclass

from aixm.models.affine_csproperty_type import AffineCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AffineCs2(AffineCspropertyType):
    """
    gml:affineCS is an association role to the affine coordinate system
    used by this CRS.
    """

    class Meta:
        name = "affineCS"
        namespace = "http://www.opengis.net/gml/3.2"
