from __future__ import annotations

from dataclasses import dataclass, field

from .spot_column_version_structure import SpotColumnVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotColumn(SpotColumnVersionStructure):
    """
    A designated File of LOCATABLE SPOTs within a PASSENGER SPACE, For
    example Column A, B, C, D. +v2.0.

    Attributes:
        id: Identifier of SPOT COLUMN.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
