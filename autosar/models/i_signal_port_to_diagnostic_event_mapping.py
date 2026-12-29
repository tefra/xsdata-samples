from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .cp_software_cluster_subtypes_enum import CpSoftwareClusterSubtypesEnum
from .diagnostic_event_subtypes_enum import DiagnosticEventSubtypesEnum
from .i_signal_port_subtypes_enum import ISignalPortSubtypesEnum
from .i_signal_triggering_ref_conditional import (
    ISignalTriggeringRefConditional,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .ref import Ref
from .short_name_fragment import ShortNameFragment

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ISignalPortToDiagnosticEventMapping:
    """
    This mapping is used to identify the DiagnosticEvents that are reported
    if during the reception of an ISignalGroup on a specific Ecu an error
    is detected.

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
    :ivar provider_software_cluster_ref: This reference can be used in
        an early design phase to associate an element of a diagnostic
        extract with an existing provided CPSoftwareCluster.
    :ivar requester_software_cluster_ref: This reference can be used in
        an early design phase to associate an element of a diagnostic
        extract with an existing requested CPSoftwareCluster.
    :ivar com_timeout_error_ref: Reference to a diagnostic event that is
        used if a com timeout error (ISignalGroup is not received within
        expected time) occurred.
    :ivar e_2_e_crc_error_ref: Reference to a diagnostic event that is
        used if an E2E CRC error occurred.
    :ivar e_2_e_counter_error_ref: Reference to a diagnostic event that
        is used if an E2E CRC counter error occurred.
    :ivar e_2_e_timeout_error_ref: Reference to a diagnostic event that
        is used if an E2E timeout error occurred.
    :ivar secure_onboard_com_error_ref: Reference to a diagnostic event
        that is used if a SecOc error occurred.
    :ivar data_value_error_ref: Reference to a diagnostic event that is
        used if a data value error (invalid or out of range) occurred.
    :ivar i_signal_triggerings: Reference to an ISignalTriggering of an
        ISignalGroup that is received on the ISignalPort. This property
        was modified due to atpVariation (DirectedAssociationPattern).
    :ivar i_signal_port_ref: Reference to an ISignalPort on which the
        ISignalGroup is received.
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
        name = "I-SIGNAL-PORT-TO-DIAGNOSTIC-EVENT-MAPPING"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        ISignalPortToDiagnosticEventMapping.ShortNameFragments | None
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
    annotations: ISignalPortToDiagnosticEventMapping.Annotations | None = (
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
    provider_software_cluster_ref: (
        ISignalPortToDiagnosticEventMapping.ProviderSoftwareClusterRef | None
    ) = field(
        default=None,
        metadata={
            "name": "PROVIDER-SOFTWARE-CLUSTER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    requester_software_cluster_ref: (
        ISignalPortToDiagnosticEventMapping.RequesterSoftwareClusterRef | None
    ) = field(
        default=None,
        metadata={
            "name": "REQUESTER-SOFTWARE-CLUSTER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    com_timeout_error_ref: (
        ISignalPortToDiagnosticEventMapping.ComTimeoutErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "COM-TIMEOUT-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    e_2_e_crc_error_ref: (
        ISignalPortToDiagnosticEventMapping.E2ECrcErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "E-2-E-CRC-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    e_2_e_counter_error_ref: (
        ISignalPortToDiagnosticEventMapping.E2ECounterErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "E-2-E-COUNTER-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    e_2_e_timeout_error_ref: (
        ISignalPortToDiagnosticEventMapping.E2ETimeoutErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "E-2-E-TIMEOUT-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    secure_onboard_com_error_ref: (
        ISignalPortToDiagnosticEventMapping.SecureOnboardComErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "SECURE-ONBOARD-COM-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_value_error_ref: (
        ISignalPortToDiagnosticEventMapping.DataValueErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DATA-VALUE-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    i_signal_triggerings: (
        ISignalPortToDiagnosticEventMapping.ISignalTriggerings | None
    ) = field(
        default=None,
        metadata={
            "name": "I-SIGNAL-TRIGGERINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    i_signal_port_ref: (
        ISignalPortToDiagnosticEventMapping.ISignalPortRef | None
    ) = field(
        default=None,
        metadata={
            "name": "I-SIGNAL-PORT-REF",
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
    class ProviderSoftwareClusterRef(Ref):
        dest: CpSoftwareClusterSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class RequesterSoftwareClusterRef(Ref):
        dest: CpSoftwareClusterSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ComTimeoutErrorRef(Ref):
        dest: DiagnosticEventSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class E2ECrcErrorRef(Ref):
        dest: DiagnosticEventSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class E2ECounterErrorRef(Ref):
        dest: DiagnosticEventSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class E2ETimeoutErrorRef(Ref):
        dest: DiagnosticEventSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SecureOnboardComErrorRef(Ref):
        dest: DiagnosticEventSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DataValueErrorRef(Ref):
        dest: DiagnosticEventSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ISignalTriggerings:
        i_signal_triggering_ref_conditional: list[
            ISignalTriggeringRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "I-SIGNAL-TRIGGERING-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ISignalPortRef(Ref):
        dest: ISignalPortSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
