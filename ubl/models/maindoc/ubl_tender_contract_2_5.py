from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractDocumentReference,
    ContractingParty,
    EconomicOperatorParty,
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
    ContractName,
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    PublishAwardIndicator,
    RegulatoryDomain,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:TenderContract-2"


@dataclass(frozen=True, kw_only=True)
class TenderContractType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Tender Contract. Details
    - Definition: A document published by a Contracting Party to announce
      the awarding of a procurement project.
    - ObjectClass: Tender Contract

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Tender Contract
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Contract Folder Identifier.
          Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 1
        - ObjectClass: Tender Contract
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Tender Contract
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Contract Name. Name
        - Definition: Short title of a contract associated with this Tender.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    regulatory_domain
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Regulatory Domain. Text
        - Definition: Information about the law that defines the regulatory
          domain.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Regulatory Domain
        - RepresentationTerm: Text
        - DataType: Text. Type
    publish_award_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Contract. Publish Award Indicator.
          Indicator
        - Definition: An indicator specifying if the notice is published for
          service contracts within certain service categories (true) or not
          (false).
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Publish Award Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    previous_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Previous_ Document
          Reference. Document Reference
        - Definition: A reference to a previously sent document.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTermQualifier: Previous
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Contract_ Document
          Reference. Document Reference
        - Definition: A reference to a set of minutes.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTermQualifier: Contract
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Contracting Party
        - Definition: The contracting party.
        - Cardinality: 1..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    economic_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Economic Operator Party
        - Definition: The Economic Operator issuing the inquiry on the
          status of a tendering process.
        - Cardinality: 1..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Economic Operator Party
        - AssociatedObjectClass: Economic Operator Party
        - RepresentationTerm: Economic Operator Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Receiver_ Party. Party
        - Definition: The Party who receives this Document.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tendering_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Tendering Terms
        - Definition: The tendering terms associated with this tendering
          process.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Tendering Terms
        - AssociatedObjectClass: Tendering Terms
        - RepresentationTerm: Tendering Terms
    tendering_process
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Tendering Process
        - Definition: A description of the tendering process itself.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Tendering Process
        - AssociatedObjectClass: Tendering Process
        - RepresentationTerm: Tendering Process
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Procurement Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Tender Contract
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Procurement Project Lot
        - Definition: Lots that were awarded to the economic operator that
          can be grouped in the same contract.
        - Cardinality: 0..n
        - ObjectClass: Tender Contract
        - PropertyTerm: Procurement Project Lot
        - AssociatedObjectClass: Procurement Project Lot
        - RepresentationTerm: Procurement Project Lot
    tender_result
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Contract. Tender Result
        - Definition: A result of the bid opening in the tendering process.
        - Cardinality: 1..n
        - ObjectClass: Tender Contract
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
    regulatory_domain: tuple[RegulatoryDomain, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RegulatoryDomain",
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
    previous_document_reference: tuple[PreviousDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PreviousDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    contract_document_reference: tuple[ContractDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ContractDocumentReference",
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
    economic_operator_party: tuple[EconomicOperatorParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "EconomicOperatorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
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
class TenderContract(TenderContractType):
    """
    A document published by a Contracting Party to announce the awarding of
    a procurement project.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:TenderContract-2"
        )
