from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger
from .rx_identifier_range import RxIdentifierRange

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CanXlNmNodeProps:
    """
    Definition of CAN attributes in the context of CanXL usage on the
    adaptive platform.

    :ivar can_nm_tx_can_id: This attribute is used to define the
        identifier the CAN NM frame shall use on the CAN network.
    :ivar rx_identifier_range: Optional definition of a CanId range.
    :ivar rx_mask: Identifier mask which denotes the relevant bits in
        the CAN Identifier. Together with the identifier, this parameter
        defines a CAN identifier range.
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
        name = "CAN-XL-NM-NODE-PROPS"

    can_nm_tx_can_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "CAN-NM-TX-CAN-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    rx_identifier_range: RxIdentifierRange | None = field(
        default=None,
        metadata={
            "name": "RX-IDENTIFIER-RANGE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    rx_mask: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "RX-MASK",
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
