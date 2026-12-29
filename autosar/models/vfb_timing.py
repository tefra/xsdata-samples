from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .age_constraint import AgeConstraint
from .arbitrary_event_triggering import ArbitraryEventTriggering
from .blueprint_policy_list import BlueprintPolicyList
from .blueprint_policy_not_modifiable import BlueprintPolicyNotModifiable
from .blueprint_policy_single import BlueprintPolicySingle
from .burst_pattern_event_triggering import BurstPatternEventTriggering
from .category_string import CategoryString
from .concrete_pattern_event_triggering import ConcretePatternEventTriggering
from .execution_order_constraint import ExecutionOrderConstraint
from .execution_time_constraint import ExecutionTimeConstraint
from .identifier import Identifier
from .latency_timing_constraint import LatencyTimingConstraint
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .offset_timing_constraint import OffsetTimingConstraint
from .periodic_event_triggering import PeriodicEventTriggering
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .sporadic_event_triggering import SporadicEventTriggering
from .string import String
from .sw_component_type_subtypes_enum import SwComponentTypeSubtypesEnum
from .synchronization_point_constraint import SynchronizationPointConstraint
from .synchronization_timing_constraint import SynchronizationTimingConstraint
from .td_event_bsw_internal_behavior import TdEventBswInternalBehavior
from .td_event_bsw_mode_declaration import TdEventBswModeDeclaration
from .td_event_bsw_module import TdEventBswModule
from .td_event_complex import TdEventComplex
from .td_event_fr_cluster_cycle_start import TdEventFrClusterCycleStart
from .td_event_frame import TdEventFrame
from .td_event_frame_ethernet import TdEventFrameEthernet
from .td_event_i_pdu import TdEventIPdu
from .td_event_i_signal import TdEventISignal
from .td_event_mode_declaration import TdEventModeDeclaration
from .td_event_operation import TdEventOperation
from .td_event_swc_internal_behavior import TdEventSwcInternalBehavior
from .td_event_swc_internal_behavior_reference import (
    TdEventSwcInternalBehaviorReference,
)
from .td_event_trigger import TdEventTrigger
from .td_event_tt_can_cycle_start import TdEventTtCanCycleStart
from .td_event_variable_data_prototype import TdEventVariableDataPrototype
from .td_event_vfb_port_group import TdEventVfbPortGroup
from .td_event_vfb_reference import TdEventVfbReference
from .tdlet_zone_clock import TdletZoneClock
from .timing_clock_sync_accuracy import TimingClockSyncAccuracy
from .timing_condition import TimingCondition
from .timing_description_event_chain import TimingDescriptionEventChain
from .timing_extension_resource import TimingExtensionResource

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class VfbTiming:
    """
    A model element used to define timing descriptions and constraints at
    VFB level.

    TimingDescriptions aggregated by VfbTiming are restricted to event
    chains referring to events which are derived from the class TDEventVfb.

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
    :ivar blueprint_policys: This role indicates whether the
        blueprintable element will be modifiable or not modifiable.
    :ivar short_name_pattern: This attribute represents the pattern
        which shall be used to build the shortName of the derived
        elements. As of now it is modeled as a String. In general it
        should follow the pattern:

        pattern = (placeholder | namePart)* placeholder = "{" namePart
        "}" namePart = identifier | "_"

        This is subject to be refined in subsequent versions.

        Note that this is marked as obsolete. Use the xml attribute
        namePattern instead as it applies to Identifier and CIdentifier
        (shortName, symbol etc.)
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for: ARPackage.element Not
        Applicable for:
        DiagnosticMasterToSlaveEventMappingSet.masterToSlaveEventMapping
        Not Applicable for: FlexrayArTpChannel.pduPool
    :ivar timing_clocks: A list of abstract model Clocks.
    :ivar timing_clock_sync_accuracys: A list of accuracies - which may
        be used to specify synchronizations from one model clock to
        another model clock.
    :ivar timing_conditions: The timing condition specifies a specific
        condition.
    :ivar timing_descriptions: The timing descriptions that belong to a
        specific timing specification.

        In order to support different timing description variants within
        a timing specification, the aggregation is marked with the
        stereotype "atpVariation".
    :ivar timing_guarantees: The timing constraints that belong to a
        specific timing specification in the role of a timing guarantee.

        In order to support different timing constraint variants within
        a timing specification, the aggregation is marked with the
        stereotype "atpVariation".
    :ivar timing_requirements: The timing constraints that belong to a
        specific timing specification in the role of a timing
        requirement.

        In order to support different timing constraint variants within
        a timing specification, the aggregation is marked with the
        stereotype "atpVariation".
    :ivar timing_resource: The timing resource contains all instance
        references referred from within a timing condition formula of a
        timing view.
    :ivar component_ref: This defines the scope of a VfbTiming. All
        corresponding timing descriptions and constraints shall be
        defined within this scope.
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
        name = "VFB-TIMING"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: VfbTiming.ShortNameFragments | None = field(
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
    annotations: VfbTiming.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    blueprint_policys: VfbTiming.BlueprintPolicys | None = field(
        default=None,
        metadata={
            "name": "BLUEPRINT-POLICYS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    short_name_pattern: String | None = field(
        default=None,
        metadata={
            "name": "SHORT-NAME-PATTERN",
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
    timing_clocks: VfbTiming.TimingClocks | None = field(
        default=None,
        metadata={
            "name": "TIMING-CLOCKS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timing_clock_sync_accuracys: VfbTiming.TimingClockSyncAccuracys | None = (
        field(
            default=None,
            metadata={
                "name": "TIMING-CLOCK-SYNC-ACCURACYS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    timing_conditions: VfbTiming.TimingConditions | None = field(
        default=None,
        metadata={
            "name": "TIMING-CONDITIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timing_descriptions: VfbTiming.TimingDescriptions | None = field(
        default=None,
        metadata={
            "name": "TIMING-DESCRIPTIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timing_guarantees: VfbTiming.TimingGuarantees | None = field(
        default=None,
        metadata={
            "name": "TIMING-GUARANTEES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timing_requirements: VfbTiming.TimingRequirements | None = field(
        default=None,
        metadata={
            "name": "TIMING-REQUIREMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timing_resource: TimingExtensionResource | None = field(
        default=None,
        metadata={
            "name": "TIMING-RESOURCE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    component_ref: VfbTiming.ComponentRef | None = field(
        default=None,
        metadata={
            "name": "COMPONENT-REF",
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
    class BlueprintPolicys:
        blueprint_policy_list_or_blueprint_policy_not_modifiable_or_blueprint_policy_single: list[
            BlueprintPolicyList
            | BlueprintPolicyNotModifiable
            | BlueprintPolicySingle
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "BLUEPRINT-POLICY-LIST",
                        "type": BlueprintPolicyList,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BLUEPRINT-POLICY-NOT-MODIFIABLE",
                        "type": BlueprintPolicyNotModifiable,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BLUEPRINT-POLICY-SINGLE",
                        "type": BlueprintPolicySingle,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class TimingClocks:
        tdlet_zone_clock: list[TdletZoneClock] = field(
            default_factory=list,
            metadata={
                "name": "TDLET-ZONE-CLOCK",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TimingClockSyncAccuracys:
        timing_clock_sync_accuracy: list[TimingClockSyncAccuracy] = field(
            default_factory=list,
            metadata={
                "name": "TIMING-CLOCK-SYNC-ACCURACY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TimingConditions:
        timing_condition: list[TimingCondition] = field(
            default_factory=list,
            metadata={
                "name": "TIMING-CONDITION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TimingDescriptions:
        choice: list[
            TdEventBswInternalBehavior
            | TdEventBswModeDeclaration
            | TdEventBswModule
            | TdEventComplex
            | TdEventFrClusterCycleStart
            | TdEventFrame
            | TdEventFrameEthernet
            | TdEventIPdu
            | TdEventISignal
            | TdEventModeDeclaration
            | TdEventOperation
            | TdEventSwcInternalBehavior
            | TdEventSwcInternalBehaviorReference
            | TdEventTrigger
            | TdEventTtCanCycleStart
            | TdEventVariableDataPrototype
            | TdEventVfbPortGroup
            | TdEventVfbReference
            | TimingDescriptionEventChain
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "TD-EVENT-BSW-INTERNAL-BEHAVIOR",
                        "type": TdEventBswInternalBehavior,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-BSW-MODE-DECLARATION",
                        "type": TdEventBswModeDeclaration,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-BSW-MODULE",
                        "type": TdEventBswModule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-COMPLEX",
                        "type": TdEventComplex,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-FR-CLUSTER-CYCLE-START",
                        "type": TdEventFrClusterCycleStart,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-FRAME",
                        "type": TdEventFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-FRAME-ETHERNET",
                        "type": TdEventFrameEthernet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-I-PDU",
                        "type": TdEventIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-I-SIGNAL",
                        "type": TdEventISignal,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-MODE-DECLARATION",
                        "type": TdEventModeDeclaration,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-OPERATION",
                        "type": TdEventOperation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-SWC-INTERNAL-BEHAVIOR",
                        "type": TdEventSwcInternalBehavior,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-SWC-INTERNAL-BEHAVIOR-REFERENCE",
                        "type": TdEventSwcInternalBehaviorReference,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-TRIGGER",
                        "type": TdEventTrigger,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-TT-CAN-CYCLE-START",
                        "type": TdEventTtCanCycleStart,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-VARIABLE-DATA-PROTOTYPE",
                        "type": TdEventVariableDataPrototype,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-VFB-PORT-GROUP",
                        "type": TdEventVfbPortGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-EVENT-VFB-REFERENCE",
                        "type": TdEventVfbReference,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TIMING-DESCRIPTION-EVENT-CHAIN",
                        "type": TimingDescriptionEventChain,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class TimingGuarantees:
        choice: list[
            AgeConstraint
            | ArbitraryEventTriggering
            | BurstPatternEventTriggering
            | ConcretePatternEventTriggering
            | ExecutionOrderConstraint
            | ExecutionTimeConstraint
            | LatencyTimingConstraint
            | OffsetTimingConstraint
            | PeriodicEventTriggering
            | SporadicEventTriggering
            | SynchronizationPointConstraint
            | SynchronizationTimingConstraint
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AGE-CONSTRAINT",
                        "type": AgeConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ARBITRARY-EVENT-TRIGGERING",
                        "type": ArbitraryEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BURST-PATTERN-EVENT-TRIGGERING",
                        "type": BurstPatternEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONCRETE-PATTERN-EVENT-TRIGGERING",
                        "type": ConcretePatternEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "EXECUTION-ORDER-CONSTRAINT",
                        "type": ExecutionOrderConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "EXECUTION-TIME-CONSTRAINT",
                        "type": ExecutionTimeConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LATENCY-TIMING-CONSTRAINT",
                        "type": LatencyTimingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OFFSET-TIMING-CONSTRAINT",
                        "type": OffsetTimingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERIODIC-EVENT-TRIGGERING",
                        "type": PeriodicEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SPORADIC-EVENT-TRIGGERING",
                        "type": SporadicEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNCHRONIZATION-POINT-CONSTRAINT",
                        "type": SynchronizationPointConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNCHRONIZATION-TIMING-CONSTRAINT",
                        "type": SynchronizationTimingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class TimingRequirements:
        choice: list[
            AgeConstraint
            | ArbitraryEventTriggering
            | BurstPatternEventTriggering
            | ConcretePatternEventTriggering
            | ExecutionOrderConstraint
            | ExecutionTimeConstraint
            | LatencyTimingConstraint
            | OffsetTimingConstraint
            | PeriodicEventTriggering
            | SporadicEventTriggering
            | SynchronizationPointConstraint
            | SynchronizationTimingConstraint
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AGE-CONSTRAINT",
                        "type": AgeConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ARBITRARY-EVENT-TRIGGERING",
                        "type": ArbitraryEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BURST-PATTERN-EVENT-TRIGGERING",
                        "type": BurstPatternEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONCRETE-PATTERN-EVENT-TRIGGERING",
                        "type": ConcretePatternEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "EXECUTION-ORDER-CONSTRAINT",
                        "type": ExecutionOrderConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "EXECUTION-TIME-CONSTRAINT",
                        "type": ExecutionTimeConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LATENCY-TIMING-CONSTRAINT",
                        "type": LatencyTimingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OFFSET-TIMING-CONSTRAINT",
                        "type": OffsetTimingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERIODIC-EVENT-TRIGGERING",
                        "type": PeriodicEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SPORADIC-EVENT-TRIGGERING",
                        "type": SporadicEventTriggering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNCHRONIZATION-POINT-CONSTRAINT",
                        "type": SynchronizationPointConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNCHRONIZATION-TIMING-CONSTRAINT",
                        "type": SynchronizationTimingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class ComponentRef(Ref):
        dest: SwComponentTypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
