from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .autosar_parameter_ref import AutosarParameterRef
from .autosar_variable_ref import AutosarVariableRef
from .mc_data_instance_subtypes_enum import McDataInstanceSubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SwDataDependencyArgs:
    """
    This element specifies the elements used in a SwDataDependency.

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
        name = "SW-DATA-DEPENDENCY-ARGS"

    choice: list[
        AutosarParameterRef
        | SwDataDependencyArgs.McDataInstanceRef
        | AutosarVariableRef
        | SwDataDependencyArgs.McDataInstanceVarRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AR-PARAMETER",
                    "type": AutosarParameterRef,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MC-DATA-INSTANCE-REF",
                    "type": ForwardRef(
                        "SwDataDependencyArgs.McDataInstanceRef"
                    ),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "AUTOSAR-VARIABLE",
                    "type": AutosarVariableRef,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MC-DATA-INSTANCE-VAR-REF",
                    "type": ForwardRef(
                        "SwDataDependencyArgs.McDataInstanceVarRef"
                    ),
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
    class McDataInstanceRef(Ref):
        dest: McDataInstanceSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class McDataInstanceVarRef(Ref):
        dest: McDataInstanceSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
