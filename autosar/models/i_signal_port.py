from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .communication_direction_type import CommunicationDirectionType
from .data_filter import DataFilter
from .dds_cp_qos_profile_subtypes_enum import DdsCpQosProfileSubtypesEnum
from .handle_invalid_enum import HandleInvalidEnum
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ISignalPort:
    """
    Connectors reception or send port on the referenced channel referenced
    by an ISignalTriggering.

    If different timeouts or DataFilters for ISignals need to be specified
    several ISignalPorts may be created.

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
    :ivar communication_direction: Communication Direction of the
        Connector Port (input or output Port).
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        CommunicationConnector.ecuCommPortInstance
    :ivar data_filter: Optional specification of a signal COM filter at
        the receiver side in case that the System Description doesn't
        use a complete Software Component Description (VFB View). This
        supports the inclusion of legacy system signals. If a full
        DataMapping exist for the SystemSignal this information may be
        available from a configured ReceiverComSpec. In this case the
        ReceiverComSpec overrides this optional specification.
    :ivar dds_qos_profile_ref: Reference to the DDS Qos profile used for
        this ISignal.
    :ivar first_timeout: *ISignalPort with communicationDirection = in:
        Optional first timeout value in seconds for the reception of the
        ISignal. *ISignalPort with communicationDirection = out:
        Optional first timeout value in seconds for transmission
        deadline monitoring.
    :ivar handle_invalid: This attribute defines how invalidation is
        applied to the ISignals received in the context of this
        ISignalPort.
    :ivar timeout:

        * ISignalPort with communicationDirection = in: Optional timeout
          value in seconds for the reception of the ISignal. The
          attribute value is used to configure the ComTimeout in the COM
          module. The RTE ignores this attribute. The timeout can also
          be specified with the NonqueuedReceiverComSpec.aliveTimeout
          attribute. If a full DataMapping exists for the SystemSignal
          and the value is available in the configured ReceiverComSpec,
          then the timeout value in the ReceiverComSpec overrides this
          optional timeout specification during the creation of the Base
          Ecu Configuration of the COM module.
        * ISignalPort with communicationDirection = out: Optional
          timeout value in seconds for the transmission of the ISignal.
          The attribute value is used to configure the ComTimeout in the
          COM module. The RTE ignores this attribute. The timeout can
          also be specified with the
          SenderComSpec.transmissionAcknowledge.timeout attribute. If a
          full DataMapping exists for the SystemSignal and the value is
          available in the configured SenderComSpec, then the timeout
          value in the SenderComSpec overrides this optional timeout
          specification during the creation of the Base Ecu
          Configuration of the COM module.

        This attribute can be used in the following cases:

        * legacy signal where the System Description doesn’t use a
          complete Software Component Description (VFB View) and where
          the DataMapping is missing.
        * bus monitoring use cases in which the DataMapping is ignored.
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
        name = "I-SIGNAL-PORT"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: ISignalPort.ShortNameFragments | None = field(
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
    annotations: ISignalPort.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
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
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_filter: DataFilter | None = field(
        default=None,
        metadata={
            "name": "DATA-FILTER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_qos_profile_ref: ISignalPort.DdsQosProfileRef | None = field(
        default=None,
        metadata={
            "name": "DDS-QOS-PROFILE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    first_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "FIRST-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    handle_invalid: HandleInvalidEnum | None = field(
        default=None,
        metadata={
            "name": "HANDLE-INVALID",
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
    class DdsQosProfileRef(Ref):
        dest: DdsCpQosProfileSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
