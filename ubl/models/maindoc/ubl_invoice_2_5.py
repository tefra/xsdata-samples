from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    Annotation,
    BeneficiaryParty,
    BillingReference,
    BuyerAssignedReference,
    BuyerCustomerParty,
    CollectionInvoiceLine,
    ContractDocumentReference,
    Delivery,
    DeliveryNoteDocumentReference,
    DeliveryTerms,
    DespatchDocumentReference,
    InvoiceLine,
    InvoicePeriod,
    LegalMonetaryTotal,
    OrderReference,
    OriginatorCustomerParty,
    OriginatorDocumentReference,
    PayeeParty,
    PaymentAlternativeExchangeRate,
    PaymentExchangeRate,
    PaymentMeans,
    PaymentTerms,
    PrepaidPayment,
    PricingExchangeRate,
    ProjectReference,
    PurchaseReference,
    ReceiptDocumentReference,
    SellerSupplierParty,
    Signature,
    StatementDocumentReference,
    TaxExchangeRate,
    TaxRepresentativeParty,
    TaxTotal,
    WithholdingTaxTotal,
    WorkReportDocumentReference,
)
from ..common.ubl_common_basic_components_2_5 import (
    AccountingCost,
    AccountingCostCode,
    BuyerReference,
    CopyIndicator,
    CustomizationId,
    DefaultLanguageCode,
    DocumentCurrencyCode,
    DueDate,
    Id,
    InvoiceTypeCode,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Note,
    PaymentAlternativeCurrencyCode,
    PaymentCurrencyCode,
    PricingCurrencyCode,
    ProfileExecutionId,
    ProfileId,
    TaxCurrencyCode,
    TaxPointDate,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"


@dataclass(frozen=True, kw_only=True)
class InvoiceType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Invoice. Details
    - Definition: A document used to request payment.
    - ObjectClass: Invoice

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Invoice
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Invoice Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Invoice
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Invoice
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Invoice Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    due_date
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Due Date. Date
        - Definition: The date on which Invoice is due.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Due Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    invoice_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Invoice Type Code. Code
        - Definition: A code signifying the type of the Invoice.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Invoice Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    tax_point_date
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Tax Point Date. Date
        - Definition: The date of the Invoice, used to indicate the point at
          which tax becomes applicable.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Tax Point Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Document_ Currency Code. Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    tax_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Tax_ Currency Code. Code
        - Definition: A code signifying the currency used for tax amounts in
          the Invoice.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Tax
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Pricing_ Currency Code. Code
        - Definition: A code signifying the currency used for prices in the
          Invoice.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Payment_ Currency Code. Code
        - Definition: A code signifying the currency used for payment in the
          Invoice.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Payment
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_alternative_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Payment Alternative_ Currency Code.
          Code
        - Definition: A code signifying the alternative currency used for
          payment in the Invoice.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Accounting Cost Code. Code
        - Definition: The buyer's accounting code, applied to the Invoice as
          a whole.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Accounting Cost. Text
        - Definition: The buyer's accounting code, applied to the Invoice as
          a whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Line Count. Numeric
        - Definition: The number of lines in the document.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    buyer_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Buyer_ Reference. Text
        - Definition: (Deprecated) A reference provided by the buyer used
          for internal routing of the document.
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. Use the
          BuyerAssignedReference ASBIE instead.
        - ObjectClass: Invoice
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    default_language_code
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice. Default_ Language. Code
        - Definition: A code signifying the default natural language used by
          the sender for human-readable textual content that does not
          include a languageID.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Default
        - PropertyTerm: Language
        - RepresentationTerm: Code
        - DataType: Code. Type
    invoice_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Invoice_ Period. Period
        - Definition: A period to which the Invoice applies.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Invoice
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Order Reference
        - Definition: A reference to the Order with which this Invoice is
          associated.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    billing_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Billing Reference
        - Definition: A reference to a billing document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Billing Reference
        - AssociatedObjectClass: Billing Reference
        - RepresentationTerm: Billing Reference
    despatch_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Despatch_ Document Reference.
          Document Reference
        - Definition: A reference to a Despatch Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    delivery_note_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Delivery Note_ Document Reference.
          Document Reference
        - Definition: A reference to a Delivery Note associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Delivery Note
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    work_report_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Work Report_ Document Reference.
          Document Reference
        - Definition: A reference to a Work Report associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Work Report
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    receipt_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Receipt_ Document Reference.
          Document Reference
        - Definition: A reference to a Receipt Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Receipt
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    statement_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Statement_ Document Reference.
          Document Reference
        - Definition: A reference to a Statement associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Statement
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    originator_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Originator_ Document Reference.
          Document Reference
        - Definition: A reference to an originator document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Originator
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Contract_ Document Reference.
          Document Reference
        - Definition: A reference to a contract associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Contract
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Additional_ Document Reference.
          Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    project_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Project Reference
        - Definition: Information about a project.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Project Reference
        - AssociatedObjectClass: Project Reference
        - RepresentationTerm: Project Reference
    buyer_assigned_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Buyer Assigned Reference
        - Definition: A reference provided by the buyer used for internal
          routing of the document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Buyer Assigned Reference
        - AssociatedObjectClass: Buyer Assigned Reference
        - RepresentationTerm: Buyer Assigned Reference
    purchase_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Purchase Reference
        - Definition: A reference to an object, such as a subscription
          number, telephone number, meter, vehicle, person, etc., to which
          this Invoice relates.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Purchase Reference
        - AssociatedObjectClass: Purchase Reference
        - RepresentationTerm: Purchase Reference
    annotation
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Annotation
        - Definition: A structured annotation providing contextual or
          explanatory information related to this Invoice.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Annotation
        - AssociatedObjectClass: Annotation
        - RepresentationTerm: Annotation
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Accounting_ Supplier Party. Supplier
          Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Accounting_ Customer Party. Customer
          Party
        - Definition: The accounting customer party.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Payee_ Party. Party
        - Definition: The Party who receives the Payment.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Buyer_ Customer Party. Customer
          Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Seller_ Supplier Party. Supplier
          Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Originator_ Customer Party. Customer
          Party
        - Definition: The Party who originated the Order to which this
          Invoice is related.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Beneficiary_ Party. Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tax_representative_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Tax Representative_ Party. Party
        - Definition: The Party authorized to act as the Tax Representative
          for this Invoice.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Tax Representative
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Delivery
        - Definition: A delivery associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    delivery_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Delivery Terms
        - Definition: A set of delivery terms associated with this document.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTerm: Delivery Terms
        - AssociatedObjectClass: Delivery Terms
        - RepresentationTerm: Delivery Terms
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    prepaid_payment
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Prepaid_ Payment. Payment
        - Definition: A prepaid payment.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Prepaid
        - PropertyTerm: Payment
        - AssociatedObjectClass: Payment
        - RepresentationTerm: Payment
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Tax_ Exchange Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Pricing_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Payment_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the payment currency.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Payment
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_alternative_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Payment Alternative_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment alternative currency.
        - Cardinality: 0..1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    withholding_tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Withholding_ Tax Total. Tax Total
        - Definition: The total withholding tax.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Withholding
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    legal_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Legal_ Monetary Total. Monetary
          Total
        - Definition: The total amount payable on the Invoice, including
          Allowances, Charges, and Taxes.
        - Cardinality: 1
        - ObjectClass: Invoice
        - PropertyTermQualifier: Legal
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    collection_invoice_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Collection_ Invoice Line. Invoice
          Line
        - Definition: A line describing an item or amount collected on
          behalf of a third party.
        - Cardinality: 0..n
        - ObjectClass: Invoice
        - PropertyTermQualifier: Collection
        - PropertyTerm: Invoice Line
        - AssociatedObjectClass: Invoice Line
        - RepresentationTerm: Invoice Line
    invoice_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice. Invoice Line
        - Definition: A line describing an invoice item.
        - Cardinality: 1..n
        - ObjectClass: Invoice
        - PropertyTerm: Invoice Line
        - AssociatedObjectClass: Invoice Line
        - RepresentationTerm: Invoice Line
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
    due_date: DueDate | None = field(
        default=None,
        metadata={
            "name": "DueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    invoice_type_code: InvoiceTypeCode | None = field(
        default=None,
        metadata={
            "name": "InvoiceTypeCode",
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
    tax_point_date: TaxPointDate | None = field(
        default=None,
        metadata={
            "name": "TaxPointDate",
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
    tax_currency_code: TaxCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "TaxCurrencyCode",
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
    payment_currency_code: PaymentCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "PaymentCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    payment_alternative_currency_code: (
        PaymentAlternativeCurrencyCode | None
    ) = field(
        default=None,
        metadata={
            "name": "PaymentAlternativeCurrencyCode",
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
    buyer_reference: BuyerReference | None = field(
        default=None,
        metadata={
            "name": "BuyerReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    default_language_code: DefaultLanguageCode | None = field(
        default=None,
        metadata={
            "name": "DefaultLanguageCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    invoice_period: tuple[InvoicePeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "InvoicePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    order_reference: OrderReference | None = field(
        default=None,
        metadata={
            "name": "OrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    billing_reference: tuple[BillingReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BillingReference",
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
    delivery_note_document_reference: tuple[
        DeliveryNoteDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "DeliveryNoteDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    work_report_document_reference: tuple[WorkReportDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "WorkReportDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    receipt_document_reference: tuple[ReceiptDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReceiptDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    statement_document_reference: tuple[StatementDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "StatementDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    originator_document_reference: tuple[OriginatorDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "OriginatorDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    contract_document_reference: tuple[ContractDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ContractDocumentReference",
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
    project_reference: tuple[ProjectReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ProjectReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    buyer_assigned_reference: tuple[BuyerAssignedReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BuyerAssignedReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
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
    annotation: tuple[Annotation, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Annotation",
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
    payee_party: PayeeParty | None = field(
        default=None,
        metadata={
            "name": "PayeeParty",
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
    tax_representative_party: TaxRepresentativeParty | None = field(
        default=None,
        metadata={
            "name": "TaxRepresentativeParty",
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
    prepaid_payment: tuple[PrepaidPayment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PrepaidPayment",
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
    payment_alternative_exchange_rate: (
        PaymentAlternativeExchangeRate | None
    ) = field(
        default=None,
        metadata={
            "name": "PaymentAlternativeExchangeRate",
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
    withholding_tax_total: tuple[WithholdingTaxTotal, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "WithholdingTaxTotal",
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
    collection_invoice_line: tuple[CollectionInvoiceLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CollectionInvoiceLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    invoice_line: tuple[InvoiceLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "InvoiceLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class Invoice(InvoiceType):
    """
    A document used to request payment.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"
