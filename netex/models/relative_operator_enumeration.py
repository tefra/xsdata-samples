from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RelativeOperatorEnumeration(StrEnum):
    """
    Allowed values for Comparison operations.

    Attributes:
        EQ: Parameter value must have same identity, or have value equal
            to a quantitative value associated with specified item.
        NE: Parameter value must not have same identity, or have value
            different from a quantitative value associated with
            specified item.
        GE: Parameter value must be greater than or equal to a
            quantitative value associated with specified item.
        GT: Parameter value must be greater than a quantitative value
            associated with specified item.
        LE: Parameter value must be less than or equal to a quantitative
            value associated with specified item.
        LT: Parameter value must be less than a quantitative value
            associated with specified item.
    """

    EQ = "EQ"
    NE = "NE"
    GE = "GE"
    GT = "GT"
    LE = "LE"
    LT = "LT"
