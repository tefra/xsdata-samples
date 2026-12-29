from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    Annotation,
    BillingReference,
    BuyerAssignedReference,
    BuyerCustomerParty,
    CollectionDebitNoteLine,
    ContractDocumentReference,
    DebitNoteLine,
    Delivery,
    DeliveryNoteDocumentReference,
    DeliveryTerms,
    DespatchDocumentReference,
    DiscrepancyResponse,
    InvoicePeriod,
    LegalMonetaryTotal,
    OrderReference,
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
    RequestedMonetaryTotal,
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
    CopyIndicator,
    CustomizationId,
    DebitNoteTypeCode,
    DefaultLanguageCode,
    DocumentCurrencyCode,
    DueDate,
    Id,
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

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:DebitNote-2"


@dataclass(frozen=True, kw_only=True)
class DebitNoteType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Debit Note. Details
    - Definition: A document used to specify debits due to the Creditor
      from the Debtor.
    - ObjectClass: Debit Note

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Debit Note
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Debit Note
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    due_date
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Due Date. Date
        - Definition: The date on which this Debit Note is due.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Due Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    debit_note_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Debit Note Type Code. Code
        - Definition: A code signifying the type of the Debit Note.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Debit Note Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    tax_point_date
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Tax Point Date. Date
        - Definition: The date of the Debit Note, used to indicate the point
          at which tax becomes applicable.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Tax Point Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Document_ Currency Code. Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    tax_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Tax_ Currency Code. Code
        - Definition: A code signifying the currency used for tax amounts in
          the Debit Note.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Tax
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Pricing_ Currency Code. Code
        - Definition: A code signifying the currency used for prices in the
          Debit Note.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Payment_ Currency Code. Code
        - Definition: A code signifying the currency used for payment in the
          Debit Note.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Payment
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_alternative_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Payment Alternative_ Currency
          Code. Code
        - Definition: A code signifying the alternative currency used for
          payment in the Debit Note.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Accounting Cost Code. Code
        - Definition: The Buyer's accounting code, applied to the Credit
          Note as a whole.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Accounting Cost. Text
        - Definition: The Buyer's accounting code, applied to the Credit
          Note as a whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Line Count. Numeric
        - Definition: The number of Debit Note Lines in this document.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    default_language_code
        - ComponentType: BBIE
        - DictionaryEntryName: Debit Note. Default_ Language. Code
        - Definition: A code signifying the default natural language used by
          the sender for human-readable textual content that does not
          include a languageID.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Default
        - PropertyTerm: Language
        - RepresentationTerm: Code
        - DataType: Code. Type
    invoice_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Invoice_ Period. Period
        - Definition: A period (rather than a specific invoice) associated
          with this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Invoice
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    discrepancy_response
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Discrepancy_ Response. Response
        - Definition: A reason for the Debit Note as a whole.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Discrepancy
        - PropertyTerm: Response
        - AssociatedObjectClass: Response
        - RepresentationTerm: Response
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Order Reference
        - Definition: A reference to an Order with which this Debit Note is
          associated.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    billing_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Billing Reference
        - Definition: A reference to a billing document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Billing Reference
        - AssociatedObjectClass: Billing Reference
        - RepresentationTerm: Billing Reference
    despatch_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Despatch_ Document Reference.
          Document Reference
        - Definition: A reference to a Despatch Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    delivery_note_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Delivery Note_ Document
          Reference. Document Reference
        - Definition: A reference to a Delivery Note associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Delivery Note
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    work_report_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Work Report_ Document Reference.
          Document Reference
        - Definition: A reference to a Work Report associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Work Report
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    receipt_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Receipt_ Document Reference.
          Document Reference
        - Definition: A reference to a Receipt Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Receipt
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    statement_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Statement_ Document Reference.
          Document Reference
        - Definition: A reference to a Statement associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Statement
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    originator_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Originator_ Document Reference.
          Document Reference
        - Definition: A reference to an originator document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Originator
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Contract_ Document Reference.
          Document Reference
        - Definition: A reference to a contract associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Contract
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Additional_ Document Reference.
          Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    project_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Project Reference
        - Definition: A reference to a project associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Project Reference
        - AssociatedObjectClass: Project Reference
        - RepresentationTerm: Project Reference
    buyer_assigned_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Buyer Assigned Reference
        - Definition: A reference provided by the buyer used for internal
          routing of the document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Buyer Assigned Reference
        - AssociatedObjectClass: Buyer Assigned Reference
        - RepresentationTerm: Buyer Assigned Reference
    purchase_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Purchase Reference
        - Definition: A reference to an object, such as a subscription
          number, telephone number, meter, vehicle, person, etc., to which
          this Debit Note relates.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Purchase Reference
        - AssociatedObjectClass: Purchase Reference
        - RepresentationTerm: Purchase Reference
    annotation
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Annotation
        - Definition: A structured annotation providing contextual or
          explanatory information related to this Debit Note.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Annotation
        - AssociatedObjectClass: Annotation
        - RepresentationTerm: Annotation
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Accounting_ Supplier Party.
          Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Accounting_ Customer Party.
          Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Payee_ Party. Party
        - Definition: The Party who receives the Payment.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Buyer_ Customer Party. Customer
          Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Seller_ Supplier Party. Supplier
          Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    tax_representative_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Tax Representative_ Party. Party
        - Definition: The Party authorized to act as the Tax Representative
          for this Debit Note.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Tax Representative
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    prepaid_payment
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Prepaid_ Payment. Payment
        - Definition: A prepaid payment.
        - Cardinality: 0..n
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. To avoid
          confusion in the financial settlement process, a prepaid payment
          should be declared in an initiating billing document, such as an
          Invoice, and not in a delta or adjustment document like a Debit
          Note.
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Prepaid
        - PropertyTerm: Payment
        - AssociatedObjectClass: Payment
        - RepresentationTerm: Payment
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Delivery
        - Definition: A delivery associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    delivery_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Delivery Terms
        - Definition: A set of delivery terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Delivery Terms
        - AssociatedObjectClass: Delivery Terms
        - RepresentationTerm: Delivery Terms
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Tax_ Exchange Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Pricing_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Payment_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the payment currency.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Payment
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_alternative_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Payment Alternative_ Exchange
          Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment alternative currency.
        - Cardinality: 0..1
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    withholding_tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Withholding_ Tax Total. Tax Total
        - Definition: The total withholding tax.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Withholding
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    requested_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Requested_ Monetary Total.
          Monetary Total
        - Definition: The total amount payable on the Debit Note, including
          allowances, charges, and taxes.
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: To align with Credit Note and
          Invoice use: A Debit Note is used to adjust an existing billing
          document. It should not express the final settlement amount. Use
          LegalMonetaryTotal to represent the total legal monetary impact of
          the Debit Note instead.
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Requested
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    legal_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Legal_ Monetary Total. Monetary
          Total
        - Definition: The total amount payable on the Debit Note, including
          allowances, charges, and taxes.
        - Cardinality: 0..1
        - EndorsedCardinality: 1
        - EndorsedCardinalityRationale: Required to indicate the total debit
          amount.
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Legal
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    collection_debit_note_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Collection_ Debit Note Line.
          Debit Note Line
        - Definition: A line describing an item or amount collected on
          behalf of a third party.
        - Cardinality: 0..n
        - ObjectClass: Debit Note
        - PropertyTermQualifier: Collection
        - PropertyTerm: Debit Note Line
        - AssociatedObjectClass: Debit Note Line
        - RepresentationTerm: Debit Note Line
    debit_note_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Debit Note. Debit Note Line
        - Definition: A Debit Note line.
        - Cardinality: 1..n
        - ObjectClass: Debit Note
        - PropertyTerm: Debit Note Line
        - AssociatedObjectClass: Debit Note Line
        - RepresentationTerm: Debit Note Line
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
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    debit_note_type_code: DebitNoteTypeCode | None = field(
        default=None,
        metadata={
            "name": "DebitNoteTypeCode",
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
    discrepancy_response: tuple[DiscrepancyResponse, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DiscrepancyResponse",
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
    tax_representative_party: TaxRepresentativeParty | None = field(
        default=None,
        metadata={
            "name": "TaxRepresentativeParty",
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
    delivery: tuple[Delivery, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Delivery",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    delivery_terms: tuple[DeliveryTerms, ...] = field(
        default_factory=tuple,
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
    requested_monetary_total: RequestedMonetaryTotal | None = field(
        default=None,
        metadata={
            "name": "RequestedMonetaryTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    legal_monetary_total: LegalMonetaryTotal | None = field(
        default=None,
        metadata={
            "name": "LegalMonetaryTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    collection_debit_note_line: tuple[CollectionDebitNoteLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CollectionDebitNoteLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    debit_note_line: tuple[DebitNoteLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DebitNoteLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class DebitNote(DebitNoteType):
    """
    A document used to specify debits due to the Creditor from the Debtor.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:DebitNote-2"
