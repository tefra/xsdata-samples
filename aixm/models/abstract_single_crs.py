from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sc_crs_property_type import AbstractCrstype

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractSingleCrs(AbstractCrstype):
    """
    gml:AbstractSingleCRS implements a coordinate reference system
    consisting of one coordinate system and one datum (as opposed to a
    Compound CRS).
    """

    class Meta:
        name = "AbstractSingleCRS"
        namespace = "http://www.opengis.net/gml/3.2"
