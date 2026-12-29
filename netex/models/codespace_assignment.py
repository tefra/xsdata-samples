from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .codespace_assignment_versioned_child_structure import (
    CodespaceAssignmentVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CodespaceAssignment(CodespaceAssignmentVersionedChildStructure):
    """
    Assignment of use of a CODESPACE to identify data within a given ZONE.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
