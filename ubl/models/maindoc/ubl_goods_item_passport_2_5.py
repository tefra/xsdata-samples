from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    DocumentDistribution,
    ExportingCustomsParty,
    ExportingGuarantorParty,
    GoodsItemPassportCounterfoil,
    HolderParty,
    ImportingCustomsParty,
    ImportingGuarantorParty,
    IssuerEndorsement,
    IssuerParty,
    RepresentativeParty,
    Shipment,
    Signature,
    ValidityPeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    ExportReason,
    ExportReasonCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    Status,
    StatusCode,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:GoodsItemPassport-2"
)


@dataclass(frozen=True, kw_only=True)
class GoodsItemPassportType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Goods Item Passport. Details
    - Definition: A document providing a temporary export license, also
      knowned as an ATA Carnet
    - ObjectClass: Goods Item Passport
    - AlternativeBusinessTerms: ATA Carnet

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Status. Code
        - Definition: The reason for importing the goods, expressed as a
          code.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Status
        - RepresentationTerm: Code
        - DataType: Code. Type
    status
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Status. Text
        - Definition: The reason for importing the goods, expressed as text
          in one or more languages.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Status
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Version. Identifier
        - Definition: Identifies the current version of this request for
          proof
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    export_reason_code
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Export_ Reason. Code
        - Definition: The reason for importing the goods, expressed as a
          code
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Export
        - PropertyTerm: Reason
        - RepresentationTerm: Code
        - DataType: Code. Type
    export_reason
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Passport. Export_ Reason. Text
        - Definition: The reason for importing the goods, expressed as text
          in one or more languages
        - Cardinality: 0..n
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Export
        - PropertyTerm: Reason
        - RepresentationTerm: Text
        - DataType: Text. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Validity_ Period. Period
        - Definition: The period within which this Goods Item Passport is
          valid
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    issuer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Issuer_ Party. Party
        - Definition: The Party who issues this Goods Item Passport.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Issuer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    holder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Holder_ Party. Party
        - Definition: The Party who holds the Goods Item Passport. This
          Party is normally the temporary exporter of the Goods.
        - Cardinality: 1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Holder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    representative_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Representative_ Party.
          Party
        - Definition: The Party who accompanies the Goods while temporarily
          exported.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Representative
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    exporting_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Exporting Guarantor_
          Party. Party
        - Definition: The Party who provides a guarantee for the Goods while
          being temporarily exported. This Party is normally a chamber of
          commerce.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Exporting Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    importing_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Importing Guarantor_
          Party. Party
        - Definition: The Party who provides a guarantee for the Goods while
          being temporarily imported. This Party is normally a chamber of
          commerce.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Importing Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    exporting_customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Exporting Customs_
          Party. Party
        - Definition: The Party who is competent of Customs in the exporting
          country.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Exporting Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    importing_customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Importing Customs_
          Party. Party
        - Definition: The Party who is competent of Customs in the importing
          country.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Importing Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Shipment
        - Definition: The reference to the shipment of the goods included
          under this Goods Item Passport
        - Cardinality: 1
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    goods_item_passport_counterfoil
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Goods Item Passport
          Counterfoil
        - Definition: One or more counterfoils associated with this Goods
          Item Passport
        - Cardinality: 1..n
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Goods Item Passport Counterfoil
        - AssociatedObjectClass: Goods Item Passport Counterfoil
        - RepresentationTerm: Goods Item Passport Counterfoil
        - AlternativeBusinessTerms: ATA Carnet counterfoil
    issuer_endorsement
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Issuer_ Endorsement.
          Endorsement
        - Definition: A reference to the issuer's endorsement of this Goods
          Item Passport
        - Cardinality: 0..1
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Issuer
        - PropertyTerm: Endorsement
        - AssociatedObjectClass: Endorsement
        - RepresentationTerm: Endorsement
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Additional_ Document
          Reference. Document Reference
        - Definition: One or more references to additional documents related
          to this Goods Item Passport
        - Cardinality: 0..n
        - ObjectClass: Goods Item Passport
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    document_distribution
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Document Distribution
        - Definition: One or more parties to whom this document is
          distributed
        - Cardinality: 0..n
        - ObjectClass: Goods Item Passport
        - PropertyTerm: Document Distribution
        - AssociatedObjectClass: Document Distribution
        - RepresentationTerm: Document Distribution
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Passport. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Passport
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
    status_code: StatusCode | None = field(
        default=None,
        metadata={
            "name": "StatusCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    status: tuple[Status, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Status",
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
    export_reason_code: ExportReasonCode | None = field(
        default=None,
        metadata={
            "name": "ExportReasonCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    export_reason: tuple[ExportReason, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ExportReason",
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
    issuer_party: IssuerParty | None = field(
        default=None,
        metadata={
            "name": "IssuerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    holder_party: HolderParty = field(
        metadata={
            "name": "HolderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    representative_party: RepresentativeParty | None = field(
        default=None,
        metadata={
            "name": "RepresentativeParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    exporting_guarantor_party: ExportingGuarantorParty | None = field(
        default=None,
        metadata={
            "name": "ExportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    importing_guarantor_party: ImportingGuarantorParty | None = field(
        default=None,
        metadata={
            "name": "ImportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    exporting_customs_party: ExportingCustomsParty | None = field(
        default=None,
        metadata={
            "name": "ExportingCustomsParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    importing_customs_party: ImportingCustomsParty | None = field(
        default=None,
        metadata={
            "name": "ImportingCustomsParty",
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
    goods_item_passport_counterfoil: tuple[
        GoodsItemPassportCounterfoil, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "GoodsItemPassportCounterfoil",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    issuer_endorsement: IssuerEndorsement | None = field(
        default=None,
        metadata={
            "name": "IssuerEndorsement",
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
    document_distribution: tuple[DocumentDistribution, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentDistribution",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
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
class GoodsItemPassport(GoodsItemPassportType):
    """
    A document providing a temporary export license, also knowned as an ATA
    Carnet.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:GoodsItemPassport-2"
        )
