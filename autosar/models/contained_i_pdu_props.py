from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .contained_i_pdu_collection_semantics_enum import (
    ContainedIPduCollectionSemanticsEnum,
)
from .pdu_collection_trigger_enum import PduCollectionTriggerEnum
from .pdu_triggering_subtypes_enum import PduTriggeringSubtypesEnum
from .positive_integer import PositiveInteger
from .ref import Ref
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ContainedIPduProps:
    """
    Defines the aspects of an IPdu which can be collected inside a
    ContainerIPdu.

    :ivar collection_semantics: Defines whether this ContainedIPdu shall
        be collected using a last-is-best or queued semantics.
    :ivar contained_pdu_triggering_ref: Reference to Pdu for which the
        ContainedIPduProps are valid.
    :ivar header_id_long_header: Defines the header id this IPdu shall
        have in case this IPdu is put inside a ContainerIPdu with
        headerType = longHeader.
    :ivar header_id_short_header: Defines the header id this IPdu shall
        have in case this IPdu is put inside a ContainerIPdu with
        headerType = shortHeader.
    :ivar j_1939_requestable: Contained I-PDU can be triggered by the
        J1939 request message.
    :ivar offset: Byte offset that describes the location of the
        ContainedPdu in the ContainerPdu if no header is used.
    :ivar priority: Defines a priority of a ContainedTxPdu. 255
        represents the lowest priority and 0 represent the highest
        priority.
    :ivar timeout: Defines an IPdu specific sender timeout which adapts
        the ContainerIPdu transmission timer when this containedIPdu is
        put inside the ContainerIPdu:

        * f the ContainerIPdu transmission timer is already running, and
          the transmission timer value is greater than
          ContainedIPduProps.timeout, then the transmission timer value
          is reduced to ContainedIPduProps.timeout.
        * If the ContainerIPdu transmission timer is already running,
          and the transmission timer value is less than or equal to
          ContainedIPduProps.timeout, then the transmission timer value
          is not changed.
        * If the ContainerIPdu transmission timer is not running, then
          the transmission timer value is set to
          ContainedIPduProps.timeout.

        This attribute is ignored on receiver side.
    :ivar trigger: Defines whether this IPdu does trigger the sending of
        the ContainerIPdu. This attribute is ignored on receiver side.
    :ivar update_indication_bit_position: The updateIndicationBit
        specifies the bit location of ContainedIPdu Update-Bit in the
        Container PDU. It indicates to the receivers that the
        ContainedIPdu in the ContainerIPdu was updated.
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
        name = "CONTAINED-I-PDU-PROPS"

    collection_semantics: ContainedIPduCollectionSemanticsEnum | None = field(
        default=None,
        metadata={
            "name": "COLLECTION-SEMANTICS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    contained_pdu_triggering_ref: (
        ContainedIPduProps.ContainedPduTriggeringRef | None
    ) = field(
        default=None,
        metadata={
            "name": "CONTAINED-PDU-TRIGGERING-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    header_id_long_header: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "HEADER-ID-LONG-HEADER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    header_id_short_header: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "HEADER-ID-SHORT-HEADER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    j_1939_requestable: Boolean | None = field(
        default=None,
        metadata={
            "name": "J-1939-REQUESTABLE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    offset: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "OFFSET",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    trigger: PduCollectionTriggerEnum | None = field(
        default=None,
        metadata={
            "name": "TRIGGER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    update_indication_bit_position: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UPDATE-INDICATION-BIT-POSITION",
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
    class ContainedPduTriggeringRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
