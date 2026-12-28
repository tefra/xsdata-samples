from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import DocumentationBlock
from .applied_standard_subtypes_enum import AppliedStandardSubtypesEnum
from .imposition_time_subtypes_enum import ImpositionTimeSubtypesEnum
from .ref import Ref
from .traceable_subtypes_enum import TraceableSubtypesEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ApplicabilityInfo:
    """
    ApplicabilityInfo describes the imposition time and the applied
    standard of a dedicated constraint.

    :ivar it_ref: This denotes the particular imposition time assigned
        to the element.
    :ivar remark: Remark describing for example why the element was
        given the specified imposition time.
    :ivar std_refs: This denotes the particular standard name to the
        assigned element.
    :ivar trace_ref: This references the dedicated element the
        particular imposition time is assigned to.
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
        name = "APPLICABILITY-INFO"

    it_ref: ApplicabilityInfo.ItRef | None = field(
        default=None,
        metadata={
            "name": "IT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    remark: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "REMARK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    std_refs: ApplicabilityInfo.StdRefs | None = field(
        default=None,
        metadata={
            "name": "STD-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    trace_ref: ApplicabilityInfo.TraceRef | None = field(
        default=None,
        metadata={
            "name": "TRACE-REF",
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
    class ItRef(Ref):
        dest: ImpositionTimeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class StdRefs:
        std_ref: list[ApplicabilityInfo.StdRefs.StdRef] = field(
            default_factory=list,
            metadata={
                "name": "STD-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class StdRef(Ref):
            dest: AppliedStandardSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TraceRef(Ref):
        dest: TraceableSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
