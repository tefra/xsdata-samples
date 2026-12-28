from __future__ import annotations

from dataclasses import dataclass, field

from .ip4_address_string import Ip4AddressString
from .ip6_address_string import Ip6AddressString
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SovdGatewayLocalEndpointTcpConfig:
    """
    This meta-class provides the ability to define the TCP configuration of
    a local endpoint for external communication of an SOVD gateway.

    :ivar ipv_4_address: This attribute represents the IPv4 address for
        the case that IPv4 is used for communication between the SOVD
        gateway and a client.
    :ivar ipv_6_address: This attribute represents the IPv6 address for
        the case that IPv6 is used for communication between the SOVD
        gateway and a client.
    :ivar udp_port: This attribute describes the port number of the port
        used for UDP communication.
    :ivar tcp_port: This attribute describes the port number of the port
        used for TCP communication.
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
        name = "SOVD-GATEWAY-LOCAL-ENDPOINT-TCP-CONFIG"

    ipv_4_address: Ip4AddressString | None = field(
        default=None,
        metadata={
            "name": "IPV-4-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ipv_6_address: Ip6AddressString | None = field(
        default=None,
        metadata={
            "name": "IPV-6-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    udp_port: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UDP-PORT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_port: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TCP-PORT",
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
