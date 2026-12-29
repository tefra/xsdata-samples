from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    DocumentReference,
    InventoryPeriod,
    InventoryReportingParty,
    InventoryReportLine,
    RetailerCustomerParty,
    SellerSupplierParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    DocumentCurrencyCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:InventoryReport-2"
)


@dataclass(frozen=True, kw_only=True)
class InventoryReportType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Inventory Report. Details
    - Definition: A report on the quantities of each item that are, or will
      be, in stock. This document is sent by a Buyer (for example a
      retailer) to a Seller (for example a producer).
    - ObjectClass: Inventory Report
    - AlternativeBusinessTerms: Storage status report.

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Identifier
        - Definition: An identifier for the Inventory Report, assigned by
          the Issuer.
        - Cardinality: 1
        - ObjectClass: Inventory Report
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Document Number, Inventory Report Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Inventory Report
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Inventory Report
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Issue Time. Time
        - Definition: The time at which the Inventory Report was issued.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Inventory Report
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Inventory Report. Document_ Currency Code.
          Code
        - Definition: A code signifying the currency in which the Document
          is presented. This may be the same currency as the pricing or as
          the tax.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    inventory_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Inventory_ Period. Period
        - Definition: The period covered by this report.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTermQualifier: Inventory
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Inventory Report
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Inventory Report
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    retailer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Retailer_ Customer Party.
          Customer Party
        - Definition: The retailer, who sends this message.
        - Cardinality: 1
        - ObjectClass: Inventory Report
        - PropertyTermQualifier: Retailer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    inventory_reporting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Inventory Reporting_ Party.
          Party
        - Definition: The Party that is reporting the inventory details.
        - Cardinality: 1
        - ObjectClass: Inventory Report
        - PropertyTermQualifier: Inventory Reporting
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Inventory Report
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    inventory_report_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Inventory Report. Inventory Report Line
        - Definition: A line representing a particular item of sale and
          associated with a line in the Catalogue.
        - Cardinality: 1..n
        - ObjectClass: Inventory Report
        - PropertyTerm: Inventory Report Line
        - AssociatedObjectClass: Inventory Report Line
        - RepresentationTerm: Inventory Report Line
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
    inventory_period: InventoryPeriod | None = field(
        default=None,
        metadata={
            "name": "InventoryPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    document_reference: tuple[DocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentReference",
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
    retailer_customer_party: RetailerCustomerParty = field(
        metadata={
            "name": "RetailerCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    inventory_reporting_party: InventoryReportingParty = field(
        metadata={
            "name": "InventoryReportingParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    seller_supplier_party: SellerSupplierParty | None = field(
        default=None,
        metadata={
            "name": "SellerSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    inventory_report_line: tuple[InventoryReportLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "InventoryReportLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class InventoryReport(InventoryReportType):
    """
    A report on the quantities of each item that are, or will be, in stock.

    This document is sent by a Buyer (for example a retailer) to a Seller
    (for example a producer).
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:InventoryReport-2"
        )
