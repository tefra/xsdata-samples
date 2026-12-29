from __future__ import annotations

from dataclasses import dataclass, field

from .adaptive_platform_service_instance_subtypes_enum import (
    AdaptivePlatformServiceInstanceSubtypesEnum,
)
from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .signal_based_event_element_to_i_signal_triggering_mapping import (
    SignalBasedEventElementToISignalTriggeringMapping,
)
from .signal_based_field_to_i_signal_triggering_mapping import (
    SignalBasedFieldToISignalTriggeringMapping,
)
from .signal_based_fire_and_forget_method_to_i_signal_triggering_mapping import (
    SignalBasedFireAndForgetMethodToISignalTriggeringMapping,
)
from .signal_based_method_to_i_signal_triggering_mapping import (
    SignalBasedMethodToISignalTriggeringMapping,
)
from .signal_based_trigger_to_i_signal_triggering_mapping import (
    SignalBasedTriggerToISignalTriggeringMapping,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ServiceInstanceToSignalMapping:
    """
    This meta-class is defined for a specific ServiceInstance and contains
    the mappings of elements of a ServiceInterface for which the
    ServiceInstance is defined to individual ISignalTriggerings.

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
    :ivar event_element_mappings: Mapping of an event or an element
        inside of the event to an ISignalTriggering.
    :ivar field_mappings: Mapping of a field to ISignalTriggerings.
    :ivar fire_and_forget_method_mappings: Mapping of an
        ISignalTriggering being part of a fire and forget message to a
        ClientServerOperation.
    :ivar method_mappings: Mapping of a method to ISignalTriggerings.
    :ivar service_instance_ref: Reference to a ServiceInstance from
        which the corresponding ServiceInterface elements will be
        transported in the signal-based way over a communication medium.
    :ivar trigger_mappings: Mapping of a trigger to an
        ISignalTriggering.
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
        name = "SERVICE-INSTANCE-TO-SIGNAL-MAPPING"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        ServiceInstanceToSignalMapping.ShortNameFragments | None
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
    annotations: ServiceInstanceToSignalMapping.Annotations | None = field(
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
    event_element_mappings: (
        ServiceInstanceToSignalMapping.EventElementMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "EVENT-ELEMENT-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    field_mappings: ServiceInstanceToSignalMapping.FieldMappings | None = (
        field(
            default=None,
            metadata={
                "name": "FIELD-MAPPINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    fire_and_forget_method_mappings: (
        ServiceInstanceToSignalMapping.FireAndForgetMethodMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "FIRE-AND-FORGET-METHOD-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_mappings: ServiceInstanceToSignalMapping.MethodMappings | None = (
        field(
            default=None,
            metadata={
                "name": "METHOD-MAPPINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    service_instance_ref: (
        ServiceInstanceToSignalMapping.ServiceInstanceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "SERVICE-INSTANCE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    trigger_mappings: ServiceInstanceToSignalMapping.TriggerMappings | None = (
        field(
            default=None,
            metadata={
                "name": "TRIGGER-MAPPINGS",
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
    class EventElementMappings:
        signal_based_event_element_to_i_signal_triggering_mapping: list[
            SignalBasedEventElementToISignalTriggeringMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SIGNAL-BASED-EVENT-ELEMENT-TO-I-SIGNAL-TRIGGERING-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class FieldMappings:
        signal_based_field_to_i_signal_triggering_mapping: list[
            SignalBasedFieldToISignalTriggeringMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SIGNAL-BASED-FIELD-TO-I-SIGNAL-TRIGGERING-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class FireAndForgetMethodMappings:
        signal_based_fire_and_forget_method_to_i_signal_triggering_mapping: list[
            SignalBasedFireAndForgetMethodToISignalTriggeringMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SIGNAL-BASED-FIRE-AND-FORGET-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class MethodMappings:
        signal_based_method_to_i_signal_triggering_mapping: list[
            SignalBasedMethodToISignalTriggeringMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ServiceInstanceRef(Ref):
        dest: AdaptivePlatformServiceInstanceSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class TriggerMappings:
        signal_based_trigger_to_i_signal_triggering_mapping: list[
            SignalBasedTriggerToISignalTriggeringMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SIGNAL-BASED-TRIGGER-TO-I-SIGNAL-TRIGGERING-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
