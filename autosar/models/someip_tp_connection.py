from __future__ import annotations

from dataclasses import dataclass, field

from .pdu_triggering_ref_conditional import PduTriggeringRefConditional
from .pdu_triggering_subtypes_enum import PduTriggeringSubtypesEnum
from .ref import Ref
from .someip_tp_channel_subtypes_enum import SomeipTpChannelSubtypesEnum
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SomeipTpConnection:
    """
    A connection identifies the sender and the receiver of this particular
    communication.

    The SOME/IP TP module routes a Pdu through this connection.

    :ivar separation_time: Sets the duration of the minimum time in
        seconds the SOME/IP TP module shall wait between the
        transmissions of NPdus.
    :ivar tp_channel_ref: Assignment of configuration properties valid
        for this SomeipTpConnection.
    :ivar tp_concurrent_processing_sdus: Reference to a set of IPdus
        that are used to implement concurrent processing of several
        upper layer IPdus related to one transportPdu by the SOME/IP TP
        segmenter. This property was modified due to atpVariation
        (DirectedAssociationPattern).
    :ivar tp_sdu_ref: Reference to an IPdu that is segmented by the
        SOME/IP Transport Protocol. This reference defines the non
        concurrent processing of that IPdu by the SOME/IP TP segmenter.
        If concurrent processing is required, then
        tpConcurrentProcessingSdu references shall be used.
    :ivar transport_pdu_ref: Reference to the segmented IPdu.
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
        name = "SOMEIP-TP-CONNECTION"

    separation_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "SEPARATION-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_channel_ref: SomeipTpConnection.TpChannelRef | None = field(
        default=None,
        metadata={
            "name": "TP-CHANNEL-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_concurrent_processing_sdus: (
        SomeipTpConnection.TpConcurrentProcessingSdus | None
    ) = field(
        default=None,
        metadata={
            "name": "TP-CONCURRENT-PROCESSING-SDUS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_sdu_ref: SomeipTpConnection.TpSduRef | None = field(
        default=None,
        metadata={
            "name": "TP-SDU-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transport_pdu_ref: SomeipTpConnection.TransportPduRef | None = field(
        default=None,
        metadata={
            "name": "TRANSPORT-PDU-REF",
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
    class TpChannelRef(Ref):
        dest: SomeipTpChannelSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class TpConcurrentProcessingSdus:
        pdu_triggering_ref_conditional: list[PduTriggeringRefConditional] = (
            field(
                default_factory=list,
                metadata={
                    "name": "PDU-TRIGGERING-REF-CONDITIONAL",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )

    @dataclass(kw_only=True)
    class TpSduRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class TransportPduRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
