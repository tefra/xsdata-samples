from __future__ import annotations

from dataclasses import dataclass, field

from .function_group_state_in_function_group_set_instance_ref import (
    FunctionGroupStateInFunctionGroupSetInstanceRef,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class FunctionGroupPhmStateReference:
    """
    Function Group state dependency.

    :ivar function_group_state_iref: This represent the applicable
        functionGroupState.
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
        name = "FUNCTION-GROUP-PHM-STATE-REFERENCE"

    function_group_state_iref: (
        FunctionGroupStateInFunctionGroupSetInstanceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "FUNCTION-GROUP-STATE-IREF",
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
