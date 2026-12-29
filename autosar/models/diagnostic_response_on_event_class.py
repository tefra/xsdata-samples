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
from .diagnostic_access_permission_subtypes_enum import (
    DiagnosticAccessPermissionSubtypesEnum,
)
from .diagnostic_access_permission_validity_enum import (
    DiagnosticAccessPermissionValidityEnum,
)
from .diagnostic_store_event_support_enum import (
    DiagnosticStoreEventSupportEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticResponseOnEventClass:
    """
    This represents the ability to define common properties for all
    instances of the "Response on Event" diagnostic service.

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
    :ivar access_permission_ref: This represents the collection of
        DiagnosticAccessPermissions that allow for the execution of the
        referencing DiagnosticServiceClass.
    :ivar access_permission_validity: This attribute is responsible for
        clarifying the validity of the accessPermission reference.
    :ivar inter_message_time: Provide the minimum time in seconds
        between two consecutive transmissions of an ROE event.
    :ivar max_num_change_of_data_identfier_events: The maximum number of
        events that can be simultaneously configured with sub function
        onChangeOfDataIdentifier.
    :ivar max_num_comparision_of_value_events: The maximum number of
        events that can be simultaneously configured with sub function
        onComparisonOfValues.
    :ivar max_number_of_stored_dtc_status_changed_events: The maximum
        number of DTCs that can be stored as DTCs with change status
        within one ResponseOnEventSchedulerRate interval.
    :ivar max_supported_did_length: The maximum number of measurable
        data bytes allowed for each DID that is used for comparison or
        data change.
    :ivar response_on_event_scheduler_rate: The call rate of the
        periodic scheduler to compare the values of the DataIdentifier
        (DID) or to detect DTC status changes.
    :ivar store_event_enabled: Specifies if the storeEvent functionality
        of the ResponseOnEvent diagnostic service shall be supported or
        not. If set to true, the storeEvent functionality is available.
        If set to false the storeEvent functionality is not available.
    :ivar store_event_support: Defines how a specific event shall be
        handled.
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
        name = "DIAGNOSTIC-RESPONSE-ON-EVENT-CLASS"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        DiagnosticResponseOnEventClass.ShortNameFragments | None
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
    annotations: DiagnosticResponseOnEventClass.Annotations | None = field(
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
    access_permission_ref: (
        DiagnosticResponseOnEventClass.AccessPermissionRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ACCESS-PERMISSION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    access_permission_validity: (
        DiagnosticAccessPermissionValidityEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "ACCESS-PERMISSION-VALIDITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    inter_message_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "INTER-MESSAGE-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_num_change_of_data_identfier_events: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-NUM-CHANGE-OF-DATA-IDENTFIER-EVENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_num_comparision_of_value_events: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-NUM-COMPARISION-OF-VALUE-EVENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_number_of_stored_dtc_status_changed_events: PositiveInteger | None = (
        field(
            default=None,
            metadata={
                "name": "MAX-NUMBER-OF-STORED-DTC-STATUS-CHANGED-EVENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    max_supported_did_length: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-SUPPORTED-DID-LENGTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    response_on_event_scheduler_rate: TimeValue | None = field(
        default=None,
        metadata={
            "name": "RESPONSE-ON-EVENT-SCHEDULER-RATE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    store_event_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "STORE-EVENT-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    store_event_support: DiagnosticStoreEventSupportEnum | None = field(
        default=None,
        metadata={
            "name": "STORE-EVENT-SUPPORT",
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
    class AccessPermissionRef(Ref):
        dest: DiagnosticAccessPermissionSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
