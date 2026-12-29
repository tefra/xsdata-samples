from __future__ import annotations

from dataclasses import dataclass, field

from .operator_version_structure import OperatorVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Operator(OperatorVersionStructure):
    """
    A company providing public transport services.

    Attributes:
        id: Identifier of OPERATOR.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
