from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ApplicableTerritoryAddress,
    CatalogueRequestLine,
    ContractorCustomerParty,
    DocumentReference,
    ProviderParty,
    ReceiverParty,
    ReferencedContract,
    RequestedCatalogueReference,
    RequestedClassificationScheme,
    RequestedLanguage,
    SellerSupplierParty,
    Signature,
    TradingTerms,
    ValidityPeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    ItemUpdateRequestIndicator,
    LineCountNumeric,
    Name,
    Note,
    PricingUpdateRequestIndicator,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CatalogueRequest-2"
)


@dataclass(frozen=True, kw_only=True)
class CatalogueRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Catalogue Request. Details
    - Definition: A document used to request a Catalogue.
    - ObjectClass: Catalogue Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
        - Examples: winter 2005 collection
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: latest computer accessories for laptops
    pricing_update_request_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Pricing Update Request_
          Indicator. Indicator
        - Definition: Indicates a request for a pricing update.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Pricing Update Request
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
        - Examples: default is true
    item_update_request_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Item Update Request_
          Indicator. Indicator
        - Definition: Indicates a request for an update of the item
          specifications.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Item Update Request
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
        - Examples: default is true
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Request. Line Count. Numeric
        - Definition: The number of Catalogue Lines in this document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Validity_ Period. Period
        - Definition: The period, assigned by the Catalogue Managing party,
          during which the information in the Catalogue requested is to be
          effective. This may be given as start and end dates or a duration.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Receiver_ Party. Party
        - Definition: The Party who receives the Catalogue Request.
        - Cardinality: 1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Provider_ Party. Party
        - Definition: The Party who sends the Catalogue Request.
        - Cardinality: 1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    contractor_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Contractor_ Customer
          Party. Customer Party
        - Definition: The customer party responsible for the contracts with
          which the Catalogue is associated.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Contractor
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    requested_catalogue_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Requested_ Catalogue
          Reference. Catalogue Reference
        - Definition: A reference to a specific Catalogue; used if the
          Catalogue Request is for an update.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Requested
        - PropertyTerm: Catalogue Reference
        - AssociatedObjectClass: Catalogue Reference
        - RepresentationTerm: Catalogue Reference
    referenced_contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Referenced_ Contract.
          Contract
        - Definition: A contract or framework agreement with which the
          Catalogue being requested is associated.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    trading_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Trading Terms
        - Definition: The trading terms associated with the requested
          Catalogue.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTerm: Trading Terms
        - AssociatedObjectClass: Trading Terms
        - RepresentationTerm: Trading Terms
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    applicable_territory_address
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Applicable Territory_
          Address. Address
        - Definition: A reference to a territory (region, country, city,
          etc.) to which the requested Catalogue will apply, expressed as an
          Address.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Applicable Territory
        - PropertyTerm: Address
        - AssociatedObjectClass: Address
        - RepresentationTerm: Address
    requested_language
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Requested_ Language.
          Language
        - Definition: The language in which the Catalogue is requested to be
          provided.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Requested
        - PropertyTerm: Language
        - AssociatedObjectClass: Language
        - RepresentationTerm: Language
    requested_classification_scheme
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Requested_ Classification
          Scheme. Classification Scheme
        - Definition: A requested classification scheme for the requested
          Catalogue.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTermQualifier: Requested
        - PropertyTerm: Classification Scheme
        - AssociatedObjectClass: Classification Scheme
        - RepresentationTerm: Classification Scheme
    catalogue_request_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Request. Catalogue Request Line
        - Definition: An association to specific Catalogue Lines for the
          catalogue requested.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Request
        - PropertyTerm: Catalogue Request Line
        - AssociatedObjectClass: Catalogue Request Line
        - RepresentationTerm: Catalogue Request Line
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
    uuid: Uuid | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    name: Name | None = field(
        default=None,
        metadata={
            "name": "Name",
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
    description: tuple[Description, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    pricing_update_request_indicator: PricingUpdateRequestIndicator | None = (
        field(
            default=None,
            metadata={
                "name": "PricingUpdateRequestIndicator",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
            },
        )
    )
    item_update_request_indicator: ItemUpdateRequestIndicator | None = field(
        default=None,
        metadata={
            "name": "ItemUpdateRequestIndicator",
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
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    receiver_party: ReceiverParty = field(
        metadata={
            "name": "ReceiverParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    provider_party: ProviderParty = field(
        metadata={
            "name": "ProviderParty",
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
    contractor_customer_party: ContractorCustomerParty | None = field(
        default=None,
        metadata={
            "name": "ContractorCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    requested_catalogue_reference: RequestedCatalogueReference | None = field(
        default=None,
        metadata={
            "name": "RequestedCatalogueReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    referenced_contract: tuple[ReferencedContract, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedContract",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    trading_terms: tuple[TradingTerms, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TradingTerms",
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
    applicable_territory_address: tuple[ApplicableTerritoryAddress, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "ApplicableTerritoryAddress",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    requested_language: RequestedLanguage | None = field(
        default=None,
        metadata={
            "name": "RequestedLanguage",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    requested_classification_scheme: tuple[
        RequestedClassificationScheme, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "RequestedClassificationScheme",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    catalogue_request_line: tuple[CatalogueRequestLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CatalogueRequestLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class CatalogueRequest(CatalogueRequestType):
    """
    A document used to request a Catalogue.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:CatalogueRequest-2"
        )
