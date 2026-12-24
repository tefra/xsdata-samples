from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .ap_application_error_subtypes_enum import ApApplicationErrorSubtypesEnum
from .category_string import CategoryString
from .identifier import Identifier
from .mode_declaration_in_state_management_state_notification_instance_ref import (
    ModeDeclarationInStateManagementStateNotificationInstanceRef,
)
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .state_management_enter_suspend_to_ram_action_item import (
    StateManagementEnterSuspendToRamActionItem,
)
from .state_management_enter_suspend_to_ram_os_action_item import (
    StateManagementEnterSuspendToRamOsActionItem,
)
from .state_management_leave_suspend_to_ram_action_item import (
    StateManagementLeaveSuspendToRamActionItem,
)
from .state_management_nm_action_item import StateManagementNmActionItem
from .state_management_set_function_group_state_action_item import (
    StateManagementSetFunctionGroupStateActionItem,
)
from .state_management_sleep_action_item import StateManagementSleepActionItem
from .state_management_state_machine_action_item import (
    StateManagementStateMachineActionItem,
)
from .state_management_sync_action_item import StateManagementSyncActionItem
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StateManagementActionList:
    """
    This meta-class represents the ability to define an action list that is
    associated with a state of a state machine.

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
        object in question. More elaborate documentation, (in particular
        how the object is built or used) should go to "introduction".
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
    :ivar action_items: This represents the collection of action items
        in the context of the action item list.
    :ivar action_list_processing_failed_error_ref: This reference
        identifies the error code for the case that the enclosing action
        list fails to process successfully. This reference is only
        relevant for state management agents.
    :ivar affected_state_iref: This reference identifies the state for
        which the referencing action list applies.
    :ivar max_action_list_duration: This attribute defines the maximum
        duration in which the enclosing StateManagementActionList shall
        finish execution
    :ivar max_duration_exceeded_error_ref: This reference identifies the
        ApApplicationError that shall be triggered if the configured
        maximum duration of the execution of the action item list is
        exceeded.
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
        type of identifier.  For example, to include a DCE UUID as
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
        name = "STATE-MANAGEMENT-ACTION-LIST"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        StateManagementActionList.ShortNameFragments | None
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
    annotations: StateManagementActionList.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    action_items: StateManagementActionList.ActionItems | None = field(
        default=None,
        metadata={
            "name": "ACTION-ITEMS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    action_list_processing_failed_error_ref: (
        StateManagementActionList.ActionListProcessingFailedErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ACTION-LIST-PROCESSING-FAILED-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    affected_state_iref: (
        ModeDeclarationInStateManagementStateNotificationInstanceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "AFFECTED-STATE-IREF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_action_list_duration: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MAX-ACTION-LIST-DURATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_duration_exceeded_error_ref: (
        StateManagementActionList.MaxDurationExceededErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "MAX-DURATION-EXCEEDED-ERROR-REF",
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
            "pattern": r"([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?",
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
    class ActionItems:
        state_management_enter_suspend_to_ram_action_item: list[
            StateManagementEnterSuspendToRamActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-ENTER-SUSPEND-TO-RAM-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        state_management_enter_suspend_to_ram_os_action_item: list[
            StateManagementEnterSuspendToRamOsActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-ENTER-SUSPEND-TO-RAM-OS-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        state_management_leave_suspend_to_ram_action_item: list[
            StateManagementLeaveSuspendToRamActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-LEAVE-SUSPEND-TO-RAM-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        state_management_nm_action_item: list[StateManagementNmActionItem] = (
            field(
                default_factory=list,
                metadata={
                    "name": "STATE-MANAGEMENT-NM-ACTION-ITEM",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        state_management_set_function_group_state_action_item: list[
            StateManagementSetFunctionGroupStateActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-SET-FUNCTION-GROUP-STATE-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        state_management_sleep_action_item: list[
            StateManagementSleepActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-SLEEP-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        state_management_state_machine_action_item: list[
            StateManagementStateMachineActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-STATE-MACHINE-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        state_management_sync_action_item: list[
            StateManagementSyncActionItem
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-SYNC-ACTION-ITEM",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ActionListProcessingFailedErrorRef(Ref):
        dest: ApApplicationErrorSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class MaxDurationExceededErrorRef(Ref):
        dest: ApApplicationErrorSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
