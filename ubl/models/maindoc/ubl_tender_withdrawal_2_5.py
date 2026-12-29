from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractingParty,
    Signature,
    TenderDocumentReference,
    TendererParty,
    TenderNotificationDocumentReference,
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
    UblversionId,
    Uuid,
    WithdrawOfferIndicator,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:TenderWithdrawal-2"
)


@dataclass(frozen=True, kw_only=True)
class TenderWithdrawalType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Tender Withdrawal. Details
    - Definition: A document sent by an Economic Operator to a Contracting
      Party with the intention of withdrawing a previously sent Tender
      document.
    - ObjectClass: Tender Withdrawal

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Tender Withdrawal
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Contract Folder
          Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    contract_name
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Contract Name. Name
        - Definition: Short title of a contract associated with this Tender.
        - Cardinality: 0..n
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Contract Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    withdraw_offer_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tender Withdrawal. Withdraw Offer. Indicator
        - Definition: Indicates whether the referred tender has to be
          withdrawn (true) or not (false).
        - Cardinality: 0..1
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Withdraw Offer
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    tender_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Withdrawal. Tender_ Document
          Reference. Document Reference
        - Definition: A reference to a received Tender.
        - Cardinality: 0..n
        - ObjectClass: Tender Withdrawal
        - PropertyTermQualifier: Tender
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    tender_notification_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Withdrawal. Tender Notification_
          Document Reference. Document Reference
        - Definition: A reference to the Tender Receipt Notification.
        - Cardinality: 0..n
        - ObjectClass: Tender Withdrawal
        - PropertyTermQualifier: Tender Notification
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Withdrawal. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Withdrawal. Contracting Party
        - Definition: The Contracting Party or parties in case of joint
          procurement.
        - Cardinality: 1..n
        - ObjectClass: Tender Withdrawal
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    tenderer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tender Withdrawal. Tenderer_ Party. Party
        - Definition: The economic operator or the main Tenderer in case of
          a consortium who withdraws the Tender.
        - Cardinality: 1
        - ObjectClass: Tender Withdrawal
        - PropertyTermQualifier: Tenderer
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
    withdraw_offer_indicator: WithdrawOfferIndicator | None = field(
        default=None,
        metadata={
            "name": "WithdrawOfferIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    tender_document_reference: tuple[TenderDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TenderDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tender_notification_document_reference: tuple[
        TenderNotificationDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "TenderNotificationDocumentReference",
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
    tenderer_party: TendererParty = field(
        metadata={
            "name": "TendererParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )


@dataclass(frozen=True, kw_only=True)
class TenderWithdrawal(TenderWithdrawalType):
    """
    A document sent by an Economic Operator to a Contracting Party with the
    intention of withdrawing a previously sent Tender document.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:TenderWithdrawal-2"
        )
