from __future__ import annotations

from dataclasses import dataclass, field

from .codespace_ref import CodespaceRef
from .data_sources_rel_structure import DataSourcesRelStructure
from .multilingual_string import MultilingualString
from .responsibility_role_assignment import ResponsibilityRoleAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopicStructure:
    """
    Type for abstract Request filter.

    Attributes:
        description: Description of what filter does.
        sources: Data Sources to include. If more than one source is
            specified it is logically ORed with the others.
        codespace_ref:
        responsibility_role_assignment:
    """

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sources: DataSourcesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    codespace_ref: CodespaceRef | None = field(
        default=None,
        metadata={
            "name": "CodespaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    responsibility_role_assignment: ResponsibilityRoleAssignment | None = (
        field(
            default=None,
            metadata={
                "name": "ResponsibilityRoleAssignment",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
