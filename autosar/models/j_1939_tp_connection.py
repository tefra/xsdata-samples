from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .boolean import Boolean
from .i_pdu_subtypes_enum import IPduSubtypesEnum
from .j_1939_tp_node_subtypes_enum import J1939TpNodeSubtypesEnum
from .j_1939_tp_pg import J1939TpPg
from .j_1939_tp_protocol_type_enum import J1939TpProtocolTypeEnum
from .n_pdu_subtypes_enum import NPduSubtypesEnum
from .positive_integer import PositiveInteger
from .ref import Ref
from .time_value import TimeValue
from .tp_connection_ident import TpConnectionIdent

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class J1939TpConnection:
    """
    A J1939TpConnection represents an internal path for the transmission or
    reception of a Pdu via J1939Tp and describes the sender and the
    receiver of this particular communication.

    The J1939Tp module routes a Pdu (J1939 PGN) through the connection.

    :ivar ident: This adds the ability to become referrable to
        TpConnection.
    :ivar accept_variable_da: The TP message is accepted independently
        of the actually used destination address (DA). Otherwise, only
        the destination address configured as receiver.tpAddress is
        accepted. Only derived for the receiving ECU.
    :ivar accept_variable_sa: The TP message is accepted independently
        of the actually used source address (SA). Otherwise, only the
        source address configured as transmitter.tpAddress is accepted.
        Only derived for the receiving ECU.
    :ivar bam_timing: Timing of TP.DT frames of a BAM transmission.
        Range 10ms to 50ms, if not configured 50ms are assumed. Relevant
        for tpProtocolTypes bam, bam_cmdt, fd_bam, and fd_bam_cmdt.
    :ivar broadcast: BAM (Broadcast Announce Message) is a broadcast
        protocol. If this attribute is set to true broadcast is used.
        Since address FF is the only broadcast address, there's no
        reason to configure it.
    :ivar buffer_ratio: Defines usage of available data for dynamic
        block size calculation when protocol retry is enabled. This
        attribute describes in percent of available buffer that shall be
        used for retry.
    :ivar cancellation: Enable support for Tx/Rx cancellation.
    :ivar data_pdu_ref: Data Message (TP.DT) used by CMDT and BAM.

        The DataNPdu has a fixed length of 8 bytes.
    :ivar direct_pdu_ref: Please note that this reference is deprecated
        and will be removed in the future. This reference is replaced by
        the J1939TpPg.directPdu reference.

        Old description: In case of variable length IPdus (with system
        signals of variable length), an additional NPdu (with the PGN in
        the CAN ID) is used for messages with up to 8 bytes.
    :ivar dynamic_bs: Enable support for dynamic block size calculation.
    :ivar flow_control_pdu_refs: Reference to the Command NPdus (TP.CM)
        that are used in the CMDT (Connection Mode Data Transfer) in
        both directions.

        BAM uses one TP.CM (Transport Protocol Command).

        The flowControlNPdu has a fixed length of 8 bytes.

        Please note that the role name "flowControlIPdu" is misleading
        and is kept for backward compatibilty reasons.
    :ivar max_bs: Set maximum block size (number of packets in
        TP.CM_CTS).
    :ivar max_exp_bs: Set maximum for expected block size (maximum
        number of packets in TP.CM_RTS).
    :ivar receiver_refs: The target of the TP connection.
    :ivar retry: Enable support for protocol retry.
    :ivar tp_pgs: J1939 messages (parameter groups, PGs) that can be
        transferred via this connection.
    :ivar tp_protocol_type: Protocol type used by the J1939TpConnection
    :ivar tp_sdu_refs: Please note that this reference is deprecated and
        will be removed in the future. This reference is replaced by the
        J1939TpPg.tpSdu reference.

        Old description: Reference to IPdus that are segmented by the
        Transport Protocol.

        To support the low-level routing of NPdu's the NPdu is a
        specialization of an IPdu. More details can be found in the NPdu
        class description. Nevertheless the J1939TpConnection must not
        reference a NPdu with this tpSdu reference.
    :ivar transmitter_ref: The source of the TP connection.
    :ivar tx_pdu_priority: If configured, TP.CM and TP.DT frames shall
        be sent with this priority instead of the default priority 7.
        Range 0 to 7.
    :ivar use_variable_da: The TP message is sent with variable
        destination address (DA). Otherwise, the destination address
        configured as receiver.tpAddress is always used. Only derived
        for the transmitting ECU.
    :ivar use_variable_sa: The TP message is sent with variable source
        address (SA). Otherwise, the source address configured as
        transmitter.tpAddress is always used. Only derived for the
        transmitting ECU.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        J1939TpConfig.tpConnection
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
        name = "J-1939-TP-CONNECTION"

    ident: TpConnectionIdent | None = field(
        default=None,
        metadata={
            "name": "IDENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    accept_variable_da: Boolean | None = field(
        default=None,
        metadata={
            "name": "ACCEPT-VARIABLE-DA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    accept_variable_sa: Boolean | None = field(
        default=None,
        metadata={
            "name": "ACCEPT-VARIABLE-SA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    bam_timing: TimeValue | None = field(
        default=None,
        metadata={
            "name": "BAM-TIMING",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    broadcast: Boolean | None = field(
        default=None,
        metadata={
            "name": "BROADCAST",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    buffer_ratio: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "BUFFER-RATIO",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    cancellation: Boolean | None = field(
        default=None,
        metadata={
            "name": "CANCELLATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_pdu_ref: J1939TpConnection.DataPduRef | None = field(
        default=None,
        metadata={
            "name": "DATA-PDU-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    direct_pdu_ref: J1939TpConnection.DirectPduRef | None = field(
        default=None,
        metadata={
            "name": "DIRECT-PDU-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dynamic_bs: Boolean | None = field(
        default=None,
        metadata={
            "name": "DYNAMIC-BS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    flow_control_pdu_refs: J1939TpConnection.FlowControlPduRefs | None = field(
        default=None,
        metadata={
            "name": "FLOW-CONTROL-PDU-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_bs: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-BS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_exp_bs: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-EXP-BS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    receiver_refs: J1939TpConnection.ReceiverRefs | None = field(
        default=None,
        metadata={
            "name": "RECEIVER-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    retry: Boolean | None = field(
        default=None,
        metadata={
            "name": "RETRY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_pgs: J1939TpConnection.TpPgs | None = field(
        default=None,
        metadata={
            "name": "TP-PGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_protocol_type: J1939TpProtocolTypeEnum | None = field(
        default=None,
        metadata={
            "name": "TP-PROTOCOL-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_sdu_refs: J1939TpConnection.TpSduRefs | None = field(
        default=None,
        metadata={
            "name": "TP-SDU-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transmitter_ref: J1939TpConnection.TransmitterRef | None = field(
        default=None,
        metadata={
            "name": "TRANSMITTER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tx_pdu_priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TX-PDU-PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    use_variable_da: Boolean | None = field(
        default=None,
        metadata={
            "name": "USE-VARIABLE-DA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    use_variable_sa: Boolean | None = field(
        default=None,
        metadata={
            "name": "USE-VARIABLE-SA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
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
    class DataPduRef(Ref):
        dest: NPduSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DirectPduRef(Ref):
        dest: NPduSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class FlowControlPduRefs:
        flow_control_pdu_ref: list[
            J1939TpConnection.FlowControlPduRefs.FlowControlPduRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "FLOW-CONTROL-PDU-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
                "max_occurs": 2,
            },
        )

        @dataclass(kw_only=True)
        class FlowControlPduRef(Ref):
            dest: NPduSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class ReceiverRefs:
        receiver_ref: list[J1939TpConnection.ReceiverRefs.ReceiverRef] = field(
            default_factory=list,
            metadata={
                "name": "RECEIVER-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class ReceiverRef(Ref):
            dest: J1939TpNodeSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TpPgs:
        j_1939_tp_pg: list[J1939TpPg] = field(
            default_factory=list,
            metadata={
                "name": "J-1939-TP-PG",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TpSduRefs:
        tp_sdu_ref: list[J1939TpConnection.TpSduRefs.TpSduRef] = field(
            default_factory=list,
            metadata={
                "name": "TP-SDU-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class TpSduRef(Ref):
            dest: IPduSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TransmitterRef(Ref):
        dest: J1939TpNodeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
