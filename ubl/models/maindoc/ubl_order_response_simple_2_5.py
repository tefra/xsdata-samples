from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    BeneficiaryParty,
    BuyerCustomerParty,
    OrderChangeDocumentReference,
    OrderReference,
    OriginatorCustomerParty,
    SellerSupplierParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    AcceptedIndicator,
    AccountingCost,
    AccountingCostCode,
    CopyIndicator,
    CustomerReference,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    RejectionNote,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:OrderResponseSimple-2"
)


@dataclass(frozen=True, kw_only=True)
class OrderResponseSimpleType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Order Response Simple. Details
    - Definition: (Deprecated) A document used to indicate simple
      acceptance or rejection of an entire Order.
    - EndorsedCardinality: 0
    - EndorsedCardinalityRationale: Deprecated since UBL 2.5. Use
      OrderResponse without OrderLines instead.
    - ObjectClass: Order Response Simple
    - AlternativeBusinessTerms: Order Acknowledgement, PO Response

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Purchase Order Response Number,
          Acknowledgement of Order Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Order Response Simple
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    accepted_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Accepted_ Indicator.
          Indicator
        - Definition: Indicates whether the Order is accepted (true) or
          rejected (false).
        - Cardinality: 1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Accepted
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    rejection_note
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Rejection_ Note. Text
        - Definition: The reason for rejection if the order was not
          accepted.
        - Cardinality: 0..n
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Rejection
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: Out of Stock , Not able to supply , Unable to fulfill
          within the contracted conditions , Buyer Account not Recognised
    customer_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Customer_ Reference.
          Text
        - Definition: A supplementary reference for the transaction (e.g.,
          when using a purchasing card).
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Customer
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Accounting Cost Code.
          Code
        - Definition: An accounting cost code applied to the order as a
          whole.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response Simple. Accounting Cost. Text
        - Definition: An accounting cost code applied to the order as a
          whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Order Reference
        - Definition: A reference to the Order being responded to.
        - Cardinality: 1
        - ObjectClass: Order Response Simple
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    order_change_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Order Change_ Document
          Reference. Document Reference
        - Definition: A reference to an Order Change being responded to.
        - Cardinality: 0..n
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Order Change
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Order Response Simple
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Seller_ Supplier
          Party. Supplier Party
        - Definition: The seller.
        - Cardinality: 1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Buyer_ Customer Party.
          Customer Party
        - Definition: The buyer.
        - Cardinality: 1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Originator_ Customer
          Party. Customer Party
        - Definition: The originator.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Beneficiary_ Party.
          Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Accounting_ Supplier
          Party. Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response Simple. Accounting_ Customer
          Party. Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 0..1
        - ObjectClass: Order Response Simple
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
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
    accepted_indicator: AcceptedIndicator = field(
        metadata={
            "name": "AcceptedIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    rejection_note: tuple[RejectionNote, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RejectionNote",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    customer_reference: CustomerReference | None = field(
        default=None,
        metadata={
            "name": "CustomerReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    accounting_cost_code: AccountingCostCode | None = field(
        default=None,
        metadata={
            "name": "AccountingCostCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    accounting_cost: AccountingCost | None = field(
        default=None,
        metadata={
            "name": "AccountingCost",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    order_reference: OrderReference = field(
        metadata={
            "name": "OrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    order_change_document_reference: tuple[
        OrderChangeDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "OrderChangeDocumentReference",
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
    seller_supplier_party: SellerSupplierParty = field(
        metadata={
            "name": "SellerSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    buyer_customer_party: BuyerCustomerParty = field(
        metadata={
            "name": "BuyerCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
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
    accounting_supplier_party: AccountingSupplierParty | None = field(
        default=None,
        metadata={
            "name": "AccountingSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    accounting_customer_party: AccountingCustomerParty | None = field(
        default=None,
        metadata={
            "name": "AccountingCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class OrderResponseSimple(OrderResponseSimpleType):
    """
    (Deprecated) A document used to indicate simple acceptance or rejection
    of an entire Order.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:OrderResponseSimple-2"
