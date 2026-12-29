from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_codespace_assignment_value_structure import (
    TypeOfCodespaceAssignmentValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCodespaceAssignment(TypeOfCodespaceAssignmentValueStructure):
    """
    Classification of an CODESPACE ASSIGNMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
