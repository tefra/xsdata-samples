from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .boolean import Boolean
from .category_string import CategoryString
from .communication_direction_type import CommunicationDirectionType
from .global_time_domain_ref_conditional import GlobalTimeDomainRefConditional
from .identifier import Identifier
from .ieee_1722_tp_aaf_aes_3_data_type_enum import (
    Ieee1722TpAafAes3DataTypeEnum,
)
from .ieee_1722_tp_aaf_format_enum import Ieee1722TpAafFormatEnum
from .ieee_1722_tp_aaf_nominal_rate_enum import Ieee1722TpAafNominalRateEnum
from .mac_address_string import MacAddressString
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .pdu_triggering_subtypes_enum import PduTriggeringSubtypesEnum
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class Ieee1722TpAafConnection:
    """
    AV IEEE1722Tp AAF connection.

    :ivar short_name: This specifies an identifying shortName for the
        object. It needs to be unique within its context and is intended
        for humans but even more for technical reference.
    :ivar short_name_fragments: This specifies how the
        Referrable.shortName is composed of several shortNameFragments.
    :ivar long_name: This specifies the long name of the object. Long
        name is targeted to human readers and acts like a headline.
    :ivar desc: This represents a general but brief (one paragraph)
        description what the object in question is about. It is only one
        paragraph! Desc is intended to be collected into overview
        tables. This property helps a human reader to identify the
        object in question.

        More elaborate documentation, (in particular how the object is
        built or used) should go to "introduction".
    :ivar category: The category is a keyword that specializes the
        semantics of the Identifiable. It affects the expected existence
        of attributes and the applicability of constraints.
    :ivar admin_data: This represents the administrative data for the
        identifiable object.
    :ivar introduction: This represents more information about how the
        object in question is built or is used. Therefore it is a
        DocumentationBlock.
    :ivar annotations: Possibility to provide additional notes while
        defining a model element (e.g. the ECU Configuration Parameter
        Values). These are not intended as documentation but are mere
        design notes.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for: ARPackage.element Not
        Applicable for:
        DiagnosticMasterToSlaveEventMappingSet.masterToSlaveEventMapping
        Not Applicable for: FlexrayArTpChannel.pduPool
    :ivar communication_direction: Communication Direction of the
        IEEE1722TpConnection.
    :ivar destination_mac_address: Optional definition of the
        destination MAC address for this stream. If no given then
        macAddressStreamId is used as destination MAC address.
    :ivar global_time_domains: Reference to the GlobalTimeDomain this
        IEEE1722TpConnection shall be synchronized with. This property
        was modified due to atpVariation (DirectedAssociationPattern).
    :ivar mac_address_stream_id: MAC Address part of the Stream Id.
    :ivar pdu_ref: Reference to the lower layer Pdu used for the
        IEEE1722Tp protocol transport.
    :ivar unique_stream_id: Unique Id part of the Stream Id.
    :ivar version: Version of the IEEE1722TP stream.
    :ivar vlan_priority: Optional definition of the VLAN priority for
        this stream.
    :ivar max_transit_time: Defines the time offset that is added to the
        current time at the producer in order to get the "presentation
        time" (in seconds) when content shall be presented at the
        consumers.
    :ivar sdu_refs: Reference to the upper layer Sdu used for the
        transport of the payload of the IEEE1722Tp.
    :ivar aaf_aes_3_data_type: Definition of the AAF AES3 stream
        aes3_data_type reference.
    :ivar aaf_format: Definition of the AAF stream format.
    :ivar aaf_nominal_rate: Definition of the AAF stream nominal sample
        / frame rate.

        For an AAF PCM stream this is the nominal sample rate.

        For an AAF AES3 stream this is the nominal frame rate.
    :ivar aes_3_data_type_h: Definition of the AAF AES3 aes3_data_type_h
        default value.
    :ivar aes_3_data_type_l: Definition of the AAF AES3 aes3_data_type_l
        default value.
    :ivar channels_per_frame: Definition of the AAF PCM stream
        channels_per_frame.

        e.g. 1: mono, 2: stereo, 8: 7.1 multicannel
    :ivar event_default_value: Definition of a value to be used for the
        4-bit "evt" field.
    :ivar pcm_bit_depth: Definition of the AAF PCM stream bit_depth.

        e.g. 16, 24, 32.
    :ivar sparse_timestamp_enabled: Defines whether the "sp" (sparse
        timestamp) shall be enabled.

        false: Normal operation, timestamp in every AAF AVTPDU

        true: Sparse mode, timestamp in every eighth AAF AVTPDU
    :ivar streams_per_frame: AAF AES3 stream streams_per_frame.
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
    :ivar uuid: The purpose of this attribute is to provide a globally
        unique identifier for an instance of a meta-class. The values of
        this attribute should be globally unique strings prefixed by the
        type of identifier. For example, to include a DCE UUID as
        defined by The Open Group, the UUID would be preceded by "DCE:".
        The values of this attribute may be used to support merging of
        different AUTOSAR models. The form of the UUID (Universally
        Unique Identifier) is taken from a standard defined by the Open
        Group (was Open Software Foundation). This standard is widely
        used, including by Microsoft for COM (GUIDs) and by many
        companies for DCE, which is based on CORBA. The method for
        generating these 128-bit IDs is published in the standard and
        the effectiveness and uniqueness of the IDs is not in practice
        disputed. If the id namespace is omitted, DCE is assumed. An
        example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid
        attribute has no semantic meaning for an AUTOSAR model and there
        is no requirement for AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "IEEE-1722-TP-AAF-CONNECTION"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: Ieee1722TpAafConnection.ShortNameFragments | None = (
        field(
            default=None,
            metadata={
                "name": "SHORT-NAME-FRAGMENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    long_name: MultilanguageLongName | None = field(
        default=None,
        metadata={
            "name": "LONG-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    desc: MultiLanguageOverviewParagraph | None = field(
        default=None,
        metadata={
            "name": "DESC",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    category: CategoryString | None = field(
        default=None,
        metadata={
            "name": "CATEGORY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    admin_data: AdminData | None = field(
        default=None,
        metadata={
            "name": "ADMIN-DATA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    introduction: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "INTRODUCTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    annotations: Ieee1722TpAafConnection.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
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
    communication_direction: CommunicationDirectionType | None = field(
        default=None,
        metadata={
            "name": "COMMUNICATION-DIRECTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_mac_address: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MAC-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    global_time_domains: Ieee1722TpAafConnection.GlobalTimeDomains | None = (
        field(
            default=None,
            metadata={
                "name": "GLOBAL-TIME-DOMAINS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    mac_address_stream_id: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "MAC-ADDRESS-STREAM-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pdu_ref: Ieee1722TpAafConnection.PduRef | None = field(
        default=None,
        metadata={
            "name": "PDU-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    unique_stream_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UNIQUE-STREAM-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vlan_priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VLAN-PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_transit_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MAX-TRANSIT-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sdu_refs: Ieee1722TpAafConnection.SduRefs | None = field(
        default=None,
        metadata={
            "name": "SDU-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    aaf_aes_3_data_type: Ieee1722TpAafAes3DataTypeEnum | None = field(
        default=None,
        metadata={
            "name": "AAF-AES-3-DATA-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    aaf_format: Ieee1722TpAafFormatEnum | None = field(
        default=None,
        metadata={
            "name": "AAF-FORMAT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    aaf_nominal_rate: Ieee1722TpAafNominalRateEnum | None = field(
        default=None,
        metadata={
            "name": "AAF-NOMINAL-RATE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    aes_3_data_type_h: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "AES-3-DATA-TYPE-H",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    aes_3_data_type_l: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "AES-3-DATA-TYPE-L",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    channels_per_frame: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "CHANNELS-PER-FRAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    event_default_value: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "EVENT-DEFAULT-VALUE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pcm_bit_depth: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PCM-BIT-DEPTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sparse_timestamp_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "SPARSE-TIMESTAMP-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    streams_per_frame: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "STREAMS-PER-FRAME",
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
    uuid: str | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ShortNameFragments:
        short_name_fragment: list[ShortNameFragment] = field(
            default_factory=list,
            metadata={
                "name": "SHORT-NAME-FRAGMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Annotations:
        annotation: list[Annotation] = field(
            default_factory=list,
            metadata={
                "name": "ANNOTATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class GlobalTimeDomains:
        global_time_domain_ref_conditional: list[
            GlobalTimeDomainRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "GLOBAL-TIME-DOMAIN-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class PduRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SduRefs:
        sdu_ref: list[Ieee1722TpAafConnection.SduRefs.SduRef] = field(
            default_factory=list,
            metadata={
                "name": "SDU-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class SduRef(Ref):
            dest: PduTriggeringSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
