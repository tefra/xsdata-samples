from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sc_crs_property_type import AbstractGeneralDerivedCrstype

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralDerivedCrs(AbstractGeneralDerivedCrstype):
    """
    gml:AbstractGeneralDerivedCRS is a coordinate reference system that is
    defined by its coordinate conversion from another coordinate reference
    system.

    This abstract complex type shall not be used, extended, or restricted,
    in a GML Application Schema, to define a concrete subtype with a
    meaning equivalent to a concrete subtype specified in this document.
    """

    class Meta:
        name = "AbstractGeneralDerivedCRS"
        namespace = "http://www.opengis.net/gml/3.2"
