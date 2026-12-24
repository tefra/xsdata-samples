from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class IntegerValue:
    """
    gml:integerValue is a positive integer value of an operation parameter,
    usually used for a count.

    An integer value does not have an associated unit of measure.
    """

    class Meta:
        name = "integerValue"
        namespace = "http://www.opengis.net/gml/3.2"

    value: int = field()
