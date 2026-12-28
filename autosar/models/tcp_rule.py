from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TcpRule:
    """
    Configuration of TCP filter rules.

    :ivar checksum_verification: Defines whether checksum verification
        is performed or not.
    :ivar max_destination_port_number: Filter to match packets with the
        maximum destination UDP/TCP port  number.
    :ivar max_source_port_number: Filter to match packets with the
        maximum source UDP/TCP port  number.
    :ivar min_destination_port_number: Filter to match packets with the
        minimum destination UDP/TCP port  number.
    :ivar min_source_port_number: Filter to match packets with the
        minimum source UDP/TCP port  number.
    :ivar number_of_parallel_tcp_sessions: This attribute defines the
        maximal number of TCP Sessions that are allowed to be
        established.
    :ivar state_management_based_on_tcp_flags: This attribute defines
        whether the StateManagement is based on TCP flags or not.
    :ivar timeout_check: This attribute defines the TCP Session timeout
        in seconds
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
        name = "TCP-RULE"

    checksum_verification: Boolean | None = field(
        default=None,
        metadata={
            "name": "CHECKSUM-VERIFICATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_destination_port_number: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-DESTINATION-PORT-NUMBER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_source_port_number: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-SOURCE-PORT-NUMBER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_destination_port_number: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-DESTINATION-PORT-NUMBER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_source_port_number: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-SOURCE-PORT-NUMBER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    number_of_parallel_tcp_sessions: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "NUMBER-OF-PARALLEL-TCP-SESSIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    state_management_based_on_tcp_flags: Boolean | None = field(
        default=None,
        metadata={
            "name": "STATE-MANAGEMENT-BASED-ON-TCP-FLAGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timeout_check: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TIMEOUT-CHECK",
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
