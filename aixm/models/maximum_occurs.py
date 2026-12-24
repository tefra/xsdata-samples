from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MaximumOccurs:
    """
    gml:maximumOccurs is the maximum number of times that values for this
    parameter group may be included.

    If this attribute is omitted, the maximum number shall be one.
    """

    class Meta:
        name = "maximumOccurs"
        namespace = "http://www.opengis.net/gml/3.2"

    value: int = field()
