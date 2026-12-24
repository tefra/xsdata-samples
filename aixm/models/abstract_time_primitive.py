from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_time_primitive_type import AbstractTimePrimitiveType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractTimePrimitive(AbstractTimePrimitiveType):
    """
    gml:AbstractTimePrimitive acts as the head of a substitution group for
    geometric and topological temporal primitives.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
