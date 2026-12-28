from __future__ import annotations

from dataclasses import dataclass, field

from .raw_data_stream_ethernet_tcp_udp_credentials import (
    RawDataStreamEthernetTcpUdpCredentials,
)
from .raw_data_stream_ethernet_udp_credentials import (
    RawDataStreamEthernetUdpCredentials,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EthernetRawDataStreamRemoteServerConfig:
    """
    This meta-class has the ability to act as a wrapper for the
    configuration of the remote server in the context of a raw data stream
    client mapping.

    :ivar multicast_credentials: This aggregation represents the
        configuration of multicast credentials for communication with a
        remote raw data stream server.
    :ivar unicast_credentials: This meta-class represents the ability to
        map a server PortPrototype to a Ethernet-based communication
        channel.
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
        name = "ETHERNET-RAW-DATA-STREAM-REMOTE-SERVER-CONFIG"

    multicast_credentials: RawDataStreamEthernetUdpCredentials | None = field(
        default=None,
        metadata={
            "name": "MULTICAST-CREDENTIALS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    unicast_credentials: RawDataStreamEthernetTcpUdpCredentials | None = field(
        default=None,
        metadata={
            "name": "UNICAST-CREDENTIALS",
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
