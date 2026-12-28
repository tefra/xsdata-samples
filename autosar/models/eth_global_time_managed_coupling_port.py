from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .coupling_port_subtypes_enum import CouplingPortSubtypesEnum
from .global_time_port_role_enum import GlobalTimePortRoleEnum
from .ref import Ref
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EthGlobalTimeManagedCouplingPort:
    """
    Specifies a CouplingPort which is managed by an Ethernet Global Time
    Domain.

    :ivar coupling_port_ref: Defines which CouplingPort is managed by
        this EthGlobalTimeManagedCouplingPort.
    :ivar global_time_port_role: This attribute defines the port
        behavior.
    :ivar global_time_tx_period: This attribute defines the TX period in
        seconds
    :ivar pdelay_latency_threshold: Threshold for calculated Pdelay. If
        a measured Pdelay exceeds pdelayLatencyThreshold, the measured
        Pdelay value is discarded.
    :ivar pdelay_request_period: Defines the period for the pdelay
        request messages.
    :ivar pdelay_resp_and_resp_follow_up_timeout: Timeout value for
        Pdelay_Resp and Pdelay_Resp_Follow_Up after a Pdelay_Req has
        been transmitted resp. a Pdelay_Resp has been received. A value
        of 0 or not defining this attribute deactivates this timeout
        observation.
    :ivar pdelay_response_enabled: Defines whether PDELAY RESPONSE and
        PDELAY RESPONSE FOLLOW UP shall be sent on this CouplingPort.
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
        name = "ETH-GLOBAL-TIME-MANAGED-COUPLING-PORT"

    coupling_port_ref: (
        EthGlobalTimeManagedCouplingPort.CouplingPortRef | None
    ) = field(
        default=None,
        metadata={
            "name": "COUPLING-PORT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    global_time_port_role: GlobalTimePortRoleEnum | None = field(
        default=None,
        metadata={
            "name": "GLOBAL-TIME-PORT-ROLE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    global_time_tx_period: TimeValue | None = field(
        default=None,
        metadata={
            "name": "GLOBAL-TIME-TX-PERIOD",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pdelay_latency_threshold: TimeValue | None = field(
        default=None,
        metadata={
            "name": "PDELAY-LATENCY-THRESHOLD",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pdelay_request_period: TimeValue | None = field(
        default=None,
        metadata={
            "name": "PDELAY-REQUEST-PERIOD",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pdelay_resp_and_resp_follow_up_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "PDELAY-RESP-AND-RESP-FOLLOW-UP-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pdelay_response_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "PDELAY-RESPONSE-ENABLED",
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
    class CouplingPortRef(Ref):
        dest: CouplingPortSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
