from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_operators_structure import GroupOfOperatorsStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfOperators(GroupOfOperatorsStructure):
    """
    A grouping of OPERATORs.

    Attributes:
        id: Identifier of GROUP OF OPERATORs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
