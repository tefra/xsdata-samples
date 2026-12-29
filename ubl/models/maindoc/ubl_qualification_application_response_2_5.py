from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ContractingParty,
    EconomicOperatorParty,
    Evidence,
    ProcurementProject,
    ProcurementProjectLot,
    Signature,
    TenderingCriterion,
    TenderingCriterionResponse,
)
from ..common.ubl_common_basic_components_2_5 import (
    ContractFolderId,
    ContractName,
    CopyIndicator,
    CustomizationId,
    EconomicOperatorGroupName,
    Id,
    IssueDate,
    IssueTime,
    Note,
    PreviousVersionId,
    ProcedureCode,
    ProfileExecutionId,
    ProfileId,
    QualificationApplicationTypeCode,
    UblversionId,
    Uuid,
    VersionId,
    WeightingTypeCode,
    WeightScoringMethodologyNote,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:QualificationApplicationResponse-2"


@dataclass(frozen=True, kw_only=True)
class QualificationApplicationResponseType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Qualification Application Response. Details
    - Definition: A self-declaration of an economic operator, stating that
      it does not fall under the Exclusion Grounds and that it meets the
      Selection Criteria for a specific procurement.
    - ObjectClass: Qualification Application Response

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. UBL
          Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response.
          Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response.
          Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Qualification Application Response
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Contract
          Folder Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Contract
          Name. Name
        - Definition: Short title of a contract associated with this Tender.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Issue
          Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Issue
          Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    economic_operator_group_name
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Economic
          Operator Group Name. Name
        - Definition: Economic Operator Group Name associated with this
          Qualification.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Economic Operator Group Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Version.
          Identifier
        - Definition: Indicates the current version of the Qualification
          Application Response.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Previous_
          Version. Identifier
        - Definition: Identifies the previous version of the Qualification
          Application Response which is superceded by this version.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTermQualifier: Previous
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.0
    procedure_code
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Procedure
          Code. Code
        - Definition: A code signifying the type of this tendering
          procedure.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Procedure Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: Open, Restricted, Negotiated
    qualification_application_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response.
          Qualification Application Type Code. Code
        - Definition: A code specifying the type of the Qualification
          Application.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Qualification Application Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: "Regulated", "Self-contained"
    weight_scoring_methodology_note
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Weight
          Scoring Methodology Note. Text
        - Definition: Free-form text to describe Weight Scoring Methodology.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Weight Scoring Methodology Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    weighting_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Weighting
          Type Code. Code
        - Definition: A code specifying the Weighting type
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Weighting Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: "Regulated", "Self-contained"
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Qualification Application Response. Note.
          Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response.
          Contracting Party
        - Definition: The contracting party.
        - Cardinality: 1..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    economic_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response. Economic
          Operator Party
        - Definition: The Economic Operator issuing the Qualification
          Application Response.
        - Cardinality: 1..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Economic Operator Party
        - AssociatedObjectClass: Economic Operator Party
        - RepresentationTerm: Economic Operator Party
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response.
          Procurement Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response.
          Procurement Project Lot
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Procurement Project Lot
        - AssociatedObjectClass: Procurement Project Lot
        - RepresentationTerm: Procurement Project Lot
    tendering_criterion
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response. Tendering
          Criterion
        - Definition: The criterion as described in the Qualification
          Application Request.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Tendering Criterion
        - AssociatedObjectClass: Tendering Criterion
        - RepresentationTerm: Tendering Criterion
    tendering_criterion_response
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response. Tendering
          Criterion Response
        - Definition: Each criterion requirement response.
        - Cardinality: 1..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Tendering Criterion Response
        - AssociatedObjectClass: Tendering Criterion Response
        - RepresentationTerm: Tendering Criterion Response
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response.
          Additional_ Document Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    evidence
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response. Evidence
        - Definition: The evidence supporting this criterion requirement
          response.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
        - PropertyTerm: Evidence
        - AssociatedObjectClass: Evidence
        - RepresentationTerm: Evidence
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Qualification Application Response. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Qualification Application Response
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
    contract_name: tuple[ContractName, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ContractName",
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
    economic_operator_group_name: EconomicOperatorGroupName | None = field(
        default=None,
        metadata={
            "name": "EconomicOperatorGroupName",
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
    procedure_code: ProcedureCode | None = field(
        default=None,
        metadata={
            "name": "ProcedureCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    qualification_application_type_code: (
        QualificationApplicationTypeCode | None
    ) = field(
        default=None,
        metadata={
            "name": "QualificationApplicationTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    weight_scoring_methodology_note: tuple[
        WeightScoringMethodologyNote, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "WeightScoringMethodologyNote",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    weighting_type_code: WeightingTypeCode | None = field(
        default=None,
        metadata={
            "name": "WeightingTypeCode",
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
    tendering_criterion: tuple[TenderingCriterion, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TenderingCriterion",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tendering_criterion_response: tuple[TenderingCriterionResponse, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "TenderingCriterionResponse",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
                "min_occurs": 1,
            },
        )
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
    evidence: tuple[Evidence, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Evidence",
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
class QualificationApplicationResponse(QualificationApplicationResponseType):
    """
    A self-declaration of an economic operator, stating that it does not
    fall under the Exclusion Grounds and that it meets the Selection
    Criteria for a specific procurement.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:QualificationApplicationResponse-2"
