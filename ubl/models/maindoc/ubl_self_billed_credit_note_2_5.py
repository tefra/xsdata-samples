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
    CollectionCreditNoteLine,
    ContractDocumentReference,
    CreditNoteLine,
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
    CreditNoteTypeCode,
    CustomizationId,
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

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:SelfBilledCreditNote-2"
)


@dataclass(frozen=True, kw_only=True)
class SelfBilledCreditNoteType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Self Billed Credit Note. Details
    - Definition: A credit note created by the debtor in a self billing
      arrangement with a creditor.
    - ObjectClass: Self Billed Credit Note

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    due_date
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Due Date. Date
        - Definition: The date on which SelfBilledCreditNote is due.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Due Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    tax_point_date
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Tax Point Date. Date
        - Definition: The date of the Self Billed Credit Note, used to
          indicate the point at which tax becomes applicable.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Tax Point Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    credit_note_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Credit Note Type
          Code. Code
        - Definition: A code signifying the type of Selfbilled CreditNote
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Credit Note Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Document_ Currency
          Code. Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    tax_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Tax_ Currency Code.
          Code
        - Definition: A code signifying the currency used for tax amounts in
          the Self Billed Credit Note.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Tax
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Pricing_ Currency
          Code. Code
        - Definition: A code signifying the currency used for prices in the
          Self Billed Credit Note.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Payment_ Currency
          Code. Code
        - Definition: A code signifying the currency used for payment in the
          Self Billed Credit Note.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Payment
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_alternative_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Payment Alternative_
          Currency Code. Code
        - Definition: A code signifying the alternative currency used for
          payment in the Self Billed Credit Note.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Accounting Cost
          Code. Code
        - Definition: The buyer's accounting code, applied to the Self
          Billed Credit Note as a whole.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Accounting Cost.
          Text
        - Definition: The buyer's accounting code, applied to the Self
          Billed Credit Note as a whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Line Count. Numeric
        - Definition: The number of Self Billed Credit Note Lines in this
          document.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    buyer_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Buyer_ Reference.
          Text
        - Definition: (Deprecated) A reference provided by the buyer used
          for internal routing of the document.
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. Use the
          BuyerAssignedReference ASBIE instead.
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    default_language_code
        - ComponentType: BBIE
        - DictionaryEntryName: Self Billed Credit Note. Default_ Language.
          Code
        - Definition: A code signifying the default natural language used by
          the sender for human-readable textual content that does not
          include a languageID.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Default
        - PropertyTerm: Language
        - RepresentationTerm: Code
        - DataType: Code. Type
    invoice_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Invoice_ Period.
          Period
        - Definition: A period (rather than a specific Invoice) associated
          with the Self Billed Credit Note.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Invoice
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    discrepancy_response
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Discrepancy_
          Response. Response
        - Definition: A reason for the Self Billed Credit Note as a whole.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Discrepancy
        - PropertyTerm: Response
        - AssociatedObjectClass: Response
        - RepresentationTerm: Response
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Order Reference
        - Definition: The Order associated with this Self Billed Credit
          Note.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    billing_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Billing Reference
        - Definition: A reference to a billing document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Billing Reference
        - AssociatedObjectClass: Billing Reference
        - RepresentationTerm: Billing Reference
    despatch_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Despatch_ Document
          Reference. Document Reference
        - Definition: A reference to a Despatch Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Despatch
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    delivery_note_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Delivery Note_
          Document Reference. Document Reference
        - Definition: A reference to a Delivery Note associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Delivery Note
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    work_report_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Work Report_
          Document Reference. Document Reference
        - Definition: A reference to a Work Report associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Work Report
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    receipt_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Receipt_ Document
          Reference. Document Reference
        - Definition: A reference to a Receipt Advice associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Receipt
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Contract_ Document
          Reference. Document Reference
        - Definition: A reference to a contract associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Contract
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    statement_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Statement_ Document
          Reference. Document Reference
        - Definition: A reference to a Statement associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Statement
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    originator_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Originator_ Document
          Reference. Document Reference
        - Definition: A reference to an originator document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Originator
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    project_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Project Reference
        - Definition: A reference to a project associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Project Reference
        - AssociatedObjectClass: Project Reference
        - RepresentationTerm: Project Reference
    buyer_assigned_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Buyer Assigned
          Reference
        - Definition: A reference provided by the buyer used for internal
          routing of the document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Buyer Assigned Reference
        - AssociatedObjectClass: Buyer Assigned Reference
        - RepresentationTerm: Buyer Assigned Reference
    purchase_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Purchase Reference
        - Definition: A reference to an object, such as a subscription
          number, telephone number, meter, vehicle, person, etc., to which
          this Credit Note relates.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Purchase Reference
        - AssociatedObjectClass: Purchase Reference
        - RepresentationTerm: Purchase Reference
    annotation
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Annotation
        - Definition: A structured annotation providing contextual or
          explanatory information related to this Credit Note.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Annotation
        - AssociatedObjectClass: Annotation
        - RepresentationTerm: Annotation
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Accounting_ Customer
          Party. Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Accounting_ Supplier
          Party. Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Payee_ Party. Party
        - Definition: The Party who receives the Payment.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Buyer_ Customer
          Party. Customer Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Seller_ Supplier
          Party. Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    tax_representative_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Tax Representative_
          Party. Party
        - Definition: The Party authorized to act as the Tax Representative
          for this Self Billed Credit Note.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Tax Representative
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Delivery
        - Definition: A delivery associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    delivery_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Delivery Terms
        - Definition: A set of delivery terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Delivery Terms
        - AssociatedObjectClass: Delivery Terms
        - RepresentationTerm: Delivery Terms
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Tax_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Pricing_ Exchange
          Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Payment_ Exchange
          Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment currency.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Payment
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_alternative_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Payment Alternative_
          Exchange Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment alternative currency.
        - Cardinality: 0..1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    withholding_tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Withholding_ Tax
          Total. Tax Total
        - Definition: The total withholding tax.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Withholding
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    legal_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Legal_ Monetary
          Total. Monetary Total
        - Definition: The total amount payable on the Self Billed Credit
          Note, including Allowances, Charges, and Taxes.
        - Cardinality: 1
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Legal
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    collection_credit_note_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Collection_ Credit
          Note Line. Credit Note Line
        - Definition: A line describing an item or amount collected on
          behalf of a third party.
        - Cardinality: 0..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTermQualifier: Collection
        - PropertyTerm: Credit Note Line
        - AssociatedObjectClass: Credit Note Line
        - RepresentationTerm: Credit Note Line
    credit_note_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Self Billed Credit Note. Credit Note Line
        - Definition: A Self Billed Credit Note Line.
        - Cardinality: 1..n
        - ObjectClass: Self Billed Credit Note
        - PropertyTerm: Credit Note Line
        - AssociatedObjectClass: Credit Note Line
        - RepresentationTerm: Credit Note Line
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
    tax_point_date: TaxPointDate | None = field(
        default=None,
        metadata={
            "name": "TaxPointDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    credit_note_type_code: CreditNoteTypeCode | None = field(
        default=None,
        metadata={
            "name": "CreditNoteTypeCode",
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
    contract_document_reference: tuple[ContractDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ContractDocumentReference",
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
    accounting_customer_party: AccountingCustomerParty = field(
        metadata={
            "name": "AccountingCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    accounting_supplier_party: AccountingSupplierParty = field(
        metadata={
            "name": "AccountingSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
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
    collection_credit_note_line: tuple[CollectionCreditNoteLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CollectionCreditNoteLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    credit_note_line: tuple[CreditNoteLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CreditNoteLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class SelfBilledCreditNote(SelfBilledCreditNoteType):
    """
    A credit note created by the debtor in a self billing arrangement with
    a creditor.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:SelfBilledCreditNote-2"
