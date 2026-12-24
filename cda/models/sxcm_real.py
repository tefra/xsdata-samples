from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.real import Real
from cda.models.set_operator import SetOperator

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class SxcmReal(Real):
    """
    :ivar operator: A code specifying whether the set component is
        included (union) or excluded (set-difference) from the set, or
        other set operations with the current set component and the set
        as constructed from the representation stream up to the current
        point.
    """

    class Meta:
        name = "SXCM_REAL"

    operator: SetOperator = field(
        default=SetOperator.I,
        metadata={
            "type": "Attribute",
        },
    )
