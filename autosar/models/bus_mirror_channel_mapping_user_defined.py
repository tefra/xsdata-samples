from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .bus_mirror_channel import BusMirrorChannel
from .category_string import CategoryString
from .ecu_instance_ref_conditional import EcuInstanceRefConditional
from .global_time_domain_ref_conditional import GlobalTimeDomainRefConditional
from .identifier import Identifier
from .mirroring_protocol_enum import MirroringProtocolEnum
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .pdu_triggering_ref_conditional import PduTriggeringRefConditional
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class BusMirrorChannelMappingUserDefined:
    """
    This element defines the bus mirroring between a CAN, LIN or FlexRay
    sourceChannel and a UserDefined targetChannel.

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
    :ivar ecu_instances: Ecu on which the BusMirroring is performed This
        property was modified due to atpVariation
        (DirectedAssociationPattern).
    :ivar global_time_domains: Reference to the GlobalTimeDomain this
        BusMirrorChannelMapping shall be synchonized with. This property
        was modified due to atpVariation (DirectedAssociationPattern).
    :ivar mirroring_protocol: This attribute defines the bus mirroring
        protocol that is used in the BusMirrorChannelMapping
    :ivar source_channel: Defines the sourceChannel from which frames
        are received.
    :ivar target_channel: Defines the targetChannel to which frames are
        forwarded.
    :ivar target_pdu_triggerings: Reference to the PduTriggering that is
        used for transmission of the mirrored frames on the
        targetChannel. Please note that on FlexRay several
        targetPduTriggerings may be used. For all other communication
        channels only a single targetPduTriggering is supported. This
        property was modified due to atpVariation
        (DirectedAssociationPattern).
    :ivar transmission_deadline: Time in seconds after which the
        collection of source frames into the destination frame is
        stopped and the frame is sent at the latest. If omitted,
        destination frames are only sent when full or when the time
        stamp overflows.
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
        name = "BUS-MIRROR-CHANNEL-MAPPING-USER-DEFINED"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        BusMirrorChannelMappingUserDefined.ShortNameFragments | None
    ) = field(
        default=None,
        metadata={
            "name": "SHORT-NAME-FRAGMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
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
    annotations: BusMirrorChannelMappingUserDefined.Annotations | None = field(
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
    ecu_instances: BusMirrorChannelMappingUserDefined.EcuInstances | None = (
        field(
            default=None,
            metadata={
                "name": "ECU-INSTANCES",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    global_time_domains: (
        BusMirrorChannelMappingUserDefined.GlobalTimeDomains | None
    ) = field(
        default=None,
        metadata={
            "name": "GLOBAL-TIME-DOMAINS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    mirroring_protocol: MirroringProtocolEnum | None = field(
        default=None,
        metadata={
            "name": "MIRRORING-PROTOCOL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_channel: BusMirrorChannel | None = field(
        default=None,
        metadata={
            "name": "SOURCE-CHANNEL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    target_channel: BusMirrorChannel | None = field(
        default=None,
        metadata={
            "name": "TARGET-CHANNEL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    target_pdu_triggerings: (
        BusMirrorChannelMappingUserDefined.TargetPduTriggerings | None
    ) = field(
        default=None,
        metadata={
            "name": "TARGET-PDU-TRIGGERINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transmission_deadline: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TRANSMISSION-DEADLINE",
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
    class EcuInstances:
        ecu_instance_ref_conditional: list[EcuInstanceRefConditional] = field(
            default_factory=list,
            metadata={
                "name": "ECU-INSTANCE-REF-CONDITIONAL",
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
    class TargetPduTriggerings:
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
