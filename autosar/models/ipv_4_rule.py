from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .icmp_rule import IcmpRule
from .ip4_address_string import Ip4AddressString
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class Ipv4Rule:
    """
    Configuration of filter rules on IPv4 level.

    :ivar checksum_verification: Defines whether a Ipv4 header checksum
        verification is performed or not.
    :ivar destination_ip_address: Filter to match packets with the
        destination IPv4 address.
    :ivar destination_network_mask: Filter to match packets with the
        destination IPv4 address range. The destinationIpAddress with
        the destinationNetworkMask defines the IP address range.
    :ivar differentiated_service_code_point: Filter to match packets
        with a DSCP value.
    :ivar do_not_fragment: Filter to match packets that have the
        doNotFragment bit in the Header set.
    :ivar explicit_congestion_notification: Filter to match packets with
        a ECN code point.
    :ivar icmp_rule: Configuration of filter rules for ICMP (Internet
        Control Message Protocol).
    :ivar internet_header_length: Filter to match packets with a minimum
        ipv4 header length.
    :ivar more_fragments: Filter to match packets that have the
        moreFragments flag in the Header set.
    :ivar protocol: Filter to match packets with a IP protocol number .
    :ivar source_ip_address: Filter to match packets with the source
        IPv4 address.
    :ivar source_network_mask: Filter to match packets with the source
        IPv4 address range. The sourceIpAddress with the
        sourceNetworkMask defines the IP address range.
    :ivar ttl_max: Filter to match packets with a maximum ttl value
        (TimeToLive defines the lifetime of data on the network).
    :ivar ttl_min: Filter to match packets with a minimum ttl value
        (TimeToLive defines the lifetime of data on the network).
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
        name = "IPV-4-RULE"

    checksum_verification: Boolean | None = field(
        default=None,
        metadata={
            "name": "CHECKSUM-VERIFICATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_ip_address: Ip4AddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-IP-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_network_mask: Ip4AddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-NETWORK-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    differentiated_service_code_point: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DIFFERENTIATED-SERVICE-CODE-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    do_not_fragment: Boolean | None = field(
        default=None,
        metadata={
            "name": "DO-NOT-FRAGMENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    explicit_congestion_notification: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "EXPLICIT-CONGESTION-NOTIFICATION",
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
    internet_header_length: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "INTERNET-HEADER-LENGTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    more_fragments: Boolean | None = field(
        default=None,
        metadata={
            "name": "MORE-FRAGMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    protocol: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PROTOCOL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_ip_address: Ip4AddressString | None = field(
        default=None,
        metadata={
            "name": "SOURCE-IP-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_network_mask: Ip4AddressString | None = field(
        default=None,
        metadata={
            "name": "SOURCE-NETWORK-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ttl_max: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TTL-MAX",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ttl_min: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TTL-MIN",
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
