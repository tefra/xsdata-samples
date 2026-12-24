from __future__ import annotations

from dataclasses import dataclass

from aixm.models.cartesian_csproperty_type import CartesianCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CartesianCs2(CartesianCspropertyType):
    """
    gml:cartesianCS is an association role to the Cartesian coordinate
    system used by this CRS.
    """

    class Meta:
        name = "cartesianCS"
        namespace = "http://www.opengis.net/gml/3.2"
