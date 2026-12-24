from __future__ import annotations

from dataclasses import dataclass

from aixm.models.solid_array_property_type import SolidArrayPropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SolidMembers(SolidArrayPropertyType):
    """
    This property element contains a list of solids.

    The order of the elements is significant and shall be preserved when
    processing the array.
    """

    class Meta:
        name = "solidMembers"
        namespace = "http://www.opengis.net/gml/3.2"
