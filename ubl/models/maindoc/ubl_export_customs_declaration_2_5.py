from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    CustomsDeclaration,
    ExporterParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    ExportReasonCode,
    ExportTypeCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ExportCustomsDeclaration-2"
)


@dataclass(frozen=True, kw_only=True)
class ExportCustomsDeclarationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Export Customs Declaration. Details
    - Definition: A customs declaration document for exporting goods
    - ObjectClass: Export Customs Declaration

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    export_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Export_ Type
          Code. Code
        - Definition: A code specifying the type of export
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTermQualifier: Export
        - PropertyTerm: Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    export_reason_code
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Export_ Reason
          Code. Code
        - Definition: A code specifying the reason for the goods being
          exported
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTermQualifier: Export
        - PropertyTerm: Reason Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Export Customs Declaration. Version.
          Identifier
        - Definition: Identifies the current version of this export customs
          declaration
        - Cardinality: 0..1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    exporter_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Export Customs Declaration. Exporter_ Party.
          Party
        - Definition: The Party who exports the goods or has similar right
          of disposal over them at the time of export.
        - Cardinality: 1
        - ObjectClass: Export Customs Declaration
        - PropertyTermQualifier: Exporter
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Exporter (WCO ID 41 and 42)
    customs_declaration
        - ComponentType: ASBIE
        - DictionaryEntryName: Export Customs Declaration. Customs
          Declaration
        - Definition: The reference to the customs declaration of the goods
          being exported.
        - Cardinality: 1
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Customs Declaration
        - AssociatedObjectClass: Customs Declaration
        - RepresentationTerm: Customs Declaration
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Export Customs Declaration. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Export Customs Declaration
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    """

    ublextensions: Ublextensions | None = field(
        default=None,
        metadata={
            "name": "UBLExtensions",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonExtensionComponents-2",
        },
    )
    ublversion_id: UblversionId | None = field(
        default=None,
        metadata={
            "name": "UBLVersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    customization_id: CustomizationId | None = field(
        default=None,
        metadata={
            "name": "CustomizationID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    profile_id: ProfileId | None = field(
        default=None,
        metadata={
            "name": "ProfileID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    profile_execution_id: ProfileExecutionId | None = field(
        default=None,
        metadata={
            "name": "ProfileExecutionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    id: Id = field(
        metadata={
            "name": "ID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    uuid: Uuid | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_date: IssueDate | None = field(
        default=None,
        metadata={
            "name": "IssueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_time: IssueTime | None = field(
        default=None,
        metadata={
            "name": "IssueTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    export_type_code: ExportTypeCode | None = field(
        default=None,
        metadata={
            "name": "ExportTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    export_reason_code: ExportReasonCode | None = field(
        default=None,
        metadata={
            "name": "ExportReasonCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    exporter_party: ExporterParty = field(
        metadata={
            "name": "ExporterParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    customs_declaration: CustomsDeclaration = field(
        metadata={
            "name": "CustomsDeclaration",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class ExportCustomsDeclaration(ExportCustomsDeclarationType):
    """
    A customs declaration document for exporting goods.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ExportCustomsDeclaration-2"
