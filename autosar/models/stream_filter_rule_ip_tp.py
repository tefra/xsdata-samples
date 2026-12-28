from __future__ import annotations

from dataclasses import dataclass, field

from .stream_filter_ipv_4_address import StreamFilterIpv4Address
from .stream_filter_ipv_6_address import StreamFilterIpv6Address
from .stream_filter_port_range import StreamFilterPortRange

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StreamFilterRuleIpTp:
    """
    Configuration of filter rules for IP and TP.

    :ivar destination_ipv_4_address: Filter to match packets with the
        destination IPv4 address range.
    :ivar destination_ipv_6_address: Filter to match packets with the
        destination IPv6 address range.
    :ivar destination_ports: Filter to match packets with the set of
        destination UDP/TCP port ranges.
    :ivar source_ipv_4_address: Filter to match packets with the source
        IPv4 address range.
    :ivar source_ipv_6_address: Filter to match packets with the source
        IPv6 address range.
    :ivar source_ports: Filter to match packets with the set of source
        UDP/TCP port ranges.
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
        name = "STREAM-FILTER-RULE-IP-TP"

    destination_ipv_4_address: StreamFilterIpv4Address | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-IPV-4-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_ipv_6_address: StreamFilterIpv6Address | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-IPV-6-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_ports: StreamFilterRuleIpTp.DestinationPorts | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-PORTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_ipv_4_address: StreamFilterIpv4Address | None = field(
        default=None,
        metadata={
            "name": "SOURCE-IPV-4-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_ipv_6_address: StreamFilterIpv6Address | None = field(
        default=None,
        metadata={
            "name": "SOURCE-IPV-6-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_ports: StreamFilterRuleIpTp.SourcePorts | None = field(
        default=None,
        metadata={
            "name": "SOURCE-PORTS",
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
    class DestinationPorts:
        stream_filter_port_range: list[StreamFilterPortRange] = field(
            default_factory=list,
            metadata={
                "name": "STREAM-FILTER-PORT-RANGE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SourcePorts:
        stream_filter_port_range: list[StreamFilterPortRange] = field(
            default_factory=list,
            metadata={
                "name": "STREAM-FILTER-PORT-RANGE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
