from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from ihe.models.pqr import Pqr
from ihe.models.qty import Qty

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Pq(Qty):
    """
    A dimensioned quantity expressing the result of a measurement act.

    Parameters
    ----------
    translation
        An alternative representation of the same physical quantity
        expressed in a different unit, of a different unit code system and
        possibly with a different value.
    value
        The magnitude of the quantity measured in terms of the unit.
    unit
        The unit of measure specified in the Unified Code for Units of
        Measure (UCUM) [http://aurora.rg.iupui.edu/UCUM].
    """

    class Meta:
        name = "PQ"

    translation: list[Pqr] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    value: Decimal | float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    unit: str = field(
        default="1",
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
