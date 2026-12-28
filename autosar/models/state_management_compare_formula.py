from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .state_management_error_compare_rule import (
    StateManagementErrorCompareRule,
)
from .state_management_trigger_compare_rule import (
    StateManagementTriggerCompareRule,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StateManagementCompareFormula:
    """
    A StateManagementCompareFormula embodies the computation instruction
    that is to be evaluated at runtime to determine if the aggregating
    request rule yields true or false.

    The formula itself consists of parts which are combined by the logical
    operations specified by StateManagementCompareFormula .op.

    :ivar parts: This aggregation represents the collection of formula
        parts that can be combined by logical operators.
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
        name = "STATE-MANAGEMENT-COMPARE-FORMULA"

    parts: StateManagementCompareFormula.Parts | None = field(
        default=None,
        metadata={
            "name": "PARTS",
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
    class Parts:
        state_management_compare_formula_or_state_management_error_compare_rule_or_state_management_trigger_compare_rule: list[
            StateManagementCompareFormula
            | StateManagementErrorCompareRule
            | StateManagementTriggerCompareRule
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "STATE-MANAGEMENT-COMPARE-FORMULA",
                        "type": ForwardRef("StateManagementCompareFormula"),
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-ERROR-COMPARE-RULE",
                        "type": StateManagementErrorCompareRule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-TRIGGER-COMPARE-RULE",
                        "type": StateManagementTriggerCompareRule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
