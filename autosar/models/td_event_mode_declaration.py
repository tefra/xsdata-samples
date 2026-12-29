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
from .component_in_composition_instance_ref import (
    ComponentInCompositionInstanceRef,
)
from .identifier import Identifier
from .mode_declaration_group_prototype_subtypes_enum import (
    ModeDeclarationGroupPrototypeSubtypesEnum,
)
from .mode_declaration_subtypes_enum import ModeDeclarationSubtypesEnum
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .p_port_in_composition_instance_ref import PPortInCompositionInstanceRef
from .port_prototype_blueprint_subtypes_enum import (
    PortPrototypeBlueprintSubtypesEnum,
)
from .port_prototype_subtypes_enum import PortPrototypeSubtypesEnum
from .r_port_in_composition_instance_ref import RPortInCompositionInstanceRef
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .td_event_mode_declaration_type_enum import TdEventModeDeclarationTypeEnum
from .td_event_occurrence_expression import TdEventOccurrenceExpression
from .timing_clock_subtypes_enum import TimingClockSubtypesEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TdEventModeDeclaration:
    """
    A TimingDescriptionEvent triggered by the initiation/propagation of a
    mode switch in a ModeSwitchInterface on VFB level.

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
        atpVariation stereotype. Applicable for:
        TimingExtension.timingDescription
    :ivar clock_reference_ref: Optional reference to a clock that holds
        the time base for an TD event.
    :ivar occurrence_expression: The occurrence expression for this
        TimingDescriptionEvent
    :ivar component_iref: The context for the scope of this timing
        event.
    :ivar is_external: This attribute is used to refer to external
        events that are related to hardware I/O, like physical sensors
        and actuators, at Virtual Functional Bus (VFB) level.
    :ivar port_prototype_blueprint_ref: port on which the TimingEvent
        shall apply (in the context of an AUTOSAR blueprint)
    :ivar port_prototype_iref: PortPrototype on which the TimingEvent
        occurs
    :ivar port_ref: port on which the TimingEvent shall apply
    :ivar entry_mode_declaration_ref: Optional parameter which refines
        the scope of the TDEventModeDeclaration. If the parameter is
        set, the event occurs only if the mode declaration group
        prototype instance shall enter into the referenced
        ModeDeclaration.
    :ivar exit_mode_declaration_ref: Optional parameter which refines
        the scope of the TDEventModeDeclaration. If the parameter is
        set, the event occurs only if the mode declaration group
        prototype instance shall exit from the referenced
        ModeDeclaration.
    :ivar mode_declaration_ref: The referenced
        ModeDeclarationGroupPrototype from a{ModeSwitchInterface}].
    :ivar td_event_mode_declaration_type: The specific type of this
        timing event.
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
        name = "TD-EVENT-MODE-DECLARATION"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: TdEventModeDeclaration.ShortNameFragments | None = (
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
    annotations: TdEventModeDeclaration.Annotations | None = field(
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
    clock_reference_ref: TdEventModeDeclaration.ClockReferenceRef | None = (
        field(
            default=None,
            metadata={
                "name": "CLOCK-REFERENCE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    occurrence_expression: TdEventOccurrenceExpression | None = field(
        default=None,
        metadata={
            "name": "OCCURRENCE-EXPRESSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    component_iref: ComponentInCompositionInstanceRef | None = field(
        default=None,
        metadata={
            "name": "COMPONENT-IREF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    is_external: Boolean | None = field(
        default=None,
        metadata={
            "name": "IS-EXTERNAL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    port_prototype_blueprint_ref: (
        TdEventModeDeclaration.PortPrototypeBlueprintRef | None
    ) = field(
        default=None,
        metadata={
            "name": "PORT-PROTOTYPE-BLUEPRINT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    port_prototype_iref: TdEventModeDeclaration.PortPrototypeIref | None = (
        field(
            default=None,
            metadata={
                "name": "PORT-PROTOTYPE-IREF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    port_ref: TdEventModeDeclaration.PortRef | None = field(
        default=None,
        metadata={
            "name": "PORT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    entry_mode_declaration_ref: (
        TdEventModeDeclaration.EntryModeDeclarationRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ENTRY-MODE-DECLARATION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    exit_mode_declaration_ref: (
        TdEventModeDeclaration.ExitModeDeclarationRef | None
    ) = field(
        default=None,
        metadata={
            "name": "EXIT-MODE-DECLARATION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    mode_declaration_ref: TdEventModeDeclaration.ModeDeclarationRef | None = (
        field(
            default=None,
            metadata={
                "name": "MODE-DECLARATION-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    td_event_mode_declaration_type: TdEventModeDeclarationTypeEnum | None = (
        field(
            default=None,
            metadata={
                "name": "TD-EVENT-MODE-DECLARATION-TYPE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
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
    class ClockReferenceRef(Ref):
        dest: TimingClockSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class PortPrototypeBlueprintRef(Ref):
        dest: PortPrototypeBlueprintSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class PortPrototypeIref:
        p_port_in_composition_instance_ref_or_r_port_in_composition_instance_ref: (
            PPortInCompositionInstanceRef
            | RPortInCompositionInstanceRef
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "P-PORT-IN-COMPOSITION-INSTANCE-REF",
                        "type": PPortInCompositionInstanceRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "R-PORT-IN-COMPOSITION-INSTANCE-REF",
                        "type": RPortInCompositionInstanceRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class PortRef(Ref):
        dest: PortPrototypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class EntryModeDeclarationRef(Ref):
        dest: ModeDeclarationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ExitModeDeclarationRef(Ref):
        dest: ModeDeclarationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ModeDeclarationRef(Ref):
        dest: ModeDeclarationGroupPrototypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
