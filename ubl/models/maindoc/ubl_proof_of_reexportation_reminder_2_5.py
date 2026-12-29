from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ExportingGuarantorParty,
    GoodsItemPassportCounterfoil,
    ImportingCustomsParty,
    ImportingGuarantorParty,
    IssuerEndorsement,
    PaymentTerms,
    ProofOfReexportationRequestDocumentReference,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    GoodsItemPassportId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProcedureCode,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:ProofOfReexportationReminder-2"


@dataclass(frozen=True, kw_only=True)
class ProofOfReexportationReminderType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Proof Of Reexportation Reminder. Details
    - Definition: A reminder that a requested Proof of Reexportation is
      pending.
    - ObjectClass: Proof Of Reexportation Reminder

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder.
          Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    procedure_code
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Procedure.
          Code
        - Definition: The procedure under which this reminder was sent,
          expressed as a code
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Procedure
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: "A-letter", "B-letter"
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Version.
          Identifier
        - Definition: Identifies a version of a Proof of Reexportation
          Reminder in order to distinguish updates.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    goods_item_passport_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Goods Item
          Passport Identifier. Identifier
        - Definition: An identifier for the associated Goods Item Passport,
          used when all counterfoils refer to the same.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Goods Item Passport Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    proof_of_reexportation_request_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Proof Of
          Reexportation Request_ Document Reference. Document Reference
        - Definition: The Document Reference related to this Proof of
          Reexportation Request
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Proof Of Reexportation Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    importing_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Importing
          Guarantor_ Party. Party
        - Definition: The Party who on behalf of their Customs Authority
          issues this Document. This Party is normally a chamber of
          commerce.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Importing Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    exporting_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Exporting
          Guarantor_ Party. Party
        - Definition: The Party who is fiscally responsible for the Goods
          Item Passport counterfoils which the Customs Party is requesting.
          This Party is normally a chamber of commerce.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Exporting Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    importing_customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Importing
          Customs_ Party. Party
        - Definition: The Party who originally requests the Proof of
          Reexportation.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Importing Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    issuer_endorsement
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Issuer_
          Endorsement. Endorsement
        - Definition: An Issuers endorsment of this Request for Proof of
          Reexportation.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Issuer
        - PropertyTerm: Endorsement
        - AssociatedObjectClass: Endorsement
        - RepresentationTerm: Endorsement
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Payment
          Terms
        - Definition: A set of payment terms associated with this Request
          for Proof of Reexportation, used for generating a subsequent
          invoice in case no proof of re-exportation can be provided.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    goods_item_passport_counterfoil
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Goods Item
          Passport Counterfoil
        - Definition: The related Goods Item Passport Counterfoils of an
          associated Goods Item Passport.
        - Cardinality: 1..n
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTerm: Goods Item Passport Counterfoil
        - AssociatedObjectClass: Goods Item Passport Counterfoil
        - RepresentationTerm: Goods Item Passport Counterfoil
        - AlternativeBusinessTerms: Travel set
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Additional_
          Document Reference. Document Reference
        - Definition: One or more references to additional documents related
          to this Request for Proof of Reexportation
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Reminder
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Reminder. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Reminder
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
    procedure_code: ProcedureCode = field(
        metadata={
            "name": "ProcedureCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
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
    goods_item_passport_id: GoodsItemPassportId | None = field(
        default=None,
        metadata={
            "name": "GoodsItemPassportID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    proof_of_reexportation_request_document_reference: ProofOfReexportationRequestDocumentReference = field(
        metadata={
            "name": "ProofOfReexportationRequestDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    importing_guarantor_party: ImportingGuarantorParty = field(
        metadata={
            "name": "ImportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    exporting_guarantor_party: ExportingGuarantorParty = field(
        metadata={
            "name": "ExportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    importing_customs_party: ImportingCustomsParty | None = field(
        default=None,
        metadata={
            "name": "ImportingCustomsParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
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
    payment_terms: tuple[PaymentTerms, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PaymentTerms",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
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
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class ProofOfReexportationReminder(ProofOfReexportationReminderType):
    """
    A reminder that a requested Proof of Reexportation is pending.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ProofOfReexportationReminder-2"
