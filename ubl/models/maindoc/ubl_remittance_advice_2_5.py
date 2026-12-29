from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    BillingReference,
    InvoicePeriod,
    PayeeParty,
    PaymentMeans,
    RemittanceAdviceLine,
    Signature,
    TaxTotal,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    DocumentCurrencyCode,
    Id,
    InvoicingPartyReference,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Note,
    PayerReference,
    PaymentOrderReference,
    ProfileExecutionId,
    ProfileId,
    TotalCreditAmount,
    TotalDebitAmount,
    TotalPaymentAmount,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:RemittanceAdvice-2"
)


@dataclass(frozen=True, kw_only=True)
class RemittanceAdviceType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Remittance Advice. Details
    - Definition: A document that specifies details of an actual payment.
    - ObjectClass: Remittance Advice

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Remittance Advice
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Document_ Currency Code.
          Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    total_debit_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Total_ Debit Amount.
          Amount
        - Definition: The totals of all debit amounts for the Remittance
          Advice.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Total
        - PropertyTerm: Debit Amount
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    total_credit_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Total_ Credit Amount.
          Amount
        - Definition: The totals of all credit amounts for the Remittance
          Advice.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Total
        - PropertyTerm: Credit Amount
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    total_payment_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Total_ Payment Amount.
          Amount
        - Definition: The total payable amount for the Remittance Advice
          (must be positive).
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Total
        - PropertyTerm: Payment Amount
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    payment_order_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Payment Order Reference.
          Text
        - Definition: An internal reference to the order for payment from
          the payer to the payer's bank.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Payment Order Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    payer_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Payer_ Reference. Text
        - Definition: An internal reference to the payer's order for
          payment.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Payer
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    invoicing_party_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Invoicing Party_
          Reference. Text
        - Definition: An internal reference to the order for payment by the
          invoicing party. This may have been requested of the payer by the
          payee to accompany the payer's remittance.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Invoicing Party
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Remittance Advice. Line Count. Numeric
        - Definition: The number of Remittance Advice Lines in the document.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    invoice_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Invoice_ Period. Period
        - Definition: A period (rather than a specific invoice) associated
          with this document.
        - Cardinality: 0..n
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Invoice
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    billing_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Billing Reference
        - Definition: A reference to a billing document associated with this
          document.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Billing Reference
        - AssociatedObjectClass: Billing Reference
        - RepresentationTerm: Billing Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Remittance Advice
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Accounting_ Customer
          Party. Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Accounting_ Supplier
          Party. Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Payee_ Party. Party
        - Definition: The Party who receives the Payment.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..1
        - ObjectClass: Remittance Advice
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Remittance Advice
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    remittance_advice_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Remittance Advice. Remittance Advice Line
        - Definition: A line specifying a balance.
        - Cardinality: 1..n
        - ObjectClass: Remittance Advice
        - PropertyTerm: Remittance Advice Line
        - AssociatedObjectClass: Remittance Advice Line
        - RepresentationTerm: Remittance Advice Line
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
    document_currency_code: DocumentCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "DocumentCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    total_debit_amount: TotalDebitAmount | None = field(
        default=None,
        metadata={
            "name": "TotalDebitAmount",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    total_credit_amount: TotalCreditAmount | None = field(
        default=None,
        metadata={
            "name": "TotalCreditAmount",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    total_payment_amount: TotalPaymentAmount | None = field(
        default=None,
        metadata={
            "name": "TotalPaymentAmount",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    payment_order_reference: PaymentOrderReference | None = field(
        default=None,
        metadata={
            "name": "PaymentOrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    payer_reference: PayerReference | None = field(
        default=None,
        metadata={
            "name": "PayerReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    invoicing_party_reference: InvoicingPartyReference | None = field(
        default=None,
        metadata={
            "name": "InvoicingPartyReference",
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
    invoice_period: tuple[InvoicePeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "InvoicePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    billing_reference: BillingReference | None = field(
        default=None,
        metadata={
            "name": "BillingReference",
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
    payment_means: PaymentMeans | None = field(
        default=None,
        metadata={
            "name": "PaymentMeans",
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
    remittance_advice_line: tuple[RemittanceAdviceLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RemittanceAdviceLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class RemittanceAdvice(RemittanceAdviceType):
    """
    A document that specifies details of an actual payment.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:RemittanceAdvice-2"
        )
