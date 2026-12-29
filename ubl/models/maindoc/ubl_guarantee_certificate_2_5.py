from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ApplicablePeriod,
    ApplicableRegulation,
    BeneficiaryParty,
    GuaranteeDocumentReference,
    GuarantorParty,
    ImmobilizedSecurity,
    InterestedParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    ConstitutionCode,
    ContractFolderId,
    CopyIndicator,
    CustomizationId,
    GuaranteeTypeCode,
    Id,
    IssueDate,
    IssueTime,
    LiabilityAmount,
    Note,
    ProfileExecutionId,
    ProfileId,
    Purpose,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:GuaranteeCertificate-2"
)


@dataclass(frozen=True, kw_only=True)
class GuaranteeCertificateType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Guarantee Certificate. Details
    - Definition: A document to notify the deposit of a Guarantee, such as
      a bid bond.
    - ObjectClass: Guarantee Certificate

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Contract Folder
          Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    guarantee_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Guarantee Type Code.
          Code
        - Definition: A code signifying the type of the Guarantee.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Guarantee Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    purpose
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Purpose. Text
        - Definition: A textual description of the purpose of the Guarantee.
        - Cardinality: 0..n
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Purpose
        - RepresentationTerm: Text
        - DataType: Text. Type
    liability_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Liability. Amount
        - Definition: The liability amount (a monetary value) in the
          Guarantee.
        - Cardinality: 1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Liability
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    constitution_code
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Constitution Code.
          Code
        - Definition: The code stating the constitution means of the
          Guarantee.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Constitution Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Guarantee Certificate. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    applicable_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Applicable_ Period.
          Period
        - Definition: The specified period in the tendering process for
          which this Guarantee is effective
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Applicable
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    applicable_regulation
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Applicable_
          Regulation. Regulation
        - Definition: A reference to an applicable regulation.
        - Cardinality: 0..n
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Applicable
        - PropertyTerm: Regulation
        - AssociatedObjectClass: Regulation
        - RepresentationTerm: Regulation
    guarantee_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Guarantee_ Document
          Reference. Document Reference
        - Definition: A reference to a legal document.
        - Cardinality: 0..n
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Guarantee
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    immobilized_security
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Immobilized Security
        - Definition: Details of an immobilized security.
        - Cardinality: 0..n
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Immobilized Security
        - AssociatedObjectClass: Immobilized Security
        - RepresentationTerm: Immobilized Security
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Guarantee Certificate
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Guarantor_ Party.
          Party
        - Definition: The guarantee creditor organisation who has the
          authority to charge bid bond guarantee credit.
        - Cardinality: 1
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    interested_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Interested_ Party.
          Party
        - Definition: The Party who deposits the bid bond guarantee.
        - Cardinality: 1
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Interested
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Guarantee Certificate. Beneficiary_ Party.
          Party
        - Definition: The recipient who benefits from the bid bond
          guarantee.
        - Cardinality: 0..1
        - ObjectClass: Guarantee Certificate
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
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
    guarantee_type_code: GuaranteeTypeCode | None = field(
        default=None,
        metadata={
            "name": "GuaranteeTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    purpose: tuple[Purpose, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Purpose",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    liability_amount: LiabilityAmount = field(
        metadata={
            "name": "LiabilityAmount",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    constitution_code: ConstitutionCode | None = field(
        default=None,
        metadata={
            "name": "ConstitutionCode",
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
    applicable_period: ApplicablePeriod | None = field(
        default=None,
        metadata={
            "name": "ApplicablePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    applicable_regulation: tuple[ApplicableRegulation, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ApplicableRegulation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    guarantee_document_reference: tuple[GuaranteeDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "GuaranteeDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    immobilized_security: tuple[ImmobilizedSecurity, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ImmobilizedSecurity",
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
    guarantor_party: GuarantorParty = field(
        metadata={
            "name": "GuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    interested_party: InterestedParty = field(
        metadata={
            "name": "InterestedParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    beneficiary_party: BeneficiaryParty | None = field(
        default=None,
        metadata={
            "name": "BeneficiaryParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class GuaranteeCertificate(GuaranteeCertificateType):
    """
    A document to notify the deposit of a Guarantee, such as a bid bond.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:GuaranteeCertificate-2"
