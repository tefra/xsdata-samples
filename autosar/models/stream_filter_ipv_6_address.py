from __future__ import annotations

from dataclasses import dataclass, field

from .ip6_address_string import Ip6AddressString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StreamFilterIpv6Address:
    """
    IPv6 address range definition.

    :ivar ipv_6_address: Filter to match packets with the IPv6 address.
    :ivar ipv_6_address_mask: Filter to match packets with the IPv6
        address range.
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
        name = "STREAM-FILTER-IPV-6-ADDRESS"

    ipv_6_address: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "IPV-6-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ipv_6_address_mask: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "IPV-6-ADDRESS-MASK",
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
