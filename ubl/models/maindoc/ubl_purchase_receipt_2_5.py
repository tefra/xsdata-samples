from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    CashierContact,
    CashRegister,
    Delivery,
    LegalMonetaryTotal,
    Payment,
    PaymentMeans,
    PointOfSaleContact,
    PointOfSaleLocation,
    PricingExchangeRate,
    PurchaseReceiptLine,
    PurchaseReference,
    SalesDocumentReference,
    Signature,
    TaxExchangeRate,
    TaxTotal,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    DocumentCurrencyCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    PurchaseDate,
    PurchaseTime,
    TransactionDate,
    TransactionTime,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:PurchaseReceipt-2"
)


@dataclass(frozen=True, kw_only=True)
class PurchaseReceiptType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Purchase Receipt. Details
    - Definition: A receipt for a purchase made with cash or cash
      equivalents.
    - ObjectClass: Purchase Receipt

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Identifier
        - Definition: An identifier for this purchase receipt, assigned by
          the seller.
        - Cardinality: 1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Issue Date. Date
        - Definition: The date when the purchase receipt was issued.
        - Cardinality: 1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Issue Time. Time
        - Definition: The time of day when the purchase receipt was issued.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    transaction_date
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Transaction Date. Date
        - Definition: The date when the purchase transaction was initiated.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Transaction Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    transaction_time
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Transaction Time. Time
        - Definition: The time of day when the purchase transaction was
          initiated.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Transaction Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    purchase_date
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Purchase Date. Date
        - Definition: The date when the purchase took place.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Purchase Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    purchase_time
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Purchase Time. Time
        - Definition: The time of day when the purchase took place.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Purchase Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Purchase Receipt. Document_ Currency Code.
          Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    purchase_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Purchase Reference
        - Definition: A reference to an object, such as a subscription
          number, telephone number, meter, vehicle, person, etc., to which
          this purchase relates.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Purchase Reference
        - AssociatedObjectClass: Purchase Reference
        - RepresentationTerm: Purchase Reference
    sales_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Sales_ Document Reference.
          Document Reference
        - Definition: A reference to the sales document to which this
          purchase receipt is related.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Sales
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this purchase receipt.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Accounting_ Supplier Party.
          Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Accounting_ Customer Party.
          Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    cashier_contact
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Cashier_ Contact. Contact
        - Definition: The cashier who handled the purchase at the point of
          sales.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Cashier
        - PropertyTerm: Contact
        - AssociatedObjectClass: Contact
        - RepresentationTerm: Contact
    cash_register
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Cash Register
        - Definition: The cash register that was used for this purchase.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Cash Register
        - AssociatedObjectClass: Cash Register
        - RepresentationTerm: Cash Register
    point_of_sale_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Point Of Sale_ Location.
          Location
        - Definition: The location of the point of sale where this purchase
          took place.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Point Of Sale
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    point_of_sale_contact
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Point Of Sale_ Contact.
          Contact
        - Definition: The contact person at the point of sale where this
          purchase took place.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Point Of Sale
        - PropertyTerm: Contact
        - AssociatedObjectClass: Contact
        - RepresentationTerm: Contact
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Delivery
        - Definition: The delivery associated with this purchase.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    payment
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Payment
        - Definition: One or more payments for this purchase.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Payment
        - AssociatedObjectClass: Payment
        - RepresentationTerm: Payment
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Payment Means
        - Definition: One or more payment means used to pay for this
          purchase, with their associated payments.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Tax_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Pricing_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    legal_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Legal_ Monetary Total.
          Monetary Total
        - Definition: The total amount payable on the Invoice, including
          Allowances, Charges, and Taxes.
        - Cardinality: 1
        - ObjectClass: Purchase Receipt
        - PropertyTermQualifier: Legal
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    purchase_receipt_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Purchase Receipt. Purchase Receipt Line
        - Definition: One or more line items that describe this purchase.
        - Cardinality: 1..n
        - ObjectClass: Purchase Receipt
        - PropertyTerm: Purchase Receipt Line
        - AssociatedObjectClass: Purchase Receipt Line
        - RepresentationTerm: Purchase Receipt Line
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
    transaction_date: TransactionDate | None = field(
        default=None,
        metadata={
            "name": "TransactionDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    transaction_time: TransactionTime | None = field(
        default=None,
        metadata={
            "name": "TransactionTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    purchase_date: PurchaseDate | None = field(
        default=None,
        metadata={
            "name": "PurchaseDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    purchase_time: PurchaseTime | None = field(
        default=None,
        metadata={
            "name": "PurchaseTime",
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
    document_currency_code: DocumentCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "DocumentCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    purchase_reference: tuple[PurchaseReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PurchaseReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    sales_document_reference: SalesDocumentReference | None = field(
        default=None,
        metadata={
            "name": "SalesDocumentReference",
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
    accounting_supplier_party: AccountingSupplierParty = field(
        metadata={
            "name": "AccountingSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    accounting_customer_party: AccountingCustomerParty | None = field(
        default=None,
        metadata={
            "name": "AccountingCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    cashier_contact: CashierContact | None = field(
        default=None,
        metadata={
            "name": "CashierContact",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    cash_register: CashRegister | None = field(
        default=None,
        metadata={
            "name": "CashRegister",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    point_of_sale_location: PointOfSaleLocation | None = field(
        default=None,
        metadata={
            "name": "PointOfSaleLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    point_of_sale_contact: PointOfSaleContact | None = field(
        default=None,
        metadata={
            "name": "PointOfSaleContact",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    delivery: Delivery | None = field(
        default=None,
        metadata={
            "name": "Delivery",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    payment: tuple[Payment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Payment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    payment_means: tuple[PaymentMeans, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PaymentMeans",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    allowance_charge: tuple[AllowanceCharge, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "AllowanceCharge",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tax_exchange_rate: TaxExchangeRate | None = field(
        default=None,
        metadata={
            "name": "TaxExchangeRate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    pricing_exchange_rate: PricingExchangeRate | None = field(
        default=None,
        metadata={
            "name": "PricingExchangeRate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tax_total: tuple[TaxTotal, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TaxTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    legal_monetary_total: LegalMonetaryTotal = field(
        metadata={
            "name": "LegalMonetaryTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    purchase_receipt_line: tuple[PurchaseReceiptLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PurchaseReceiptLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class PurchaseReceipt(PurchaseReceiptType):
    """
    A receipt for a purchase made with cash or cash equivalents.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:PurchaseReceipt-2"
        )
