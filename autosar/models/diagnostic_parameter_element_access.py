from __future__ import annotations

from dataclasses import dataclass, field

from .diagnostic_parameter_element_subtypes_enum import (
    DiagnosticParameterElementSubtypesEnum,
)
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticParameterElementAccess:
    """
    This meta-class acts as a single point for defining structured
    references to a specific DiagnosticParameterElement.

    :ivar context_element_refs: This represents the context of an
        applicable payload that corresponds to the referenced
        DataPrototype in the role mappedDataElement.
    :ivar target_element_ref: This represents the target reference of an
        applicable payload that corresponds to the referenced
        DataPrototype in the role mappedDataElement.
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "DIAGNOSTIC-PARAMETER-ELEMENT-ACCESS"

    context_element_refs: (
        DiagnosticParameterElementAccess.ContextElementRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "CONTEXT-ELEMENT-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    target_element_ref: (
        DiagnosticParameterElementAccess.TargetElementRef | None
    ) = field(
        default=None,
        metadata={
            "name": "TARGET-ELEMENT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

    @dataclass(kw_only=True)
    class ContextElementRefs:
        context_element_ref: list[
            DiagnosticParameterElementAccess.ContextElementRefs.ContextElementRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "CONTEXT-ELEMENT-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class ContextElementRef(Ref):
            dest: DiagnosticParameterElementSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TargetElementRef(Ref):
        dest: DiagnosticParameterElementSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
