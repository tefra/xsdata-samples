from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ApplicableTerritoryAddress,
    ApplicantParty,
    Attestation,
    ConsigneeParty,
    ConsignorParty,
    ExporterParty,
    FreightForwarderParty,
    GoodsProcessing,
    ImporterParty,
    IssuerParty,
    LegalAuthorityParty,
    OriginalDocumentReference,
    PreviousDocumentReference,
    Shipment,
    Signature,
    ValidityPeriod,
    WarehouseParty,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    TypeCode,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:GoodsCertificate-2"
)


@dataclass(frozen=True, kw_only=True)
class GoodsCertificateType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Goods Certificate. Details
    - Definition: A document that describes a certificate of goods for
      importation and exportation
    - ObjectClass: Goods Certificate

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Type Code. Code
        - Definition: A code specifying the type of goods certificate
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Description. Text
        - Definition: Textual description of this goods certificate
        - Cardinality: 0..n
        - ObjectClass: Goods Certificate
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Goods Certificate
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Certificate. Version. Identifier
        - Definition: Identifies the current version of this goods
          certificate
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Validity_ Period. Period
        - Definition: The period of time for which this goods certificate is
          considered valid
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    applicable_territory_address
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Applicable Territory_
          Address. Address
        - Definition: A geographic area where this goods certificate is
          valid
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Applicable Territory
        - PropertyTerm: Address
        - AssociatedObjectClass: Address
        - RepresentationTerm: Address
    exporter_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Exporter_ Party. Party
        - Definition: The Party who exports the goods or has similar right
          of disposal over them at the time of export.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Exporter
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Exporter (WCO ID 41 and 42)
    importer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Importer_ Party. Party
        - Definition: The Party who imports the goods, or on whose behalf
          the goods are being imported.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Importer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Importer (WCO ID 39 and 40)
    warehouse_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Warehouse_ Party. Party
        - Definition: The Party who is responsible for storing the Goods.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Warehouse
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Consignor_ Party. Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Consignee_ Party. Party
        - Definition: The Party who receives the goods.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Consignee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Freight Forwarder_ Party.
          Party
        - Definition: The Party who combines individual smaller consignments
          into a single larger shipment (a so-called consolidated
          consignment or shipment) which is sent to a counterpart who
          mirrors the consolidator's activity by dividing the consolidated
          consignment into its original components.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    issuer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Issuer_ Party. Party
        - Definition: The Party who issues this Goods Certificate.
        - Cardinality: 1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Issuer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    legal_authority_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Legal Authority_ Party.
          Party
        - Definition: The legal Authority, when different from the issuer,
          who sanctions this Goods Certificate.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Legal Authority
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    applicant_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Applicant_ Party. Party
        - Definition: The Party who applies for this Goods Certificate.
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Applicant
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Shipment
        - Definition: The shipment for which this goods certificate is
          issued
        - Cardinality: 1
        - ObjectClass: Goods Certificate
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    attestation
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Attestation
        - Definition: Any attestations made for the goods related to this
          goods certificate
        - Cardinality: 0..n
        - ObjectClass: Goods Certificate
        - PropertyTerm: Attestation
        - AssociatedObjectClass: Attestation
        - RepresentationTerm: Attestation
    goods_processing
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Goods Processing
        - Definition: Any processing that the goods have been undergoing
        - Cardinality: 0..n
        - ObjectClass: Goods Certificate
        - PropertyTerm: Goods Processing
        - AssociatedObjectClass: Goods Processing
        - RepresentationTerm: Goods Processing
    original_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Original_ Document
          Reference. Document Reference
        - Definition: A reference to the original version of the goods
          certificate
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Original
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    previous_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Previous_ Document
          Reference. Document Reference
        - Definition: A reference to the previous version of the goods
          certificate
        - Cardinality: 0..1
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Previous
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this goods certificate
        - Cardinality: 0..n
        - ObjectClass: Goods Certificate
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Certificate. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Goods Certificate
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
    type_code: TypeCode | None = field(
        default=None,
        metadata={
            "name": "TypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    description: tuple[Description, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Description",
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
    validity_period: ValidityPeriod | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    applicable_territory_address: ApplicableTerritoryAddress | None = field(
        default=None,
        metadata={
            "name": "ApplicableTerritoryAddress",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    exporter_party: ExporterParty | None = field(
        default=None,
        metadata={
            "name": "ExporterParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    importer_party: ImporterParty | None = field(
        default=None,
        metadata={
            "name": "ImporterParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    warehouse_party: WarehouseParty | None = field(
        default=None,
        metadata={
            "name": "WarehouseParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    consignor_party: ConsignorParty | None = field(
        default=None,
        metadata={
            "name": "ConsignorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    consignee_party: ConsigneeParty | None = field(
        default=None,
        metadata={
            "name": "ConsigneeParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    freight_forwarder_party: FreightForwarderParty | None = field(
        default=None,
        metadata={
            "name": "FreightForwarderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    issuer_party: IssuerParty = field(
        metadata={
            "name": "IssuerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    legal_authority_party: LegalAuthorityParty | None = field(
        default=None,
        metadata={
            "name": "LegalAuthorityParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    applicant_party: ApplicantParty | None = field(
        default=None,
        metadata={
            "name": "ApplicantParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    shipment: Shipment = field(
        metadata={
            "name": "Shipment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    attestation: tuple[Attestation, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Attestation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    goods_processing: tuple[GoodsProcessing, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "GoodsProcessing",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    original_document_reference: OriginalDocumentReference | None = field(
        default=None,
        metadata={
            "name": "OriginalDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    previous_document_reference: PreviousDocumentReference | None = field(
        default=None,
        metadata={
            "name": "PreviousDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    additional_document_reference: tuple[AdditionalDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "AdditionalDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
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
class GoodsCertificate(GoodsCertificateType):
    """
    A document that describes a certificate of goods for importation and
    exportation.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:GoodsCertificate-2"
        )
