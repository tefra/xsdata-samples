from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    BeneficiaryParty,
    BuyerCustomerParty,
    OriginatorCustomerParty,
    PayeeParty,
    PaymentMeans,
    PaymentTerms,
    SellerSupplierParty,
    Signature,
    StatementLine,
    StatementPeriod,
    TaxTotal,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    DocumentCurrencyCode,
    Id,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Note,
    ProfileExecutionId,
    ProfileId,
    StatementTypeCode,
    TotalBalanceAmount,
    TotalCreditAmount,
    TotalDebitAmount,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Statement-2"


@dataclass(frozen=True, kw_only=True)
class StatementType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Statement. Details
    - Definition: A document used to report the status of orders, billing,
      and payment. This document is a statement of account, not a summary
      invoice.
    - ObjectClass: Statement

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Statement
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Statement
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Statement
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Document_ Currency Code. Code
        - Definition: The default currency for the Statement.
        - Cardinality: 1
        - ObjectClass: Statement
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    total_debit_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Total_ Debit Amount. Amount
        - Definition: The total of all debit amounts for the Statement.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Total
        - PropertyTerm: Debit Amount
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    total_credit_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Total_ Credit Amount. Amount
        - Definition: The total of all credit amounts for the Statement.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Total
        - PropertyTerm: Credit Amount
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    total_balance_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Total_ Balance Amount. Amount
        - Definition: The total amount for the Statement.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Total
        - PropertyTerm: Balance Amount
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Line Count. Numeric
        - Definition: The number of Statement Lines in the Statement.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    statement_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Statement. Statement Type Code. Code
        - Definition: A code signifying the type of the Statement.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTerm: Statement Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    statement_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Statement_ Period. Period
        - Definition: A period to which the Statement applies.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Statement
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Additional_ Document Reference.
          Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Accounting_ Supplier Party.
          Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 1
        - ObjectClass: Statement
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Accounting_ Customer Party.
          Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 1
        - ObjectClass: Statement
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Buyer_ Customer Party. Customer
          Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Seller_ Supplier Party. Supplier
          Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Originator_ Customer Party.
          Customer Party
        - Definition: The originator.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Beneficiary_ Party. Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Payee_ Party. Party
        - Definition: The Party who receives the Payment.
        - Cardinality: 0..1
        - ObjectClass: Statement
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Tax Total
        - Definition: The total amount of a specific type of tax.
        - Cardinality: 0..n
        - ObjectClass: Statement
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    statement_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Statement. Statement Line
        - Definition: A Statement Line.
        - Cardinality: 1..n
        - ObjectClass: Statement
        - PropertyTerm: Statement Line
        - AssociatedObjectClass: Statement Line
        - RepresentationTerm: Statement Line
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
    document_currency_code: DocumentCurrencyCode = field(
        metadata={
            "name": "DocumentCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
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
    total_balance_amount: TotalBalanceAmount | None = field(
        default=None,
        metadata={
            "name": "TotalBalanceAmount",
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
    statement_type_code: StatementTypeCode | None = field(
        default=None,
        metadata={
            "name": "StatementTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    statement_period: StatementPeriod | None = field(
        default=None,
        metadata={
            "name": "StatementPeriod",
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
    payee_party: PayeeParty | None = field(
        default=None,
        metadata={
            "name": "PayeeParty",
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
    tax_total: tuple[TaxTotal, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TaxTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    statement_line: tuple[StatementLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "StatementLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class Statement(StatementType):
    """
    A document used to report the status of orders, billing, and payment.

    This document is a statement of account, not a summary invoice.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Statement-2"
