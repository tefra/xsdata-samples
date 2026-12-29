from __future__ import annotations

from dataclasses import dataclass, field

from .spot_row_version_structure import SpotRowVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotRow(SpotRowVersionStructure):
    """
    A designated row of LOCATABLE SPOTs, e.g. seats, within a PASSENGER
    SPACE. v2.0.

    Attributes:
        id: Identifier of SPOT ROW.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
