from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractingParty,
    DocumentProviderParty,
    EconomicOperatorParty,
    EmploymentLegislationDocumentReference,
    EnvironmentalLegislationDocumentReference,
    FiscalLegislationDocumentReference,
    InvitationSubmissionPeriod,
    ParticipationRequestReceptionPeriod,
    ProcurementLegislationDocumentReference,
    ProcurementProject,
    ProcurementProjectLot,
    Signature,
    TenderRecipientParty,
    TenderStatusInquiryDocumentReference,
    TenderSubmissionDeadlinePeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    ContractFolderId,
    ContractName,
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProcedureCode,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:TenderStatus-2"


@dataclass(frozen=True, kw_only=True)
class TenderStatusType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Tender Status. Details
    - Definition: (Deprecated) A document sent by the Contracting Party to
      an Economic Operator describing the status of a tendering procedure.
    - EndorsedCardinality: 0
    - EndorsedCardinalityRationale: Deprecated since UBL 2.5. Use
      Procurement Status instead.
    - ObjectClass: Tender Status

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Contract Folder Identifier.
          Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Tender Status
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Contract Name. Name
        - Definition: Short title of a contract associated with this Tender.
        - Cardinality: 0..n
        - ObjectClass: Tender Status
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Tender Status
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    procedure_code
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Status. Procedure Code. Code
        - Definition: A code signifying the type of this tendering
          procedure.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Procedure Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: Open, Restricted, Negotiated
    tender_submission_deadline_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Tender Submission Deadline_
          Period. Period
        - Definition: The period during which tenders must be delivered.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Tender Submission Deadline
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    invitation_submission_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Invitation Submission_ Period.
          Period
        - Definition: The period during which invitations to tender must be
          completed and delivered.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Invitation Submission
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    participation_request_reception_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Participation Request
          Reception_ Period. Period
        - Definition: The period during which requests for participation
          must be completed and delivered.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Participation Request Reception
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    procurement_legislation_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Procurement Legislation_
          Document Reference. Document Reference
        - Definition: A reference to a document providing references to
          procurement legislation applicable to the tendering process.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Procurement Legislation
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    fiscal_legislation_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Fiscal Legislation_ Document
          Reference. Document Reference
        - Definition: A reference to a document providing references to
          fiscal legislation applicable to the tendering process.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Fiscal Legislation
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    environmental_legislation_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Environmental Legislation_
          Document Reference. Document Reference
        - Definition: A reference to a document providing references to
          environmental legislation applicable to the tendering process.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Environmental Legislation
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    employment_legislation_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Employment Legislation_
          Document Reference. Document Reference
        - Definition: A reference to a document providing references to
          employment legislation applicable to the tendering process.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Employment Legislation
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    tender_status_inquiry_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Tender Status Inquiry_
          Document Reference. Document Reference
        - Definition: A reference to a received Tender status inquiry.
        - Cardinality: 0..n
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Tender Status Inquiry
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Tender Status
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Contracting Party
        - Definition: The Contracting Party issuing the information about
          the tender status.
        - Cardinality: 1
        - ObjectClass: Tender Status
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    economic_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Economic Operator Party
        - Definition: The Economic Operator receiving the tender status
          information.
        - Cardinality: 1
        - ObjectClass: Tender Status
        - PropertyTerm: Economic Operator Party
        - AssociatedObjectClass: Economic Operator Party
        - RepresentationTerm: Economic Operator Party
    document_provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Document Provider_ Party.
          Party
        - Definition: The Party who has the Contract Documents for the
          tendering process.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Document Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tender_recipient_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Tender Recipient_ Party. Party
        - Definition: The Party who receives Tenders.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTermQualifier: Tender Recipient
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Procurement Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Tender Status
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Status. Procurement Project Lot
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Tender Status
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
    contract_name: tuple[ContractName, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ContractName",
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
    procedure_code: ProcedureCode | None = field(
        default=None,
        metadata={
            "name": "ProcedureCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    tender_submission_deadline_period: (
        TenderSubmissionDeadlinePeriod | None
    ) = field(
        default=None,
        metadata={
            "name": "TenderSubmissionDeadlinePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    invitation_submission_period: InvitationSubmissionPeriod | None = field(
        default=None,
        metadata={
            "name": "InvitationSubmissionPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    participation_request_reception_period: (
        ParticipationRequestReceptionPeriod | None
    ) = field(
        default=None,
        metadata={
            "name": "ParticipationRequestReceptionPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    procurement_legislation_document_reference: (
        ProcurementLegislationDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "ProcurementLegislationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    fiscal_legislation_document_reference: (
        FiscalLegislationDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "FiscalLegislationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    environmental_legislation_document_reference: (
        EnvironmentalLegislationDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "EnvironmentalLegislationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    employment_legislation_document_reference: (
        EmploymentLegislationDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "EmploymentLegislationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tender_status_inquiry_document_reference: tuple[
        TenderStatusInquiryDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "TenderStatusInquiryDocumentReference",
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
    contracting_party: ContractingParty = field(
        metadata={
            "name": "ContractingParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    economic_operator_party: EconomicOperatorParty = field(
        metadata={
            "name": "EconomicOperatorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    document_provider_party: DocumentProviderParty | None = field(
        default=None,
        metadata={
            "name": "DocumentProviderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tender_recipient_party: TenderRecipientParty | None = field(
        default=None,
        metadata={
            "name": "TenderRecipientParty",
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
class TenderStatus(TenderStatusType):
    """
    (Deprecated) A document sent by the Contracting Party to an Economic
    Operator describing the status of a tendering procedure.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:TenderStatus-2"
        )
