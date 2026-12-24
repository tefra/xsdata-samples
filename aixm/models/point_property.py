from __future__ import annotations

from dataclasses import dataclass

from aixm.models.point_property_type_1 import PointPropertyType1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PointProperty(PointPropertyType1):
    """
    This property element either references a point via the
    XLink-attributes or contains the point element. pointProperty is the
    predefined property which may be used by GML Application Schemas
    whenever a GML feature has a property with a value that is
    substitutable for Point.
    """

    class Meta:
        name = "pointProperty"
        namespace = "http://www.opengis.net/gml/3.2"
