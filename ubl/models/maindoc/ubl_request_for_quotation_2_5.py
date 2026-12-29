from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    BeneficiaryParty,
    BuyerCustomerParty,
    CatalogueDocumentReference,
    Contract,
    Delivery,
    DeliveryTerms,
    DestinationCountry,
    OriginatorCustomerParty,
    RequestedValidityPeriod,
    RequestForQuotationLine,
    SellerSupplierParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Note,
    PricingCurrencyCode,
    ProfileExecutionId,
    ProfileId,
    SubmissionDueDate,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:RequestForQuotation-2"
)


@dataclass(frozen=True, kw_only=True)
class RequestForQuotationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Request For Quotation. Details
    - Definition: A document used to request a Quotation for goods and
      services from a Seller.
    - ObjectClass: Request For Quotation
    - AlternativeBusinessTerms: Purchase Order

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    submission_due_date
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Submission Due Date.
          Date
        - Definition: The due date for submission of the Quotation.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Submission Due Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    pricing_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Pricing_ Currency
          Code. Code
        - Definition: The currency that the Seller will use to price the
          Quotation.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Pricing
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Request For Quotation. Line Count. Numeric
        - Definition: The number of Request For Quotation Lines in this
          document.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    requested_validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Requested Validity_
          Period. Period
        - Definition: The validity period requested for this Quotation.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Requested Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    catalogue_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Catalogue_ Document
          Reference. Document Reference
        - Definition: The Catalogue on which this Request for Quotation is
          based.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Catalogue
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    originator_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Originator_ Customer
          Party. Customer Party
        - Definition: The originator.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Originator
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    beneficiary_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Beneficiary_ Party.
          Party
        - Definition: A Party for whom the associated transaction is
          ultimately intended or who derives benefit from it.
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Beneficiary
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Seller_ Supplier
          Party. Supplier Party
        - Definition: The seller.
        - Cardinality: 1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Buyer_ Customer Party.
          Customer Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    delivery
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Delivery
        - Definition: A delivery associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTerm: Delivery
        - AssociatedObjectClass: Delivery
        - RepresentationTerm: Delivery
    delivery_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Delivery Terms
        - Definition: A set of delivery terms associated with this document.
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTerm: Delivery Terms
        - AssociatedObjectClass: Delivery Terms
        - RepresentationTerm: Delivery Terms
    destination_country
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Destination_ Country.
          Country
        - Definition: The country of destination of potential orders (for
          customs purposes).
        - Cardinality: 0..1
        - ObjectClass: Request For Quotation
        - PropertyTermQualifier: Destination
        - PropertyTerm: Country
        - AssociatedObjectClass: Country
        - RepresentationTerm: Country
    contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Contract
        - Definition: A contract associated with this Request for
          Quotation..
        - Cardinality: 0..n
        - ObjectClass: Request For Quotation
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    request_for_quotation_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Request For Quotation. Request For Quotation
          Line
        - Definition: A line specifying a kind of item of sale.
        - Cardinality: 1..n
        - ObjectClass: Request For Quotation
        - PropertyTerm: Request For Quotation Line
        - AssociatedObjectClass: Request For Quotation Line
        - RepresentationTerm: Request For Quotation Line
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
    issue_time: IssueTime = field(
        metadata={
            "name": "IssueTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    submission_due_date: SubmissionDueDate | None = field(
        default=None,
        metadata={
            "name": "SubmissionDueDate",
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
    pricing_currency_code: PricingCurrencyCode | None = field(
        default=None,
        metadata={
            "name": "PricingCurrencyCode",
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
    requested_validity_period: RequestedValidityPeriod | None = field(
        default=None,
        metadata={
            "name": "RequestedValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    catalogue_document_reference: CatalogueDocumentReference | None = field(
        default=None,
        metadata={
            "name": "CatalogueDocumentReference",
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
    seller_supplier_party: SellerSupplierParty = field(
        metadata={
            "name": "SellerSupplierParty",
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
    destination_country: DestinationCountry | None = field(
        default=None,
        metadata={
            "name": "DestinationCountry",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    contract: tuple[Contract, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Contract",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    request_for_quotation_line: tuple[RequestForQuotationLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RequestForQuotationLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class RequestForQuotation(RequestForQuotationType):
    """
    A document used to request a Quotation for goods and services from a
    Seller.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:RequestForQuotation-2"
