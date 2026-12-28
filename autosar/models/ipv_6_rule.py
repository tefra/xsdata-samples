from __future__ import annotations

from dataclasses import dataclass, field

from .icmp_rule import IcmpRule
from .ip6_address_string import Ip6AddressString
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class Ipv6Rule:
    """
    Configuration of filter rules on IPv6 level.

    :ivar destination_ip_address: Filter to match packets with the
        destination IPv6 address.
    :ivar destination_network_mask: Filter to match packets with the
        destination IPv6 address range. The destinationIpAddress with
        the destinationNetworkMask defines the MAC address range.
    :ivar flow_label: Filter to match packets with a defined flow label.
    :ivar hop_limit: Filter to match packets with a minimum hop limit.
    :ivar icmp_rule: Configuration of filter rules for ICMP (Internet
        Control Message Protocol).
    :ivar next_header: Filter to match packets with a defined type of an
        extension header.
    :ivar source_ip_address: Filter to match packets with the source
        IPv6 address.
    :ivar source_network_mask: Filter to match packets with the source
        IPv6 address range. The sourceIpAddress with the
        sourceNetworkMask defines the IP address range.
    :ivar traffic_class: Filter to match packets with a defined traffic
        class or priority.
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
        name = "IPV-6-RULE"

    destination_ip_address: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-IP-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_network_mask: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-NETWORK-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    flow_label: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "FLOW-LABEL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    hop_limit: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "HOP-LIMIT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    icmp_rule: IcmpRule | None = field(
        default=None,
        metadata={
            "name": "ICMP-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    next_header: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "NEXT-HEADER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_ip_address: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "SOURCE-IP-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_network_mask: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "SOURCE-NETWORK-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    traffic_class: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TRAFFIC-CLASS",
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
