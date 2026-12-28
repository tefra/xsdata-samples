from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .ref import Ref
from .sw_record_layout_group import SwRecordLayoutGroup
from .sw_record_layout_subtypes_enum import SwRecordLayoutSubtypesEnum
from .sw_record_layout_v import SwRecordLayoutV

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SwRecordLayoutGroupContent:
    """
    This is the contents of a RecordLayout which is inserted for every
    iteration.

    Note that since this is atpMixed, multiple properties can be inserted
    for each iteration.

    :ivar
        sw_record_layout_ref_or_sw_record_layout_v_or_sw_record_layout_group:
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
        name = "SW-RECORD-LAYOUT-GROUP-CONTENT"

    sw_record_layout_ref_or_sw_record_layout_v_or_sw_record_layout_group: list[
        SwRecordLayoutGroupContent.SwRecordLayoutRef
        | SwRecordLayoutV
        | SwRecordLayoutGroup
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SW-RECORD-LAYOUT-REF",
                    "type": ForwardRef(
                        "SwRecordLayoutGroupContent.SwRecordLayoutRef"
                    ),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "SW-RECORD-LAYOUT-V",
                    "type": SwRecordLayoutV,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "SW-RECORD-LAYOUT-GROUP",
                    "type": SwRecordLayoutGroup,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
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
    class SwRecordLayoutRef(Ref):
        dest: SwRecordLayoutSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
