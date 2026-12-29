from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractingParty,
    EconomicOperatorParty,
    ExpressionOfInterestDocumentReference,
    ProcurementProject,
    ProcurementProjectLotReference,
    Signature,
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
    TenderLanguageLocaleCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:ExpressionOfInterestResponse-2"


@dataclass(frozen=True, kw_only=True)
class ExpressionOfInterestResponseType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Expression Of Interest Response. Details
    - Definition: An expression of interest confirmation issued by a
      Contracting Party in reply to an expression of interest. The purpose
      of this document is to inform the Economic Operator he has been
      registered as an interested party.
    - ObjectClass: Expression Of Interest Response

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. UBL Version
          Identifier. Identifier
        - Definition: The earliest version of the UBL 2 schema for this
          document type that defines all of the elements that might be
          encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response.
          Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Expression Of Interest Response
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Contract
          Folder Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Contract
          Name. Name
        - Definition: Short title of a contract associated with this
          Expression of Interest.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    tender_language_locale_code
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Tender
          Language_ Locale Code. Code
        - Definition: A code signifying the language required for the
          tender.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTermQualifier: Tender Language
        - PropertyTerm: Locale Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Language
        - DataType: Language_ Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Response. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    expression_of_interest_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Response. Expression
          Of Interest_ Document Reference. Document Reference
        - Definition: A reference to the expression of interest document
          associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Response
        - PropertyTermQualifier: Expression Of Interest
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Response. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    economic_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Response. Economic
          Operator Party
        - Definition: The economic operator that issued the expression of
          interest and is receiving the confirmation.
        - Cardinality: 1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Economic Operator Party
        - AssociatedObjectClass: Economic Operator Party
        - RepresentationTerm: Economic Operator Party
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Response. Contracting
          Party
        - Definition: The contracting party or parties in case of joint
          procurement.
        - Cardinality: 1..n
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Response. Procurement
          Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Response. Procurement
          Project Lot Reference
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Response
        - PropertyTerm: Procurement Project Lot Reference
        - AssociatedObjectClass: Procurement Project Lot Reference
        - RepresentationTerm: Procurement Project Lot Reference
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
    tender_language_locale_code: TenderLanguageLocaleCode | None = field(
        default=None,
        metadata={
            "name": "TenderLanguageLocaleCode",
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
    expression_of_interest_document_reference: tuple[
        ExpressionOfInterestDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "ExpressionOfInterestDocumentReference",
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
    economic_operator_party: EconomicOperatorParty = field(
        metadata={
            "name": "EconomicOperatorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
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
    procurement_project: ProcurementProject | None = field(
        default=None,
        metadata={
            "name": "ProcurementProject",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    procurement_project_lot_reference: tuple[
        ProcurementProjectLotReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "ProcurementProjectLotReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class ExpressionOfInterestResponse(ExpressionOfInterestResponseType):
    """
    An expression of interest confirmation issued by a Contracting Party in
    reply to an expression of interest.

    The purpose of this document is to inform the Economic Operator he has
    been registered as an interested party.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ExpressionOfInterestResponse-2"
