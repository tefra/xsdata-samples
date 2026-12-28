from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DoIpRule:
    """
    Configuration of a generic firewall rule.

    :ivar destination_max_address: Filter to match DoIP messages in
        which the destinationAddress is smaller or equal than
        destinationMaxAddress.
    :ivar destination_min_address: Filter to match DoIP messages in
        which the destinationAddress is greater or equal than
        destinationMinAddress.
    :ivar inverse_protocol_version: Filter to match DoIP messages  in
        which the inverseprotocolVersion in the DoIP header matches.
    :ivar payload_length: Filter to match DoIP messages  in which the
        payloadLength in the DoIP header matches.
    :ivar payload_type: Filter to match DoIP messages  in which the
        payloadType in the DoIP header matches.
    :ivar protocol_version: Filter to match DoIP messages  in which the
        protocolVersion in the DoIP header matches.
    :ivar source_max_address: Filter to match DoIP messages in which the
        sourceAddress is smaller or equal than sourceMaxAddress.
    :ivar source_min_address: Filter to match DoIP messages in which the
        sourceAddress is greater or equal than sourceMinAddress..
    :ivar uds_service: Filter to match DoIP messages that contain the
        udsService.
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
        name = "DO-IP-RULE"

    destination_max_address: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MAX-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_min_address: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MIN-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    inverse_protocol_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "INVERSE-PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    payload_length: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PAYLOAD-LENGTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    payload_type: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PAYLOAD-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    protocol_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_max_address: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SOURCE-MAX-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_min_address: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SOURCE-MIN-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    uds_service: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UDS-SERVICE",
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
