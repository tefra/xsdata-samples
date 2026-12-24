from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_time_primitive_type import TimePrimitivePropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ValidTime(TimePrimitivePropertyType):
    """
    gml:validTime is a convenience property element.
    """

    class Meta:
        name = "validTime"
        namespace = "http://www.opengis.net/gml/3.2"
