from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sc_crs_property_type import AbstractCrstype

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractCrs(AbstractCrstype):
    """
    gml:AbstractCRS specifies a coordinate reference system which is
    usually single but may be compound.

    This abstract complex type shall not be used, extended, or restricted,
    in a GML Application Schema, to define a concrete subtype with a
    meaning equivalent to a concrete subtype specified in this document.
    """

    class Meta:
        name = "AbstractCRS"
        namespace = "http://www.opengis.net/gml/3.2"
