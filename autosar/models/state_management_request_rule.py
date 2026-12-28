from __future__ import annotations

from dataclasses import dataclass, field

from .mode_declaration_in_state_management_state_notification_instance_ref import (
    ModeDeclarationInStateManagementStateNotificationInstanceRef,
)
from .state_management_compare_formula import StateManagementCompareFormula

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StateManagementRequestRule:
    """
    This meta-class represents a rule for deciding about a state change.

    :ivar formula: This aggregation represents the definition of the
        formula for the StateManagementRequestRule
    :ivar next_state_iref: This reference identifies the state to be
        switched to if the condition is fulfilled.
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
        name = "STATE-MANAGEMENT-REQUEST-RULE"

    formula: StateManagementCompareFormula | None = field(
        default=None,
        metadata={
            "name": "FORMULA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    next_state_iref: (
        ModeDeclarationInStateManagementStateNotificationInstanceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "NEXT-STATE-IREF",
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
