from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDate

from .administrative_zone_ref import AdministrativeZoneRef
from .codespace import Codespace
from .codespace_ref import CodespaceRef
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .name_of_class import NameOfClass
from .type_of_codespace_assignment_ref import TypeOfCodespaceAssignmentRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CodespaceAssignmentVersionedChildStructure(VersionedChildStructure):
    class Meta:
        name = "CodespaceAssignment_VersionedChildStructure"

    codespace_ref_or_codespace: CodespaceRef | Codespace | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CodespaceRef",
                    "type": CodespaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Codespace",
                    "type": Codespace,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    administrative_zone_ref: AdministrativeZoneRef | None = field(
        default=None,
        metadata={
            "name": "AdministrativeZoneRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "StartDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "EndDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_of_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "NameOfClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    code_prefix: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "CodePrefix",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_value_or_end_value: Sequence[
        CodespaceAssignmentVersionedChildStructure.StartValue
        | CodespaceAssignmentVersionedChildStructure.EndValue
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "StartValue",
                    "type": ForwardRef(
                        "CodespaceAssignmentVersionedChildStructure.StartValue"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "EndValue",
                    "type": ForwardRef(
                        "CodespaceAssignmentVersionedChildStructure.EndValue"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "max_occurs": 2,
        },
    )
    maximum_length: int | None = field(
        default=None,
        metadata={
            "name": "MaximumLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_codespace_assignment_ref: TypeOfCodespaceAssignmentRef | None = (
        field(
            default=None,
            metadata={
                "name": "TypeOfCodespaceAssignmentRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )

    @dataclass(kw_only=True)
    class StartValue:
        value: str = field()

    @dataclass(kw_only=True)
    class EndValue:
        value: str = field()
