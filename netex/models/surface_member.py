from __future__ import annotations

from dataclasses import dataclass

from .surface_property_type import SurfacePropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SurfaceMember(SurfacePropertyType):
    """
    This property element either references a surface via the
    XLink-attributes or contains the surface element.

    A surface element is any element, which is substitutable for
    gml:AbstractSurface.
    """

    class Meta:
        name = "surfaceMember"
        namespace = "http://www.opengis.net/gml/3.2"
