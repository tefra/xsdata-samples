from __future__ import annotations

from dataclasses import dataclass, field

from .operational_context_version_structure import (
    OperationalContextVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperationalContext(OperationalContextVersionStructure):
    """
    Characterization of a set of operational objects, such as timing or
    links determined either by a DEPARTMENT or by an ORGANISATIONAL UNIT.

    Attributes:
        id: Identifier of OPERATIONAL CONTEXT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
