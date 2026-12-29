from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalNoticeLanguage,
    BeneficiaryParty,
    ContractingParty,
    MinutesDocumentReference,
    OriginatorCustomerParty,
    PreviousDocumentReference,
    ProcurementProject,
    ProcurementProjectLot,
    ReceiverParty,
    Signature,
    TenderingProcess,
    TenderingTerms,
    TenderResult,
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
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    PublishAwardIndicator,
    RegulatoryDomain,
    RequestedPublicationDate,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ContractAwardNotice-2"
)


@dataclass(frozen=True, kw_only=True)
class ContractAwardNoticeType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Contract Award Notice. Details
    - Definition: A document published by a Contracting Party to announce
      the awarding of a procurement project.
    - ObjectClass: Contract Award Notice

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Contract Folder
          Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Version Identifier.
          Identifier
        - Definition: An identifier of the current version of the Contract
          Award Notice.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Previous_ Version
          Identifier. Identifier
        - Definition: An identifier of the previous version of the Contract
          Award Notice which is superceded by this version.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Previous
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    requested_publication_date
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Requested_ Publication
          Date. Date
        - Definition: The requested publication date for this Contract Award
          Notice.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Requested
        - PropertyTerm: Publication Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    regulatory_domain
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Regulatory Domain.
          Text
        - Definition: Information about the law that defines the regulatory
          domain.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Regulatory Domain
        - RepresentationTerm: Text
        - DataType: Text. Type
    notice_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Notice Type Code. Code
        - Definition: The type of notice (CAN general, CAN social, Design)
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Notice Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    publish_award_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Publish Award
          Indicator. Indicator
        - Definition: An indicator specifying if the notice is published for
          service contracts within certain service categories (true) or not
          (false).
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Publish Award Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    notice_language_code
        - ComponentType: BBIE
        - DictionaryEntryName: Contract Award Notice. Notice_ Language Code.
          Code
        - Definition: The language used for this contract award notice.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Notice
        - PropertyTerm: Language Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Language
        - DataType: Language_ Code. Type
    additional_notice_language
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Additional Notice_
          Language. Language
        - Definition: An additional official language used in this contract
          award notice.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Additional Notice
        - PropertyTerm: Language
        - AssociatedObjectClass: Language
        - RepresentationTerm: Language
    previous_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Previous_ Document
          Reference. Document Reference
        - Definition: A reference to a previously sent document.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Previous
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    minutes_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Minutes_ Document
          Reference. Document Reference
        - Definition: A reference to a set of minutes.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Minutes
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Contracting Party
        - Definition: The contracting party or parties in case of joint
          procurement.
        - Cardinality: 1..n
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Originator_ Customer
          Party. Customer Party
        - Definition: The party who originated Order.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Beneficiary_ Party.
          Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Receiver_ Party. Party
        - Definition: The Party who receives this Document.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tendering_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Tendering Terms
        - Definition: The tendering terms associated with this tendering
          process.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Tendering Terms
        - AssociatedObjectClass: Tendering Terms
        - RepresentationTerm: Tendering Terms
    tendering_process
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Tendering Process
        - Definition: A description of the tendering process itself.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Tendering Process
        - AssociatedObjectClass: Tendering Process
        - RepresentationTerm: Tendering Process
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Procurement Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Procurement Project
          Lot
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Procurement Project Lot
        - AssociatedObjectClass: Procurement Project Lot
        - RepresentationTerm: Procurement Project Lot
    tender_result
        - ComponentType: ASBIE
        - DictionaryEntryName: Contract Award Notice. Tender Result
        - Definition: A result of the bid opening in the tendering process.
        - Cardinality: 1..n
        - ObjectClass: Contract Award Notice
        - PropertyTerm: Tender Result
        - AssociatedObjectClass: Tender Result
        - RepresentationTerm: Tender Result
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
    contract_folder_id: ContractFolderId = field(
        metadata={
            "name": "ContractFolderID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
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
    publish_award_indicator: PublishAwardIndicator | None = field(
        default=None,
        metadata={
            "name": "PublishAwardIndicator",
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
    previous_document_reference: tuple[PreviousDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PreviousDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    minutes_document_reference: tuple[MinutesDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "MinutesDocumentReference",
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
    originator_customer_party: OriginatorCustomerParty | None = field(
        default=None,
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
    tender_result: tuple[TenderResult, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TenderResult",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class ContractAwardNotice(ContractAwardNoticeType):
    """
    A document published by a Contracting Party to announce the awarding of
    a procurement project.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ContractAwardNotice-2"
