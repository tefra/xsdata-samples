from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_geometric_primitive_type import (
    AbstractGeometricPrimitiveType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractSolidType(AbstractGeometricPrimitiveType):
    """
    gml:AbstractSolidType is an abstraction of a solid to support the
    different levels of complexity.

    The solid may always be viewed as a geometric primitive, i.e. is
    contiguous.
    """
