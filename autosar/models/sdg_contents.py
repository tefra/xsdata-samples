from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .admin_data import (
    ReferrableRefConditional,
    Sdg,
)
from .ref import Ref
from .referrable_subtypes_enum import ReferrableSubtypesEnum
from .sd import Sd
from .sdf import Sdf

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SdgContents:
    """
    This meta-class represents the possible contents of a special data
    group.

    It can be an arbitrary mix of references, of primitive special data and
    nested special data groups.

    :ivar choice:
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
        name = "SDG-CONTENTS"

    choice: list[
        SdgContents.SdxRef | ReferrableRefConditional | Sd | Sdg | Sdf
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SDX-REF",
                    "type": ForwardRef("SdgContents.SdxRef"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "SDXF",
                    "type": ReferrableRefConditional,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "SD",
                    "type": Sd,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "SDG",
                    "type": Sdg,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "SDF",
                    "type": Sdf,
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
    class SdxRef(Ref):
        dest: ReferrableSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
