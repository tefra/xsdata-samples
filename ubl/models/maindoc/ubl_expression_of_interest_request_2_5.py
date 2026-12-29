from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractingParty,
    DocumentReference,
    EconomicOperatorParty,
    ProcurementProject,
    ProcurementProjectLotReference,
    Signature,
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
    PreferredLanguageLocaleCode,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:ExpressionOfInterestRequest-2"


@dataclass(frozen=True, kw_only=True)
class ExpressionOfInterestRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Expression Of Interest Request. Details
    - Definition: An expression of interest to a tendering process. An
      Economic Operator can demonstrate interest in a tendering process
      issuing an Expression Of Interest document to the contracting party.
      Upon reception, the Contracting Party registers the interest of the
      Economic Operator sending the relevant information for the tendering
      process.
    - ObjectClass: Expression Of Interest Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. UBL Version
          Identifier. Identifier
        - Definition: The earliest version of the UBL 2 schema for this
          document type that defines all of the elements that might be
          encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Expression Of Interest Request
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Contract
          Folder Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Contract
          Name. Name
        - Definition: Short title of a contract associated with this
          Expression of Interest.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    preferred_language_locale_code
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Preferred
          Language_ Locale Code. Code
        - Definition: A code signifying the locale in which the language in
          the required documents is preferred.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTermQualifier: Preferred Language
        - PropertyTerm: Locale Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Language
        - DataType: Language_ Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Expression Of Interest Request. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Validity_
          Period. Period
        - Definition: The period for which the expression of interest is
          valid.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Document
          Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    economic_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Economic
          Operator Party
        - Definition: The Economic Operator issuing the expression of
          interest.
        - Cardinality: 1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Economic Operator Party
        - AssociatedObjectClass: Economic Operator Party
        - RepresentationTerm: Economic Operator Party
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Contracting
          Party
        - Definition: The Contracting Party or the contracting parties in
          case of joint procurement.
        - Cardinality: 1..n
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Procurement
          Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Expression Of Interest Request
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Expression Of Interest Request. Procurement
          Project Lot Reference
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Expression Of Interest Request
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
    preferred_language_locale_code: PreferredLanguageLocaleCode | None = field(
        default=None,
        metadata={
            "name": "PreferredLanguageLocaleCode",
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
class ExpressionOfInterestRequest(ExpressionOfInterestRequestType):
    """
    An expression of interest to a tendering process.

    An Economic Operator can demonstrate interest in a tendering process
    issuing an Expression Of Interest document to the contracting party.
    Upon reception, the Contracting Party registers the interest of the
    Economic Operator sending the relevant information for the tendering
    process.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ExpressionOfInterestRequest-2"
