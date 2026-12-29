from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    AnticipatedMonetaryTotal,
    BeneficiaryParty,
    BuyerCustomerParty,
    Contract,
    Delivery,
    DeliveryTerms,
    DestinationCountry,
    FreightForwarderParty,
    OrderLine,
    OrderReference,
    OriginatorCustomerParty,
    OriginatorDocumentReference,
    PaymentExchangeRate,
    PaymentMeans,
    PaymentTerms,
    PricingExchangeRate,
    QuotationDocumentReference,
    SellerSupplierParty,
    Signature,
    TaxExchangeRate,
    TaxTotal,
    TransactionConditions,
    ValidityPeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    AccountingCost,
    AccountingCostCode,
    CopyIndicator,
    CustomerReference,
    CustomizationId,
    DocumentCurrencyCode,
    Id,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Note,
    PricingCurrencyCode,
    ProfileExecutionId,
    ProfileId,
    RequestedInvoiceCurrencyCode,
    SalesOrderId,
    SequenceNumberId,
    TaxCurrencyCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:OrderChange-2"


@dataclass(frozen=True, kw_only=True)
class OrderChangeType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Order Change. Details
    - Definition: A document used to specify changes to an existing Order.
    - ObjectClass: Order Change
    - AlternativeBusinessTerms: Purchase Order Change

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    sales_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Sales_ Order Identifier.
          Identifier
        - Definition: An identifier for the Order Change, assigned by the
          seller.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Sales
        - PropertyTerm: Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Order Change
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Order Change
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    sequence_number_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Sequence Number. Identifier
        - Definition: The Order Change Sequence Number assigned by the Buyer
          to ensure the proper sequencing of changes.
        - Cardinality: 1
        - ObjectClass: Order Change
        - PropertyTerm: Sequence Number
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    requested_invoice_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Requested Invoice_ Currency
          Code. Code
        - Definition: A code signifying he currency requested for amount
          totals in Invoices related to this Order Change.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Requested Invoice
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Document_ Currency Code. Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Pricing_ Currency Code. Code
        - Definition: A code signifying the currency that is used for all
          prices in the Order Change.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    tax_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Tax_ Currency Code. Code
        - Definition: A code signifying the currency requested for tax
          amounts in Invoices related to this Order Change.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Tax
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    customer_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Customer_ Reference. Text
        - Definition: A supplementary reference for the transaction (e.g.,
          CRI when using purchasing card).
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Customer
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Accounting Cost Code. Code
        - Definition: The buyer's accounting code, applied to the Order
          Change as a whole.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Accounting Cost. Text
        - Definition: The buyer's accounting code, applied to the Order
          Change as a whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Order Change. Line Count. Numeric
        - Definition: The number of Order Change lines in the document.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Validity_ Period. Period
        - Definition: A period during which the Order Change is valid.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Order Reference
        - Definition: A reference to the Order being changed.
        - Cardinality: 1
        - ObjectClass: Order Change
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    quotation_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Quotation_ Document Reference.
          Document Reference
        - Definition: A reference to a Quotation.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Quotation
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    originator_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Originator_ Document Reference.
          Document Reference
        - Definition: A reference to an originator document associated with
          this document.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Originator
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Additional_ Document Reference.
          Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Contract
        - Definition: A contract associated with the Order being changed.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Buyer_ Customer Party. Customer
          Party
        - Definition: The buyer.
        - Cardinality: 1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Originator_ Customer Party.
          Customer Party
        - Definition: The originator.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Beneficiary_ Party. Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Freight Forwarder_ Party. Party
        - Definition: A freight forwarder or carrier.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Accounting_ Customer Party.
          Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Accounting_ Supplier Party.
          Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Delivery
        - Definition: A delivery associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    delivery_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Delivery Terms
        - Definition: A set of delivery terms associated with this document.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Delivery Terms
        - AssociatedObjectClass: Delivery Terms
        - RepresentationTerm: Delivery Terms
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    transaction_conditions
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Transaction Conditions
        - Definition: Purchasing, sales, or payment conditions applying to
          the whole Order being changed.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTerm: Transaction Conditions
        - AssociatedObjectClass: Transaction Conditions
        - RepresentationTerm: Transaction Conditions
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Tax_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Pricing_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Payment_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment currency.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Payment
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    destination_country
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Destination_ Country. Country
        - Definition: The country of destination (for customs purposes).
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Destination
        - PropertyTerm: Country
        - AssociatedObjectClass: Country
        - RepresentationTerm: Country
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Order Change
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    anticipated_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Anticipated_ Monetary Total.
          Monetary Total
        - Definition: The amount of change to the total cost of the order
          anticipated by the buyer.
        - Cardinality: 0..1
        - ObjectClass: Order Change
        - PropertyTermQualifier: Anticipated
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    order_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Change. Order Line
        - Definition: An association to one or more (changed) Order Lines.
        - Cardinality: 1..n
        - ObjectClass: Order Change
        - PropertyTerm: Order Line
        - AssociatedObjectClass: Order Line
        - RepresentationTerm: Order Line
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
    sales_order_id: SalesOrderId | None = field(
        default=None,
        metadata={
            "name": "SalesOrderID",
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
    sequence_number_id: SequenceNumberId = field(
        metadata={
            "name": "SequenceNumberID",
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
    requested_invoice_currency_code: RequestedInvoiceCurrencyCode | None = (
        field(
            default=None,
            metadata={
                "name": "RequestedInvoiceCurrencyCode",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
            },
        )
    )
    document_currency_code: DocumentCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "DocumentCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    pricing_currency_code: PricingCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "PricingCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    tax_currency_code: TaxCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "TaxCurrencyCode",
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
    line_count_numeric: LineCountNumeric | None = field(
        default=None,
        metadata={
            "name": "LineCountNumeric",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    validity_period: tuple[ValidityPeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    order_reference: OrderReference = field(
        metadata={
            "name": "OrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    quotation_document_reference: QuotationDocumentReference | None = field(
        default=None,
        metadata={
            "name": "QuotationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    originator_document_reference: OriginatorDocumentReference | None = field(
        default=None,
        metadata={
            "name": "OriginatorDocumentReference",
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
    buyer_customer_party: BuyerCustomerParty = field(
        metadata={
            "name": "BuyerCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    seller_supplier_party: SellerSupplierParty = field(
        metadata={
            "name": "SellerSupplierParty",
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
    freight_forwarder_party: FreightForwarderParty | None = field(
        default=None,
        metadata={
            "name": "FreightForwarderParty",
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
    accounting_supplier_party: AccountingSupplierParty | None = field(
        default=None,
        metadata={
            "name": "AccountingSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    delivery: tuple[Delivery, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Delivery",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    delivery_terms: DeliveryTerms | None = field(
        default=None,
        metadata={
            "name": "DeliveryTerms",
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
    payment_terms: tuple[PaymentTerms, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PaymentTerms",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transaction_conditions: TransactionConditions | None = field(
        default=None,
        metadata={
            "name": "TransactionConditions",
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
    payment_exchange_rate: PaymentExchangeRate | None = field(
        default=None,
        metadata={
            "name": "PaymentExchangeRate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    destination_country: DestinationCountry | None = field(
        default=None,
        metadata={
            "name": "DestinationCountry",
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
    anticipated_monetary_total: AnticipatedMonetaryTotal | None = field(
        default=None,
        metadata={
            "name": "AnticipatedMonetaryTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    order_line: tuple[OrderLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OrderLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class OrderChange(OrderChangeType):
    """
    A document used to specify changes to an existing Order.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:OrderChange-2"
        )
