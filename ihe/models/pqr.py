from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from ihe.models.cd import Cv

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Pqr(Cv):
    """
    A representation of a physical quantity in a unit from any code system.

    Used to show alternative representation for a physical quantity.

    Parameters
    ----------
    value
        The magnitude of the measurement value in terms of the unit
        specified in the code.
    """

    class Meta:
        name = "PQR"

    value: Decimal | float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
