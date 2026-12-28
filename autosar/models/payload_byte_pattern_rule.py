from __future__ import annotations

from dataclasses import dataclass, field

from .payload_byte_pattern_rule_part import PayloadBytePatternRulePart

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class PayloadBytePatternRule:
    """
    Configuration of a generic firewall rule that defines the individual
    bytes of a message that shall match.

    :ivar payload_byte_pattern_rule_parts: Configuration of bytes in the
        message,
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
        name = "PAYLOAD-BYTE-PATTERN-RULE"

    payload_byte_pattern_rule_parts: (
        PayloadBytePatternRule.PayloadBytePatternRuleParts | None
    ) = field(
        default=None,
        metadata={
            "name": "PAYLOAD-BYTE-PATTERN-RULE-PARTS",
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
    class PayloadBytePatternRuleParts:
        payload_byte_pattern_rule_part: list[PayloadBytePatternRulePart] = (
            field(
                default_factory=list,
                metadata={
                    "name": "PAYLOAD-BYTE-PATTERN-RULE-PART",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
