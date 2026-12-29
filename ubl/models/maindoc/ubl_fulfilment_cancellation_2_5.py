from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    BeneficiaryParty,
    BuyerCustomerParty,
    Contract,
    DeliveryCustomerParty,
    DespatchDocumentReference,
    DespatchSupplierParty,
    OrderReference,
    OriginatorCustomerParty,
    ReceiptDocumentReference,
    SellerSupplierParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CancellationNote,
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
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:FulfilmentCancellation-2"
)


@dataclass(frozen=True, kw_only=True)
class FulfilmentCancellationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Fulfilment Cancellation. Details
    - Definition: A document used to cancel an entire fulfilment document
      (Despatch Advice or Receipt Advice).
    - ObjectClass: Fulfilment Cancellation

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    cancellation_note
        - ComponentType: BBIE
        - DictionaryEntryName: Fulfilment Cancellation. Cancellation_ Note.
          Text
        - Definition: The reason for cancellation of the referenced
          document.
        - Cardinality: 1..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Cancellation
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    despatch_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Despatch_ Document
          Reference. Document Reference
        - Definition: A reference to a Despatch Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    receipt_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Receipt_ Document
          Reference. Document Reference
        - Definition: A reference to a Receipt Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Receipt
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Order Reference
        - Definition: A reference to an Order document associated with the
          referenced Despatch or Receipt Advice(s).
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Contract
        - Definition: The contracts or framework agreements with which the
          referenced fulfilment document is associated.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Buyer_ Customer
          Party. Customer Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Seller_ Supplier
          Party. Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    delivery_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Delivery_ Customer
          Party. Customer Party
        - Definition: The delivery party.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Delivery
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    despatch_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Despatch_ Supplier
          Party. Supplier Party
        - Definition: The despatch party.
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Originator_ Customer
          Party. Customer Party
        - Definition: The originator party
        - Cardinality: 0..1
        - ObjectClass: Fulfilment Cancellation
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Fulfilment Cancellation. Beneficiary_ Party.
          Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Fulfilment Cancellation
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
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    cancellation_note: tuple[CancellationNote, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CancellationNote",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
            "min_occurs": 1,
        },
    )
    despatch_document_reference: tuple[DespatchDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DespatchDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    receipt_document_reference: tuple[ReceiptDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReceiptDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    order_reference: tuple[OrderReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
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
    contract: tuple[Contract, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Contract",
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
    buyer_customer_party: BuyerCustomerParty | None = field(
        default=None,
        metadata={
            "name": "BuyerCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    seller_supplier_party: SellerSupplierParty | None = field(
        default=None,
        metadata={
            "name": "SellerSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    delivery_customer_party: DeliveryCustomerParty | None = field(
        default=None,
        metadata={
            "name": "DeliveryCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    despatch_supplier_party: DespatchSupplierParty | None = field(
        default=None,
        metadata={
            "name": "DespatchSupplierParty",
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


@dataclass(frozen=True, kw_only=True)
class FulfilmentCancellation(FulfilmentCancellationType):
    """
    A document used to cancel an entire fulfilment document (Despatch
    Advice or Receipt Advice).
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:FulfilmentCancellation-2"
