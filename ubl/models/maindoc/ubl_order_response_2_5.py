from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AccountingCustomerParty,
    AccountingSupplierParty,
    AdditionalDocumentReference,
    AllowanceCharge,
    BeneficiaryParty,
    BuyerCustomerParty,
    Contract,
    Delivery,
    DeliveryTerms,
    DestinationCountry,
    FreightForwarderParty,
    LegalMonetaryTotal,
    OrderChangeDocumentReference,
    OrderDocumentReference,
    OrderLine,
    OrderReference,
    OriginatorCustomerParty,
    OriginatorDocumentReference,
    PaymentExchangeRate,
    PaymentMeans,
    PaymentTerms,
    PricingExchangeRate,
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
    GrossVolumeMeasure,
    GrossWeightMeasure,
    Id,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    NetNetWeightMeasure,
    NetVolumeMeasure,
    NetWeightMeasure,
    Note,
    OrderResponseCode,
    PricingCurrencyCode,
    ProfileExecutionId,
    ProfileId,
    SalesOrderId,
    TaxCurrencyCode,
    TotalPackagesQuantity,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:OrderResponse-2"


@dataclass(frozen=True, kw_only=True)
class OrderResponseType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Order Response. Details
    - Definition: A document used to indicate detailed acceptance or
      rejection of an Order or to make a counter-offer.
    - ObjectClass: Order Response
    - AlternativeBusinessTerms: Order Acknowledgement, PO Response

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Order Response
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Purchase Order Response Number,
          Acknowledgement of Order Number
    sales_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Sales_ Order Identifier.
          Identifier
        - Definition: An identifier for the Order, issued by the Seller.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Sales
        - PropertyTerm: Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Order Response
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Order Response
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    order_response_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Order Response Code. Code
        - Definition: A code signifying the type of response for this Order.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Order Response Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Document_ Currency Code. Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Pricing_ Currency Code. Code
        - Definition: A code signifying the currency that is used for all
          prices in the Order Response.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    tax_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Tax_ Currency Code. Code
        - Definition: A code signifying the currency that is used for all
          tax amounts in the Order Response.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Tax
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    total_packages_quantity
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Total_ Packages Quantity.
          Quantity
        - Definition: The total number of packages contained in the Order
          Response.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Total
        - PropertyTerm: Packages Quantity
        - RepresentationTerm: Quantity
        - DataType: Quantity. Type
    gross_weight_measure
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Gross_ Weight. Measure
        - Definition: The total gross weight for the Order Response (goods +
          packaging + transport equipment).
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Gross
        - PropertyTerm: Weight
        - RepresentationTerm: Measure
        - DataType: Measure. Type
    net_weight_measure
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Net_ Weight. Measure
        - Definition: The total net weight for the Order Response (goods +
          packaging).
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Net
        - PropertyTerm: Weight
        - RepresentationTerm: Measure
        - DataType: Measure. Type
    net_net_weight_measure
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Net Net_ Weight. Measure
        - Definition: The total net weight of the goods in the Order
          Response excluding packaging.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Net Net
        - PropertyTerm: Weight
        - RepresentationTerm: Measure
        - DataType: Measure. Type
    gross_volume_measure
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Gross_ Volume. Measure
        - Definition: The total volume of the goods in the Order Response
          including packaging.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Gross
        - PropertyTerm: Volume
        - RepresentationTerm: Measure
        - DataType: Measure. Type
    net_volume_measure
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Net_ Volume. Measure
        - Definition: The total volume of the goods in the Order Response
          excluding packaging.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Net
        - PropertyTerm: Volume
        - RepresentationTerm: Measure
        - DataType: Measure. Type
    customer_reference
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Customer_ Reference. Text
        - Definition: A supplementary reference assigned by the buyer, e.g.,
          the CRI in a purchasing card transaction.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Customer
        - PropertyTerm: Reference
        - RepresentationTerm: Text
        - DataType: Text. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Accounting Cost Code. Code
        - Definition: An accounting cost code applied to the order as a
          whole.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Accounting Cost. Text
        - Definition: An accounting cost code applied to the order as a
          whole, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Order Response. Line Count. Numeric
        - Definition: The number of Order Lines in this document.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Validity_ Period. Period
        - Definition: The period for which the Order Response is valid.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Order Reference
        - Definition: A reference to the Order being responded to.
        - Cardinality: 1..n
        - ObjectClass: Order Response
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    order_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Order_ Document Reference.
          Document Reference
        - Definition: A reference to an Order other than the one being
          responded to.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTermQualifier: Order
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    order_change_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Order Change_ Document
          Reference. Document Reference
        - Definition: A reference to an Order Change being responded to.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTermQualifier: Order Change
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    originator_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Originator_ Document
          Reference. Document Reference
        - Definition: A reference to an originator document associated with
          this document.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Originator
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Contract
        - Definition: A contract associated with the Order being responded
          to.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Buyer_ Customer Party.
          Customer Party
        - Definition: The buyer.
        - Cardinality: 1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Originator_ Customer Party.
          Customer Party
        - Definition: The originator.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Beneficiary_ Party. Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Freight Forwarder_ Party.
          Party
        - Definition: A freight forwarder or carrier.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    accounting_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Accounting_ Supplier Party.
          Supplier Party
        - Definition: The accounting supplier party.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    accounting_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Accounting_ Customer Party.
          Customer Party
        - Definition: The accounting customer party.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Accounting
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Delivery
        - Definition: A delivery associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    delivery_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Delivery Terms
        - Definition: A set of delivery terms associated with this document.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Delivery Terms
        - AssociatedObjectClass: Delivery Terms
        - RepresentationTerm: Delivery Terms
    payment_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Payment Means
        - Definition: Expected means of payment.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Payment Means
        - AssociatedObjectClass: Payment Means
        - RepresentationTerm: Payment Means
    payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Payment Terms
        - Definition: A set of payment terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Allowance Charge
        - Definition: A discount or charge that applies to a price
          component.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    transaction_conditions
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Transaction Conditions
        - Definition: A specification of purchasing or sales conditions
          applying to the whole Order.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTerm: Transaction Conditions
        - AssociatedObjectClass: Transaction Conditions
        - RepresentationTerm: Transaction Conditions
    tax_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Tax_ Exchange Rate. Exchange
          Rate
        - Definition: The exchange rate between the document currency and
          the tax currency.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Tax
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    pricing_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Pricing_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the pricing currency.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    payment_exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Payment_ Exchange Rate.
          Exchange Rate
        - Definition: The exchange rate between the document currency and
          the payment currency.
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Payment
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    destination_country
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Destination_ Country. Country
        - Definition: The country of destination (for customs purposes).
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Destination
        - PropertyTerm: Country
        - AssociatedObjectClass: Country
        - RepresentationTerm: Country
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Tax Total
        - Definition: The total amount of a specific type of tax, as
          calculated by the seller.
        - Cardinality: 0..n
        - ObjectClass: Order Response
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    legal_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Legal_ Monetary Total.
          Monetary Total
        - Definition: The total amount of the Order (or counter-offer).
        - Cardinality: 0..1
        - ObjectClass: Order Response
        - PropertyTermQualifier: Legal
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    order_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Order Response. Order Line
        - Definition: A line associated with a line in the Catalogue and
          specifying a kind of item being ordered.
        - Cardinality: 0..n
        - ObjectClass: Order Response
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
    id: Id = field(
        metadata={
            "name": "ID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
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
    order_response_code: OrderResponseCode | None = field(
        default=None,
        metadata={
            "name": "OrderResponseCode",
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
    total_packages_quantity: TotalPackagesQuantity | None = field(
        default=None,
        metadata={
            "name": "TotalPackagesQuantity",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    gross_weight_measure: GrossWeightMeasure | None = field(
        default=None,
        metadata={
            "name": "GrossWeightMeasure",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    net_weight_measure: NetWeightMeasure | None = field(
        default=None,
        metadata={
            "name": "NetWeightMeasure",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    net_net_weight_measure: NetNetWeightMeasure | None = field(
        default=None,
        metadata={
            "name": "NetNetWeightMeasure",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    gross_volume_measure: GrossVolumeMeasure | None = field(
        default=None,
        metadata={
            "name": "GrossVolumeMeasure",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    net_volume_measure: NetVolumeMeasure | None = field(
        default=None,
        metadata={
            "name": "NetVolumeMeasure",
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
    order_reference: tuple[OrderReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    order_document_reference: tuple[OrderDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OrderDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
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
    freight_forwarder_party: FreightForwarderParty | None = field(
        default=None,
        metadata={
            "name": "FreightForwarderParty",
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
    allowance_charge: tuple[AllowanceCharge, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "AllowanceCharge",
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
    legal_monetary_total: LegalMonetaryTotal | None = field(
        default=None,
        metadata={
            "name": "LegalMonetaryTotal",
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
        },
    )


@dataclass(frozen=True, kw_only=True)
class OrderResponse(OrderResponseType):
    """
    A document used to indicate detailed acceptance or rejection of an
    Order or to make a counter-offer.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:OrderResponse-2"
        )
