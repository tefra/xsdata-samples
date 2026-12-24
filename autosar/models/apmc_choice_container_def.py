from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .apmc_boolean_param_def import ApmcBooleanParamDef
from .apmc_choice_container_reference_def import (
    ApmcChoiceContainerReferenceDef,
)
from .apmc_container_reference_def import ApmcContainerReferenceDef
from .apmc_element_creation_enum import ApmcElementCreationEnum
from .apmc_enumeration_param_def import ApmcEnumerationParamDef
from .apmc_float_param_def import ApmcFloatParamDef
from .apmc_foreign_reference_def import ApmcForeignReferenceDef
from .apmc_instance_reference_def import ApmcInstanceReferenceDef
from .apmc_integer_param_def import ApmcIntegerParamDef
from .apmc_ip_v4_address_param_def import ApmcIpV4AddressParamDef
from .apmc_ip_v6_address_param_def import ApmcIpV6AddressParamDef
from .apmc_mac_address_param_def import ApmcMacAddressParamDef
from .apmc_revision_label_param_def import ApmcRevisionLabelParamDef
from .apmc_string_param_def import ApmcStringParamDef
from .apmc_strong_revision_label_param_def import (
    ApmcStrongRevisionLabelParamDef,
)
from .apmc_upstream_doc_foreign_reference_def import (
    ApmcUpstreamDocForeignReferenceDef,
)
from .apmc_upstream_doc_instance_reference_def import (
    ApmcUpstreamDocInstanceReferenceDef,
)
from .apmc_uri_foreign_reference_def import ApmcUriForeignReferenceDef
from .apmc_uri_instance_reference_def import ApmcUriInstanceReferenceDef
from .apmc_uri_param_def import ApmcUriParamDef
from .boolean import Boolean
from .category_string import CategoryString
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .string import String
from .traceable_subtypes_enum import TraceableSubtypesEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ApmcChoiceContainerDef:
    """
    This meta-class represents the ability to specify a choice-semantics on
    the container level (on the "definition" side of the
    target-configuration).

    The choice semantics can be utilized to emulate inheritance in the M1
    model.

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
    :ivar origin: This attribute provides  the information whether the
        definition of the configuration element is standardized by
        AUTOSAR or whether it represents a vendor-specific configuration
        element.
    :ivar requires_index: This attribute indicates whether the elements
        of a collection of the enclosing model element carry an index
        value to allow for the identification of order. In other words,
        the order is not established on the syntactical level by the
        appearance in the ARXML files but on a semantic level by
        evaluating the value of the index attribute.
    :ivar element_creation: This attribute gives a hint about how (in
        terms of the AUTOSAR workflow) the model element comes into
        existence.
    :ivar related_trace_item_ref: This contains a sloppy reference to
        the formal ID of the element.
    :ivar lower_multiplicity: This attribute  specifies the lower
        multiplicity of the respective model element.
    :ivar upper_multiplicity: This attribute  specifies the upper
        multiplicity of the respective model element.
    :ivar upper_multiplicity_is_infinite: This attribute indicates (if
        set to true) that the upper multiplicity is set to "infinite".
    :ivar choices: This collection of containers represents the content
        of the enclosing choice container.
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
        name = "APMC-CHOICE-CONTAINER-DEF"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: ApmcChoiceContainerDef.ShortNameFragments | None = (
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
    annotations: ApmcChoiceContainerDef.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    origin: String | None = field(
        default=None,
        metadata={
            "name": "ORIGIN",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    requires_index: Boolean | None = field(
        default=None,
        metadata={
            "name": "REQUIRES-INDEX",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    element_creation: ApmcElementCreationEnum | None = field(
        default=None,
        metadata={
            "name": "ELEMENT-CREATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    related_trace_item_ref: (
        ApmcChoiceContainerDef.RelatedTraceItemRef | None
    ) = field(
        default=None,
        metadata={
            "name": "RELATED-TRACE-ITEM-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    lower_multiplicity: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "LOWER-MULTIPLICITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    upper_multiplicity: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UPPER-MULTIPLICITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    upper_multiplicity_is_infinite: Boolean | None = field(
        default=None,
        metadata={
            "name": "UPPER-MULTIPLICITY-IS-INFINITE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    choices: ApmcChoiceContainerDef.Choices | None = field(
        default=None,
        metadata={
            "name": "CHOICES",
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
    class RelatedTraceItemRef(Ref):
        dest: TraceableSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class Choices:
        apmc_param_conf_container_def: list[ApmcParamConfContainerDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-PARAM-CONF-CONTAINER-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )


@dataclass(kw_only=True)
class ApmcParamConfContainerDef:
    """
    This meta-class represents the definition of container (on the
    "definition" side of the target-configuration) that carries the
    definition of parameters and references.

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
    :ivar origin: This attribute provides  the information whether the
        definition of the configuration element is standardized by
        AUTOSAR or whether it represents a vendor-specific configuration
        element.
    :ivar requires_index: This attribute indicates whether the elements
        of a collection of the enclosing model element carry an index
        value to allow for the identification of order. In other words,
        the order is not established on the syntactical level by the
        appearance in the ARXML files but on a semantic level by
        evaluating the value of the index attribute.
    :ivar element_creation: This attribute gives a hint about how (in
        terms of the AUTOSAR workflow) the model element comes into
        existence.
    :ivar related_trace_item_ref: This contains a sloppy reference to
        the formal ID of the element.
    :ivar lower_multiplicity: This attribute  specifies the lower
        multiplicity of the respective model element.
    :ivar upper_multiplicity: This attribute  specifies the upper
        multiplicity of the respective model element.
    :ivar upper_multiplicity_is_infinite: This attribute indicates (if
        set to true) that the upper multiplicity is set to "infinite".
    :ivar containers: This aggregation represents the collection of sub-
        containers of the enclosing container. By using this aggregation
        arbitrary nested structures of containers can be created.
    :ivar elements: This aggregation represents the collection of
        elements in the container.
    :ivar is_func_cluster_endpoint: This attribute indicates whether the
        enclosing ApmcParamConfContainerDef represents the configuration
        of an endpoint for the interaction with other functional
        clusters.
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
        name = "APMC-PARAM-CONF-CONTAINER-DEF"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        ApmcParamConfContainerDef.ShortNameFragments | None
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
    annotations: ApmcParamConfContainerDef.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    origin: String | None = field(
        default=None,
        metadata={
            "name": "ORIGIN",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    requires_index: Boolean | None = field(
        default=None,
        metadata={
            "name": "REQUIRES-INDEX",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    element_creation: ApmcElementCreationEnum | None = field(
        default=None,
        metadata={
            "name": "ELEMENT-CREATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    related_trace_item_ref: (
        ApmcParamConfContainerDef.RelatedTraceItemRef | None
    ) = field(
        default=None,
        metadata={
            "name": "RELATED-TRACE-ITEM-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    lower_multiplicity: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "LOWER-MULTIPLICITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    upper_multiplicity: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UPPER-MULTIPLICITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    upper_multiplicity_is_infinite: Boolean | None = field(
        default=None,
        metadata={
            "name": "UPPER-MULTIPLICITY-IS-INFINITE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    containers: ApmcParamConfContainerDef.Containers | None = field(
        default=None,
        metadata={
            "name": "CONTAINERS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    elements: ApmcParamConfContainerDef.Elements | None = field(
        default=None,
        metadata={
            "name": "ELEMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    is_func_cluster_endpoint: Boolean | None = field(
        default=None,
        metadata={
            "name": "IS-FUNC-CLUSTER-ENDPOINT",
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
    class RelatedTraceItemRef(Ref):
        dest: TraceableSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class Containers:
        apmc_choice_container_def: list[ApmcChoiceContainerDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-CHOICE-CONTAINER-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_param_conf_container_def: list[ApmcParamConfContainerDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-PARAM-CONF-CONTAINER-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Elements:
        apmc_boolean_param_def: list[ApmcBooleanParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-BOOLEAN-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_choice_container_reference_def: list[
            ApmcChoiceContainerReferenceDef
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-CHOICE-CONTAINER-REFERENCE-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_container_reference_def: list[ApmcContainerReferenceDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-CONTAINER-REFERENCE-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_enumeration_param_def: list[ApmcEnumerationParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-ENUMERATION-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_float_param_def: list[ApmcFloatParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-FLOAT-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_foreign_reference_def: list[ApmcForeignReferenceDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-FOREIGN-REFERENCE-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_instance_reference_def: list[ApmcInstanceReferenceDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-INSTANCE-REFERENCE-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_integer_param_def: list[ApmcIntegerParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-INTEGER-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_ip_v4_address_param_def: list[ApmcIpV4AddressParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-IP-V4-ADDRESS-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_ip_v6_address_param_def: list[ApmcIpV6AddressParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-IP-V6-ADDRESS-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_mac_address_param_def: list[ApmcMacAddressParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-MAC-ADDRESS-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_revision_label_param_def: list[ApmcRevisionLabelParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-REVISION-LABEL-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_string_param_def: list[ApmcStringParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-STRING-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_strong_revision_label_param_def: list[
            ApmcStrongRevisionLabelParamDef
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-STRONG-REVISION-LABEL-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_upstream_doc_foreign_reference_def: list[
            ApmcUpstreamDocForeignReferenceDef
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-UPSTREAM-DOC-FOREIGN-REFERENCE-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_upstream_doc_instance_reference_def: list[
            ApmcUpstreamDocInstanceReferenceDef
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-UPSTREAM-DOC-INSTANCE-REFERENCE-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_uri_foreign_reference_def: list[ApmcUriForeignReferenceDef] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-URI-FOREIGN-REFERENCE-DEF",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_uri_instance_reference_def: list[ApmcUriInstanceReferenceDef] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-URI-INSTANCE-REFERENCE-DEF",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_uri_param_def: list[ApmcUriParamDef] = field(
            default_factory=list,
            metadata={
                "name": "APMC-URI-PARAM-DEF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
