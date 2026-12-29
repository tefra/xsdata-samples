from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .category_string import CategoryString
from .function_group_error_mapping import FunctionGroupErrorMapping
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .nm_network_handle_error_mapping import NmNetworkHandleErrorMapping
from .short_name_fragment import ShortNameFragment
from .state_management_action_list import StateManagementActionList
from .state_management_request_error import StateManagementRequestError
from .state_management_request_trigger import StateManagementRequestTrigger
from .state_management_state_notification import (
    StateManagementStateNotification,
)
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StateManagementModuleInstantiation:
    """
    This meta-class represents the target-configuration-level configuration
    of the state management on the AUTOSAR adaptive platform.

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
    :ivar action_item_lists: This represents the collection of action
        item lists defined in the context of the enclosing state
        management module.
    :ivar function_group_error_mappings: This aggregation continas the
        collection of FunctionGroupErrorMappings in the context of the
        enclosing StateManagementModuleInstantiation.
    :ivar max_action_list_duration: This attribute defines a global
        value for the maximum duration in which any enclosed
        StateManagementActionList shall finish execution. the value in
        this attribute will be superseded by the definition of attribute
        maxActionListDuration in the context of a specific
        StateManagementActionList
    :ivar nm_network_handle_error_mappings: This aggregation contains
        the collection of NmNetworkHandleErrorMappings in the context of
        the enclosing StateManagementModuleInstantiation.
    :ivar notifications: This aggregation represents the state switch
        notifications handled by the state manager.
    :ivar requests: This aggregation represents the state requests
        handled by the state manager.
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
        name = "STATE-MANAGEMENT-MODULE-INSTANTIATION"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        StateManagementModuleInstantiation.ShortNameFragments | None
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
    annotations: StateManagementModuleInstantiation.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    action_item_lists: (
        StateManagementModuleInstantiation.ActionItemLists | None
    ) = field(
        default=None,
        metadata={
            "name": "ACTION-ITEM-LISTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    function_group_error_mappings: (
        StateManagementModuleInstantiation.FunctionGroupErrorMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "FUNCTION-GROUP-ERROR-MAPPINGS",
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
    nm_network_handle_error_mappings: (
        StateManagementModuleInstantiation.NmNetworkHandleErrorMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "NM-NETWORK-HANDLE-ERROR-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    notifications: StateManagementModuleInstantiation.Notifications | None = (
        field(
            default=None,
            metadata={
                "name": "NOTIFICATIONS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    requests: StateManagementModuleInstantiation.Requests | None = field(
        default=None,
        metadata={
            "name": "REQUESTS",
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
    class ActionItemLists:
        state_management_action_list: list[StateManagementActionList] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-ACTION-LIST",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class FunctionGroupErrorMappings:
        function_group_error_mapping: list[FunctionGroupErrorMapping] = field(
            default_factory=list,
            metadata={
                "name": "FUNCTION-GROUP-ERROR-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class NmNetworkHandleErrorMappings:
        nm_network_handle_error_mapping: list[NmNetworkHandleErrorMapping] = (
            field(
                default_factory=list,
                metadata={
                    "name": "NM-NETWORK-HANDLE-ERROR-MAPPING",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )

    @dataclass(kw_only=True)
    class Notifications:
        state_management_state_notification: list[
            StateManagementStateNotification
        ] = field(
            default_factory=list,
            metadata={
                "name": "STATE-MANAGEMENT-STATE-NOTIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Requests:
        state_management_request_error_or_state_management_request_trigger: list[
            StateManagementRequestError | StateManagementRequestTrigger
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "STATE-MANAGEMENT-REQUEST-ERROR",
                        "type": StateManagementRequestError,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-REQUEST-TRIGGER",
                        "type": StateManagementRequestTrigger,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
