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
    """
    Type for a CODESPACE ASSIGNMENT.

    Attributes:
        codespace_ref_or_codespace:
        administrative_zone_ref:
        start_date: Start date for effectiveness of CODESPACE
            ASSIGNMENT.
        end_date: End date for effectiveness of CODESPACE ASSIGNMENT.
            Date is INCLUSIVE.
        name_of_class: Name of class whose names are being assigned.
        code_prefix: Code prefix assigned uniquely to zone. Used to
            allocate new ids If CODESPACE also specified, used within
            CODESPACE. Only this ADMINISTRATIVE ZONE may allocate codes
            beginning with these prefixes.
        start_value_or_end_value:
        maximum_length: Maximum Length for code. +V1.1
        description: Description of CODESPACE ASSIGNMENT.
        type_of_codespace_assignment_ref: Reference to a TYPE OF
            CODESPACE ASSIGNMENT. +v1.1
    """

    class Meta:
        name = "CodespaceAssignment_VersionedChildStructure"

    codespace_ref_or_codespace: CodespaceRef | Codespace = field(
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
        }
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
