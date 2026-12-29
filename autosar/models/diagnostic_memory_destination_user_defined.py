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
from .diagnostic_auth_role_proxy import DiagnosticAuthRoleProxy
from .diagnostic_auth_role_subtypes_enum import DiagnosticAuthRoleSubtypesEnum
from .diagnostic_clear_dtc_limitation_enum import (
    DiagnosticClearDtcLimitationEnum,
)
from .diagnostic_event_displacement_strategy_enum import (
    DiagnosticEventDisplacementStrategyEnum,
)
from .diagnostic_memory_entry_storage_trigger_enum import (
    DiagnosticMemoryEntryStorageTriggerEnum,
)
from .diagnostic_status_bit_handling_test_failed_since_last_clear_enum import (
    DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum,
)
from .diagnostic_type_of_freeze_frame_record_numeration_enum import (
    DiagnosticTypeOfFreezeFrameRecordNumerationEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticMemoryDestinationUserDefined:
    """
    This represents a user-defined memory for a diagnostic event.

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
    :ivar aging_requires_tested_cycle: Defines whether the aging cycle
        counter is processed every aging cycles or else only tested
        aging cycle are considered.

        If the attribute is set to TRUE: only tested aging cycle are
        considered for aging cycle counter.

        If the attribute is set to FALSE: aging cycle counter is
        processed every aging cycle.

        '''begin restrict to AP''' On the adaptive platform, the value
        of this attribute can be different for each
        DiagnosticMemoryDestination. '''begin restrict to AP''' '''begin
        restrict to CP''' On the classic platform, the value of this
        attribute has to be identical for each
        DiagnosticMemoryDestination. '''begin restrict to CP'''
    :ivar clear_dtc_limitation: Defines the scope of the DEM_ClearDTC
        Api.

        '''begin restrict to AP''' On the adaptive platform, the value
        of this attribute can be different for each
        DiagnosticMemoryDestination. '''begin restrict to AP''' '''begin
        restrict to CP''' On the classic platform, the value of this
        attribute has to be identical for each
        DiagnosticMemoryDestination. '''begin restrict to CP'''
    :ivar dtc_status_availability_mask: Mask for the supported DTC
        status bits by the Dem.
    :ivar event_displacement_strategy: This attribute defines, whether
        support for event displacement is enabled or not, and which
        displacement strategy is followed.
    :ivar max_number_of_event_entries: This attribute fixes the maximum
        number of event entries in the fault memory.
    :ivar memory_entry_storage_trigger: Describes the trigger to
        allocate an event memory entry.
    :ivar status_bit_handling_test_failed_since_last_clear: This
        attribute defines, whether the aging and displacement mechanism
        shall be applied to the "TestFailedSinceLastClear" status bits.

        '''begin restrict to AP''' On the adaptive platform, the value
        of this attribute can be different for each
        DiagnosticMemoryDestination. '''begin restrict to AP''' '''begin
        restrict to CP''' On the classic platform, the value of this
        attribute has to be identical for each
        DiagnosticMemoryDestination. '''begin restrict to CP'''
    :ivar status_bit_storage_test_failed: This parameter is used to
        activate/deactivate the permanent storage of the "TestFailed"
        status bits.

        true: storage activated

        false: storage deactivated
    :ivar type_of_freeze_frame_record_numeration: This attribute defines
        the type of assigning freeze frame record numbers for
        event-specific freeze frame records.
    :ivar affected_by_control_dtc_setting: This attribute configures how
        the content of the memory is affected by an active
        ControlDTCSetting or not:

        * If the attribute is set to '''true''', the user-defined fault
          memory is '''not''' updated if ControlDTCSetting is off.
        * If the attribute is set to '''false''', the user defined fault
          memory is updated even if ControlDTCSetting is off.
    :ivar auth_role_refs: This reference identifies the collection of
        applicable DiagnosticAuthRole
    :ivar authentication_enabled: The existence of this aggregation
        indicates that an authentication is foreseen. The details are
        clarified by the aggregated class.
    :ivar authentication_role_ref: This reference identifies the
        authenticationRole applicable for the enclosing
        DiagnosticMemoryDestinationUserDefined.
    :ivar memory_id: This represents the identifier of the user-defined
        memory.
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
        name = "DIAGNOSTIC-MEMORY-DESTINATION-USER-DEFINED"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        DiagnosticMemoryDestinationUserDefined.ShortNameFragments | None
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
    annotations: DiagnosticMemoryDestinationUserDefined.Annotations | None = (
        field(
            default=None,
            metadata={
                "name": "ANNOTATIONS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    aging_requires_tested_cycle: Boolean | None = field(
        default=None,
        metadata={
            "name": "AGING-REQUIRES-TESTED-CYCLE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    clear_dtc_limitation: DiagnosticClearDtcLimitationEnum | None = field(
        default=None,
        metadata={
            "name": "CLEAR-DTC-LIMITATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dtc_status_availability_mask: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DTC-STATUS-AVAILABILITY-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    event_displacement_strategy: (
        DiagnosticEventDisplacementStrategyEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "EVENT-DISPLACEMENT-STRATEGY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_number_of_event_entries: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-NUMBER-OF-EVENT-ENTRIES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    memory_entry_storage_trigger: (
        DiagnosticMemoryEntryStorageTriggerEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "MEMORY-ENTRY-STORAGE-TRIGGER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    status_bit_handling_test_failed_since_last_clear: (
        DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "STATUS-BIT-HANDLING-TEST-FAILED-SINCE-LAST-CLEAR",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    status_bit_storage_test_failed: Boolean | None = field(
        default=None,
        metadata={
            "name": "STATUS-BIT-STORAGE-TEST-FAILED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    type_of_freeze_frame_record_numeration: (
        DiagnosticTypeOfFreezeFrameRecordNumerationEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "TYPE-OF-FREEZE-FRAME-RECORD-NUMERATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    affected_by_control_dtc_setting: Boolean | None = field(
        default=None,
        metadata={
            "name": "AFFECTED-BY-CONTROL-DTC-SETTING",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    auth_role_refs: (
        DiagnosticMemoryDestinationUserDefined.AuthRoleRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "AUTH-ROLE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    authentication_enabled: DiagnosticAuthRoleProxy | None = field(
        default=None,
        metadata={
            "name": "AUTHENTICATION-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    authentication_role_ref: (
        DiagnosticMemoryDestinationUserDefined.AuthenticationRoleRef | None
    ) = field(
        default=None,
        metadata={
            "name": "AUTHENTICATION-ROLE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    memory_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MEMORY-ID",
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
    class AuthRoleRefs:
        auth_role_ref: list[
            DiagnosticMemoryDestinationUserDefined.AuthRoleRefs.AuthRoleRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "AUTH-ROLE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class AuthRoleRef(Ref):
            dest: DiagnosticAuthRoleSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class AuthenticationRoleRef(Ref):
        dest: DiagnosticAuthRoleSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
