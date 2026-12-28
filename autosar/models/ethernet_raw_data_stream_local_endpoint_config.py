from __future__ import annotations

from dataclasses import dataclass, field

from .ap_application_endpoint_subtypes_enum import (
    ApApplicationEndpointSubtypesEnum,
)
from .ethernet_communication_connector_subtypes_enum import (
    EthernetCommunicationConnectorSubtypesEnum,
)
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EthernetRawDataStreamLocalEndpointConfig:
    """
    This meta-class has the ability to act as a wrapper for the
    configuration of the remote endpoint in the context of a raw data
    stream mapping.

    :ivar local_comm_connector_ref: This attribute represents the
        CommunicationConnector taken for socket-based data
        communication.
    :ivar local_tcp_port_ref: This aggregation represents the
        configuration of a local TCP port number.
    :ivar local_udp_port_ref: This aggregation represents the
        configuration of a local unicast UDP port number.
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
        name = "ETHERNET-RAW-DATA-STREAM-LOCAL-ENDPOINT-CONFIG"

    local_comm_connector_ref: (
        EthernetRawDataStreamLocalEndpointConfig.LocalCommConnectorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "LOCAL-COMM-CONNECTOR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    local_tcp_port_ref: (
        EthernetRawDataStreamLocalEndpointConfig.LocalTcpPortRef | None
    ) = field(
        default=None,
        metadata={
            "name": "LOCAL-TCP-PORT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    local_udp_port_ref: (
        EthernetRawDataStreamLocalEndpointConfig.LocalUdpPortRef | None
    ) = field(
        default=None,
        metadata={
            "name": "LOCAL-UDP-PORT-REF",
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
    class LocalCommConnectorRef(Ref):
        dest: EthernetCommunicationConnectorSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class LocalTcpPortRef(Ref):
        dest: ApApplicationEndpointSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class LocalUdpPortRef(Ref):
        dest: ApApplicationEndpointSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
