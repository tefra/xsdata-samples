from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    BuyerCustomerParty,
    DeliveryCustomerParty,
    DespatchDocumentReference,
    DespatchSupplierParty,
    OrderReference,
    ReceiptLine,
    SellerSupplierParty,
    Shipment,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    DeliveryAcceptanceCode,
    DocumentStatusCode,
    Id,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Note,
    ProfileExecutionId,
    ProfileId,
    ReceiptAdviceTypeCode,
    RejectActionCode,
    RejectReason,
    RejectReasonCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:ReceiptAdvice-2"


@dataclass(frozen=True, kw_only=True)
class ReceiptAdviceType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Receipt Advice. Details
    - Definition: A document used to describe the receipt of goods and
      services or as a reply to a despatch advice.
    - ObjectClass: Receipt Advice
    - AlternativeBusinessTerms: Receipt, Delivery Acknowledgement

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the subset of UBL
          being used.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    document_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Document Status Code. Code
        - Definition: A code signifying the status of the Receipt Advice
          with respect to its original state. This code may be used if the
          document precedes the event and is subsequently found to be
          incorrect and in need of cancellation or revision.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Document Status Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Document Status
        - DataType: Document Status_ Code. Type
    receipt_advice_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Receipt Advice Type Code.
          Code
        - Definition: A code signifying the type of the Receipt Advice.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Receipt Advice Type Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Receipt Advice Type
        - DataType: Receipt Advice Type_ Code. Type
    delivery_acceptance_code
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Delivery_ Acceptance Code.
          Code
        - Definition: A code to specify the acceptance or rejection of the
          delivery.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Delivery
        - PropertyTerm: Acceptance Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: Accepted in full, partially accepted, refused (not
          today), rejected.
    reject_reason_code
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Reject_ Reason Code. Code
        - Definition: The reason for a rejection, expressed as a code.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Reject
        - PropertyTerm: Reason Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    reject_reason
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Reject Reason. Text
        - Definition: The reason for a rejection, expressed as text.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTerm: Reject Reason
        - RepresentationTerm: Text
        - DataType: Text. Type
    reject_action_code
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Reject_ Action Code. Code
        - Definition: A code signifying the action that the delivery party
          wishes the despatch party to take in the case of a rejection.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Reject
        - PropertyTerm: Action Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Receipt Advice. Line Count. Numeric
        - Definition: The number of Receipt Lines in this document.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Order Reference
        - Definition: A reference to an Order associated with this Receipt
          Advice.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    despatch_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Despatch_ Document Reference.
          Document Reference
        - Definition: A reference to a Despatch Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    delivery_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Delivery_ Customer Party.
          Customer Party
        - Definition: The customer party.
        - Cardinality: 1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Delivery
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    despatch_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Despatch_ Supplier Party.
          Supplier Party
        - Definition: The supplier party.
        - Cardinality: 1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Buyer_ Customer Party.
          Customer Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Shipment
        - Definition: Details about the Shipment.
        - Cardinality: 0..1
        - ObjectClass: Receipt Advice
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    receipt_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Receipt Advice. Receipt Line
        - Definition: A line detailing a kind of item received.
        - Cardinality: 0..n
        - ObjectClass: Receipt Advice
        - PropertyTerm: Receipt Line
        - AssociatedObjectClass: Receipt Line
        - RepresentationTerm: Receipt Line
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
    document_status_code: DocumentStatusCode | None = field(
        default=None,
        metadata={
            "name": "DocumentStatusCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    receipt_advice_type_code: ReceiptAdviceTypeCode | None = field(
        default=None,
        metadata={
            "name": "ReceiptAdviceTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    delivery_acceptance_code: DeliveryAcceptanceCode | None = field(
        default=None,
        metadata={
            "name": "DeliveryAcceptanceCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    reject_reason_code: RejectReasonCode | None = field(
        default=None,
        metadata={
            "name": "RejectReasonCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    reject_reason: tuple[RejectReason, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RejectReason",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    reject_action_code: RejectActionCode | None = field(
        default=None,
        metadata={
            "name": "RejectActionCode",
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
    line_count_numeric: LineCountNumeric | None = field(
        default=None,
        metadata={
            "name": "LineCountNumeric",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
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
    despatch_document_reference: tuple[DespatchDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DespatchDocumentReference",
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
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    delivery_customer_party: DeliveryCustomerParty = field(
        metadata={
            "name": "DeliveryCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    despatch_supplier_party: DespatchSupplierParty = field(
        metadata={
            "name": "DespatchSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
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
    shipment: Shipment | None = field(
        default=None,
        metadata={
            "name": "Shipment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    receipt_line: tuple[ReceiptLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReceiptLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class ReceiptAdvice(ReceiptAdviceType):
    """
    A document used to describe the receipt of goods and services or as a
    reply to a despatch advice.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:ReceiptAdvice-2"
        )
