from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BayGeometryEnumeration(StrEnum):
    """
    Allowed values for PARKING Geometry. +v1.2.2.
    """

    UNSPECIFIED = "unspecified"
    ORTHOGONAL = "orthogonal"
    ANGLED = "angled"
    PARALLEL = "parallel"
    FREE_FORMAT = "freeFormat"
    OTHER = "other"
