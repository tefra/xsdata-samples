from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SomeipProtocolRule:
    """
    Configuration of SOME/IP firewall rules.

    :ivar client_id: Filter for SOME/IP messages in which the clientId
        in the SOME/IP header matches.
    :ivar length_verification: Defines whether length verification is
        performed or not.
    :ivar major_version: Filter for SOME/IP messages in which the
        majorVersion  in the SOME/IP header matches.
    :ivar message_type: Filter for SOME/IP messages in which the
        messageType in the SOME/IP header matches.
    :ivar method_id: Filter for SOME/IP messages in which the methodId
        in the SOME/IP header matches.
    :ivar protocol_version: Filter for SOME/IP messages in which the
        protocolVersion  in the SOME/IP header matches.
    :ivar return_code: Filter for SOME/IP messages in which the
        returnCode  in the SOME/IP header matches.
    :ivar service_interface_id: Filter for SOME/IP messages in which the
        serviceInterfaceId in the SOME/IP header matches.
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
        name = "SOMEIP-PROTOCOL-RULE"

    client_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "CLIENT-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    length_verification: Boolean | None = field(
        default=None,
        metadata={
            "name": "LENGTH-VERIFICATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    major_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAJOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    message_type: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MESSAGE-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "METHOD-ID",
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
    return_code: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "RETURN-CODE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_interface_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SERVICE-INTERFACE-ID",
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
