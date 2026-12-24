from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .apmc_container_def_subtypes_enum import ApmcContainerDefSubtypesEnum
from .apmc_container_reference_value import ApmcContainerReferenceValue
from .apmc_foreign_reference_value import ApmcForeignReferenceValue
from .apmc_instance_reference_value import ApmcInstanceReferenceValue
from .apmc_ip_v4_address_param_value import ApmcIpV4AddressParamValue
from .apmc_ip_v6_address_param_value import ApmcIpV6AddressParamValue
from .apmc_mac_address_param_value import ApmcMacAddressParamValue
from .apmc_numerical_param_value import ApmcNumericalParamValue
from .apmc_revision_label_param_value import ApmcRevisionLabelParamValue
from .apmc_strong_revision_label_param_value import (
    ApmcStrongRevisionLabelParamValue,
)
from .apmc_textual_param_value import ApmcTextualParamValue
from .apmc_upstream_doc_foreign_reference_value import (
    ApmcUpstreamDocForeignReferenceValue,
)
from .apmc_upstream_doc_instance_reference_value import (
    ApmcUpstreamDocInstanceReferenceValue,
)
from .apmc_uri_foreign_reference_value import ApmcUriForeignReferenceValue
from .apmc_uri_instance_reference_value import ApmcUriInstanceReferenceValue
from .apmc_uri_param_value import ApmcUriParamValue
from .category_string import CategoryString
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ApmcContainerValue:
    """
    This meta-class represents a container on the "value" side of the
    target-configuration.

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
    :ivar index: This attribute represents the index value of an element
        of a collection where the "logical" position of the element in
        the collection carries a dedicated semantics
    :ivar containers: This aggregation represents the collection of sub-
        containers of the enclosing container. By using this aggregation
        arbitrary nested structures of containers can be created.
    :ivar definition_ref: This reference implements the concrete
        relation of container configuration on the "value" side to
        container configuration on the "definition" side in the abstract
        structure of the machine configuration model.
    :ivar elements: This aggregation represents the collection of
        elements in the container.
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
        name = "APMC-CONTAINER-VALUE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: ApmcContainerValue.ShortNameFragments | None = field(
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
    annotations: ApmcContainerValue.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    index: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "INDEX",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    containers: ApmcContainerValue.Containers | None = field(
        default=None,
        metadata={
            "name": "CONTAINERS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    definition_ref: ApmcContainerValue.DefinitionRef | None = field(
        default=None,
        metadata={
            "name": "DEFINITION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    elements: ApmcContainerValue.Elements | None = field(
        default=None,
        metadata={
            "name": "ELEMENTS",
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
    class Containers:
        apmc_container_value: list[ApmcContainerValue] = field(
            default_factory=list,
            metadata={
                "name": "APMC-CONTAINER-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class DefinitionRef(Ref):
        dest: ApmcContainerDefSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class Elements:
        apmc_container_reference_value: list[ApmcContainerReferenceValue] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-CONTAINER-REFERENCE-VALUE",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_foreign_reference_value: list[ApmcForeignReferenceValue] = field(
            default_factory=list,
            metadata={
                "name": "APMC-FOREIGN-REFERENCE-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_instance_reference_value: list[ApmcInstanceReferenceValue] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-INSTANCE-REFERENCE-VALUE",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_ip_v4_address_param_value: list[ApmcIpV4AddressParamValue] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-IP-V4-ADDRESS-PARAM-VALUE",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_ip_v6_address_param_value: list[ApmcIpV6AddressParamValue] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-IP-V6-ADDRESS-PARAM-VALUE",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_mac_address_param_value: list[ApmcMacAddressParamValue] = field(
            default_factory=list,
            metadata={
                "name": "APMC-MAC-ADDRESS-PARAM-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_numerical_param_value: list[ApmcNumericalParamValue] = field(
            default_factory=list,
            metadata={
                "name": "APMC-NUMERICAL-PARAM-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_revision_label_param_value: list[ApmcRevisionLabelParamValue] = (
            field(
                default_factory=list,
                metadata={
                    "name": "APMC-REVISION-LABEL-PARAM-VALUE",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        apmc_strong_revision_label_param_value: list[
            ApmcStrongRevisionLabelParamValue
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-STRONG-REVISION-LABEL-PARAM-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_textual_param_value: list[ApmcTextualParamValue] = field(
            default_factory=list,
            metadata={
                "name": "APMC-TEXTUAL-PARAM-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_upstream_doc_foreign_reference_value: list[
            ApmcUpstreamDocForeignReferenceValue
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-UPSTREAM-DOC-FOREIGN-REFERENCE-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_upstream_doc_instance_reference_value: list[
            ApmcUpstreamDocInstanceReferenceValue
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-UPSTREAM-DOC-INSTANCE-REFERENCE-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_uri_foreign_reference_value: list[
            ApmcUriForeignReferenceValue
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-URI-FOREIGN-REFERENCE-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_uri_instance_reference_value: list[
            ApmcUriInstanceReferenceValue
        ] = field(
            default_factory=list,
            metadata={
                "name": "APMC-URI-INSTANCE-REFERENCE-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        apmc_uri_param_value: list[ApmcUriParamValue] = field(
            default_factory=list,
            metadata={
                "name": "APMC-URI-PARAM-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
