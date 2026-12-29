from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalNoticeLanguage,
    BeneficiaryParty,
    ContractingParty,
    DocumentReference,
    OriginatorCustomerParty,
    ProcurementProject,
    ProcurementProjectLot,
    ReceiverParty,
    Signature,
    TenderingProcess,
    TenderingTerms,
)
from ..common.ubl_common_basic_components_2_5 import (
    ContractFolderId,
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    NoticeLanguageCode,
    NoticeTypeCode,
    PlannedDate,
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    RegulatoryDomain,
    RequestedPublicationDate,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:PriorInformationNotice-2"
)


@dataclass(frozen=True, kw_only=True)
class PriorInformationNoticeType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Prior Information Notice. Details
    - Definition: A document used by a contracting party to declare the
      intention to buy goods, services, or works during a specified period.
    - ObjectClass: Prior Information Notice

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Contract Folder
          Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Version Identifier.
          Identifier
        - Definition: An identifier of the current version of the Prior
          Information Notice.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Previous_ Version
          Identifier. Identifier
        - Definition: An identifier of the previous version of the Prior
          Information Notice which is superceded by this version.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Previous
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    requested_publication_date
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Requested_
          Publication Date. Date
        - Definition: The requested publication date for this Prior
          Information Notice.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Requested
        - PropertyTerm: Publication Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    planned_date
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Planned Date. Date
        - Definition: The date planned by the Contracting Party for
          publication of the contract notice.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Planned Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    regulatory_domain
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Regulatory Domain.
          Text
        - Definition: Information about the law that defines the regulatory
          domain.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Regulatory Domain
        - RepresentationTerm: Text
        - DataType: Text. Type
    notice_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Notice Type Code.
          Code
        - Definition: The type of notice (PIN, Qualification, Reduce
          time...)
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Notice Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    notice_language_code
        - ComponentType: BBIE
        - DictionaryEntryName: Prior Information Notice. Notice_ Language
          Code. Code
        - Definition: The language used for this prior information notice.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Notice
        - PropertyTerm: Language Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Language
        - DataType: Language_ Code. Type
    additional_notice_language
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Additional Notice_
          Language. Language
        - Definition: An additional official language used for this prior
          information notice.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Additional Notice
        - PropertyTerm: Language
        - AssociatedObjectClass: Language
        - RepresentationTerm: Language
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Contracting Party
        - Definition: The contracting party or parties in case of joint
          procurement.
        - Cardinality: 1..n
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Originator_
          Customer Party. Customer Party
        - Definition: A party who originated the tendering process.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Beneficiary_ Party.
          Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Receiver_ Party.
          Party
        - Definition: The Party receiving this Document.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tendering_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Tendering Terms
        - Definition: The tendering terms associated with this tendering
          process.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Tendering Terms
        - AssociatedObjectClass: Tendering Terms
        - RepresentationTerm: Tendering Terms
    tendering_process
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Tendering Process
        - Definition: A description of the tendering process itself.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Tendering Process
        - AssociatedObjectClass: Tendering Process
        - RepresentationTerm: Tendering Process
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Procurement Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot
        - ComponentType: ASBIE
        - DictionaryEntryName: Prior Information Notice. Procurement Project
          Lot
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Prior Information Notice
        - PropertyTerm: Procurement Project Lot
        - AssociatedObjectClass: Procurement Project Lot
        - RepresentationTerm: Procurement Project Lot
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
    id: Id | None = field(
        default=None,
        metadata={
            "name": "ID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    copy_indicator: CopyIndicator | None = field(
        default=None,
        metadata={
            "name": "CopyIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    uuid: Uuid | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    contract_folder_id: ContractFolderId | None = field(
        default=None,
        metadata={
            "name": "ContractFolderID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_date: IssueDate = field(
        metadata={
            "name": "IssueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    issue_time: IssueTime | None = field(
        default=None,
        metadata={
            "name": "IssueTime",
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
    previous_version_id: PreviousVersionId | None = field(
        default=None,
        metadata={
            "name": "PreviousVersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    requested_publication_date: RequestedPublicationDate | None = field(
        default=None,
        metadata={
            "name": "RequestedPublicationDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    planned_date: PlannedDate | None = field(
        default=None,
        metadata={
            "name": "PlannedDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    regulatory_domain: tuple[RegulatoryDomain, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RegulatoryDomain",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    notice_type_code: NoticeTypeCode | None = field(
        default=None,
        metadata={
            "name": "NoticeTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    notice_language_code: NoticeLanguageCode | None = field(
        default=None,
        metadata={
            "name": "NoticeLanguageCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    additional_notice_language: tuple[AdditionalNoticeLanguage, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "AdditionalNoticeLanguage",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    document_reference: tuple[DocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentReference",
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
    contracting_party: tuple[ContractingParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ContractingParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    originator_customer_party: tuple[OriginatorCustomerParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OriginatorCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    beneficiary_party: tuple[BeneficiaryParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BeneficiaryParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    receiver_party: ReceiverParty | None = field(
        default=None,
        metadata={
            "name": "ReceiverParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tendering_terms: TenderingTerms | None = field(
        default=None,
        metadata={
            "name": "TenderingTerms",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tendering_process: TenderingProcess | None = field(
        default=None,
        metadata={
            "name": "TenderingProcess",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    procurement_project: ProcurementProject | None = field(
        default=None,
        metadata={
            "name": "ProcurementProject",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    procurement_project_lot: tuple[ProcurementProjectLot, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ProcurementProjectLot",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class PriorInformationNotice(PriorInformationNoticeType):
    """
    A document used by a contracting party to declare the intention to buy
    goods, services, or works during a specified period.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:PriorInformationNotice-2"
