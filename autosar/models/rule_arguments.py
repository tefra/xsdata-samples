from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .numerical_or_text import NumericalOrText
from .numerical_value import NumericalValue
from .numerical_value_variation_point import NumericalValueVariationPoint
from .verbatim_string import VerbatimString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class RuleArguments:
    """
    This represents the arguments for a rule-based value specification.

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
        name = "RULE-ARGUMENTS"

    choice: list[
        NumericalValue
        | NumericalValueVariationPoint
        | VerbatimString
        | NumericalOrText
        | VariationPoint
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "V",
                    "type": NumericalValue,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VF",
                    "type": NumericalValueVariationPoint,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VT",
                    "type": VerbatimString,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VTF",
                    "type": NumericalOrText,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VARIATION-POINT",
                    "type": VariationPoint,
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
