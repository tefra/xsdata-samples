from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .aggregation_condition import AggregationCondition
from .primitive_attribute_condition import PrimitiveAttributeCondition
from .reference_condition import ReferenceCondition
from .textual_condition import TextualCondition

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class InvertCondition:
    """
    inverts the nested condition.

    :ivar condition: The inverted condition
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
        name = "INVERT-CONDITION"

    condition: InvertCondition.Condition | None = field(
        default=None,
        metadata={
            "name": "CONDITION",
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
    class Condition:
        choice: (
            AggregationCondition
            | InvertCondition
            | PrimitiveAttributeCondition
            | ReferenceCondition
            | TextualCondition
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AGGREGATION-CONDITION",
                        "type": AggregationCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "INVERT-CONDITION",
                        "type": ForwardRef("InvertCondition"),
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PRIMITIVE-ATTRIBUTE-CONDITION",
                        "type": PrimitiveAttributeCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "REFERENCE-CONDITION",
                        "type": ReferenceCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TEXTUAL-CONDITION",
                        "type": TextualCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
