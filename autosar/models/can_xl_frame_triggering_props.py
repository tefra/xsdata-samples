from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CanXlFrameTriggeringProps:
    """
    This element indicates the frame being CAN XL and contains further CAN
    XL specific attributes.

    :ivar acceptance_field: Acceptance field of a CAN XL message.
    :ivar priority_id: Priority ID of a CAN XL message.
    :ivar sdu_type: SDU type of a CAN XL message.
    :ivar vcid: Virtual CAN network ID of a CAN XL message.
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
        name = "CAN-XL-FRAME-TRIGGERING-PROPS"

    acceptance_field: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "ACCEPTANCE-FIELD",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    priority_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PRIORITY-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sdu_type: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SDU-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vcid: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VCID",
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
