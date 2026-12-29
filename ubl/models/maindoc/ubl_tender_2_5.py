from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    BeneficiaryParty,
    CallForTenderDocumentReference,
    ContractingParty,
    DocumentReference,
    OriginatorCustomerParty,
    Signature,
    SubcontractorParty,
    TenderedProject,
    TendererParty,
    TendererQualificationDocumentReference,
    ValidityPeriod,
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
    TenderTypeCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Tender-2"


@dataclass(frozen=True, kw_only=True)
class TenderType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Tender. Details
    - Definition: A document whereby an economic operator (the tenderer)
      makes a formal offer (the tender) to a contracting authority to
      execute an order for the supply or purchase of goods, or for the
      execution of work, according to the terms of a proposed contract.
    - ObjectClass: Tender

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Tender
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Tender
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    tender_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Tender Type Code. Code
        - Definition: A code to specify the type of tender (economical or
          objective criteria versus technical or subjective criteria)
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: Tender Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Contract Folder Identifier.
          Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 1
        - ObjectClass: Tender
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Tender
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Contract Name. Name
        - Definition: Short title of a contract associated with this Tender.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Tender. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Validity_ Period. Period
        - Definition: The period for which the Tender is valid.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    call_for_tender_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Call For Tender_ Document Reference.
          Document Reference
        - Definition: A reference to the call for tender document of which
          this tender result of.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTermQualifier: Call For Tender
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    tenderer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Tenderer_ Party. Party
        - Definition: The Party who submits this Tender.
        - Cardinality: 1..n
        - ObjectClass: Tender
        - PropertyTermQualifier: Tenderer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tenderer_qualification_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Tenderer Qualification_ Document
          Reference. Document Reference
        - Definition: A reference to the tenderer qualification document
          that has been used to qualify the tenderer.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTermQualifier: Tenderer Qualification
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    subcontractor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Subcontractor_ Party. Party
        - Definition: The Subcontractor or other Tenderer who participates
          in the same Tender.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTermQualifier: Subcontractor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Contracting Party
        - Definition: The contracting party.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Originator_ Customer Party. Customer
          Party
        - Definition: The party originating the Tender.
        - Cardinality: 0..1
        - ObjectClass: Tender
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Beneficiary_ Party. Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Tender
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tendered_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender. Tendered Project
        - Definition: A project with which this Tender is associated. A
          single Tender can be used to bid for one project, multiple
          projects, or the global project.
        - Cardinality: 1..n
        - ObjectClass: Tender
        - PropertyTerm: Tendered Project
        - AssociatedObjectClass: Tendered Project
        - RepresentationTerm: Tendered Project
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
    tender_type_code: TenderTypeCode | None = field(
        default=None,
        metadata={
            "name": "TenderTypeCode",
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
    validity_period: ValidityPeriod | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    call_for_tender_document_reference: (
        CallForTenderDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "CallForTenderDocumentReference",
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
    tenderer_party: tuple[TendererParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TendererParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    tenderer_qualification_document_reference: (
        TendererQualificationDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "TendererQualificationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    subcontractor_party: tuple[SubcontractorParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "SubcontractorParty",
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
    tendered_project: tuple[TenderedProject, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TenderedProject",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class Tender(TenderType):
    """
    A document whereby an economic operator (the tenderer) makes a formal
    offer (the tender) to a contracting authority to execute an order for
    the supply or purchase of goods, or for the execution of work,
    according to the terms of a proposed contract.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Tender-2"
