from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    LegalMonetaryTotal,
    PayeeParty,
    PaymentAlternativeExchangeRate,
    PaymentExchangeRate,
    PaymentMeans,
    PaymentTerms,
    PrepaidPayment,
    PricingExchangeRate,
    ReminderLine,
    ReminderPeriod,
    Signature,
    TaxExchangeRate,
    TaxRepresentativeParty,
    TaxTotal,
)
from ..common.ubl_common_basic_components_2_5 import (
    AccountingCost,
    AccountingCostCode,
    CopyIndicator,
    CustomizationId,
    DocumentCurrencyCode,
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
    ReminderSequenceNumeric,
    ReminderTypeCode,
    TaxCurrencyCode,
    TaxPointDate,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Reminder-2"


@dataclass(frozen=True, kw_only=True)
class ReminderType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Reminder. Details
    - Definition: A document used to remind a customer of payments past
      due.
    - ObjectClass: Reminder

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Reminder
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Invoice Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Reminder
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Reminder
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Invoice Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    reminder_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Reminder Type Code. Code
        - Definition: A code signifying the type of the Reminder.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Reminder Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    reminder_sequence_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Reminder Sequence. Numeric
        - Definition: The number of the current Reminder in the sequence of
          reminders relating to the specified payments; the number of
          reminders previously sent plus one.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Reminder Sequence
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    tax_point_date
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Tax Point Date. Date
        - Definition: The date of the Reminder, used to indicate the point
          at which tax becomes applicable.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Tax Point Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Document_ Currency Code. Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    tax_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Tax_ Currency Code. Code
        - Definition: A code signifying the currency used for tax amounts in
          the Reminder.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Tax
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Pricing_ Currency Code. Code
        - Definition: A code signifying the currency used for prices in the
          Reminder.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Payment_ Currency Code. Code
        - Definition: A code signifying the currency used for payment in the
          Reminder.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Payment
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    payment_alternative_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Payment Alternative_ Currency Code.
          Code
        - Definition: A code signifying the alternative currency used for
          payment in the Reminder.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Accounting Cost Code. Code
        - Definition: The buyer's accounting code, applied to the Reminder
          as a whole.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Accounting Cost. Text
        - Definition: The buyer's accounting code, applied to the Reminder
          as a whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Reminder. Line Count. Numeric
        - Definition: The number of Reminder Lines in this document.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    reminder_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Reminder_ Period. Period
        - Definition: The periods to which the Reminder applies.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTermQualifier: Reminder
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Additional_ Document Reference.
          Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Accounting_ Supplier Party.
          Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Accounting_ Customer Party.
          Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Payee_ Party. Party
        - Definition: The Party who receives the Payment.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    tax_representative_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Tax Representative_ Party. Party
        - Definition: The Party authorized to act as the Tax Representative
          for the taxpayer.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Tax Representative
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    prepaid_payment
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Prepaid_ Payment. Payment
        - Definition: A prepaid payment.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTermQualifier: Prepaid
        - PropertyTerm: Payment
        - AssociatedObjectClass: Payment
        - RepresentationTerm: Payment
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Tax_ Exchange Rate. Exchange Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Pricing_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Payment_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the payment currency.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Payment
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_alternative_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Payment Alternative_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment alternative currency.
        - Cardinality: 0..1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Payment Alternative
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Reminder
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    legal_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Legal_ Monetary Total. Monetary
          Total
        - Definition: The total amount payable on the Invoice, including
          Allowances, Charges, and Taxes.
        - Cardinality: 1
        - ObjectClass: Reminder
        - PropertyTermQualifier: Legal
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    reminder_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Reminder. Reminder Line
        - Definition: A line describing a payment past due.
        - Cardinality: 1..n
        - ObjectClass: Reminder
        - PropertyTerm: Reminder Line
        - AssociatedObjectClass: Reminder Line
        - RepresentationTerm: Reminder Line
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
    reminder_type_code: ReminderTypeCode | None = field(
        default=None,
        metadata={
            "name": "ReminderTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    reminder_sequence_numeric: ReminderSequenceNumeric | None = field(
        default=None,
        metadata={
            "name": "ReminderSequenceNumeric",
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
    reminder_period: tuple[ReminderPeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReminderPeriod",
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
    accounting_customer_party: AccountingCustomerParty = field(
        metadata={
            "name": "AccountingCustomerParty",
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
    tax_representative_party: TaxRepresentativeParty | None = field(
        default=None,
        metadata={
            "name": "TaxRepresentativeParty",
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
    legal_monetary_total: LegalMonetaryTotal = field(
        metadata={
            "name": "LegalMonetaryTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    reminder_line: tuple[ReminderLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReminderLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class Reminder(ReminderType):
    """
    A document used to remind a customer of payments past due.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Reminder-2"
