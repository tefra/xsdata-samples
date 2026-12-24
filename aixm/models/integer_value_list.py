from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class IntegerValueList:
    """
    gml:integerValueList is an ordered sequence of two or more integer
    values of an operation parameter list, usually used for counts.

    These integer values do not have an associated unit of measure. An
    element of this type contains a space-separated sequence of integer
    values.
    """

    class Meta:
        name = "integerValueList"
        namespace = "http://www.opengis.net/gml/3.2"

    value: list[int] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
