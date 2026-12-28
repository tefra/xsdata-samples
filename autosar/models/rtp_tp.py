from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger
from .tcp_tp import TcpTp
from .udp_tp import UdpTp

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class RtpTp:
    """
    RTP over UDP or over TCP as transport protocol.

    :ivar ssrc: Synchronization source identifier uniquely identifies
        the source of a stream. The synchronization sources within the
        same RTP session will be unique.
    :ivar tcp_udp_config: Tcp or Udp Configuration.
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
        name = "RTP-TP"

    ssrc: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SSRC",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_udp_config: RtpTp.TcpUdpConfig | None = field(
        default=None,
        metadata={
            "name": "TCP-UDP-CONFIG",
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
    class TcpUdpConfig:
        tcp_tp_or_udp_tp: TcpTp | UdpTp | None = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "TCP-TP",
                        "type": TcpTp,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "UDP-TP",
                        "type": UdpTp,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
