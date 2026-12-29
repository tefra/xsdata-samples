from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    CataloguePricingUpdateLine,
    ContractorCustomerParty,
    DefaultLanguage,
    ProviderParty,
    ReceiverParty,
    ReferencedContract,
    RelatedCatalogueReference,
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
    LineCountNumeric,
    Name,
    Note,
    ProfileExecutionId,
    ProfileId,
    RevisionDate,
    RevisionTime,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CataloguePricingUpdate-2"
)


@dataclass(frozen=True, kw_only=True)
class CataloguePricingUpdateType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Catalogue Pricing Update. Details
    - Definition: A document used to update information about prices in an
      existing Catalogue.
    - ObjectClass: Catalogue Pricing Update

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the subset of UBL
          being used.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
        - Examples: Seasonal Promotion
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    revision_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Revision Date. Date
        - Definition: The date, assigned by the seller, on which the
          Catalogue was revised.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Revision Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    revision_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Revision Time. Time
        - Definition: The time, assigned by the seller, at which the
          Catalogue was revised.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Revision Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Description. Text
        - Definition: Describes the Catalogue Revision.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: adjustment of prices for Christmas trading period
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Version. Identifier
        - Definition: Indicates the current version of the catalogue.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Pricing Update. Line Count. Numeric
        - Definition: The number of lines in the document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Validity_ Period.
          Period
        - Definition: A period, assigned by the seller, during which the
          information in the Catalogue Revision is effective. This may be
          given as start and end dates or as a duration.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    related_catalogue_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Related_ Catalogue
          Reference. Catalogue Reference
        - Definition: A reference to the Catalogue being updated.
        - Cardinality: 1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Related
        - PropertyTerm: Catalogue Reference
        - AssociatedObjectClass: Catalogue Reference
        - RepresentationTerm: Catalogue Reference
    referenced_contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Referenced_
          Contract. Contract
        - Definition: A contract or framework agreement with which the
          Catalogue is associated.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Provider_ Party.
          Party
        - Definition: The Party who sends the Catalogue Pricing Update.
        - Cardinality: 1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Receiver_ Party.
          Party
        - Definition: The Party who receives the Catalogue Pricing Update.
        - Cardinality: 1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Seller_ Supplier
          Party. Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    contractor_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Contractor_
          Customer Party. Customer Party
        - Definition: The customer party responsible for the contracts with
          which the Catalogue is associated.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Contractor
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    trading_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Trading Terms
        - Definition: The trading terms associated with the Catalogue.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Trading Terms
        - AssociatedObjectClass: Trading Terms
        - RepresentationTerm: Trading Terms
    default_language
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Default_ Language.
          Language
        - Definition: The default language for the catalogue pricing update.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Pricing Update
        - PropertyTermQualifier: Default
        - PropertyTerm: Language
        - AssociatedObjectClass: Language
        - RepresentationTerm: Language
    catalogue_pricing_update_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Pricing Update. Catalogue Pricing
          Update Line
        - Definition: One or more lines in the Catalogue Pricing Update,
          each line updating a specific catalogue item.
        - Cardinality: 1..n
        - ObjectClass: Catalogue Pricing Update
        - PropertyTerm: Catalogue Pricing Update Line
        - AssociatedObjectClass: Catalogue Pricing Update Line
        - RepresentationTerm: Catalogue Pricing Update Line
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
    revision_date: RevisionDate | None = field(
        default=None,
        metadata={
            "name": "RevisionDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    revision_time: RevisionTime | None = field(
        default=None,
        metadata={
            "name": "RevisionTime",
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
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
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
    related_catalogue_reference: RelatedCatalogueReference = field(
        metadata={
            "name": "RelatedCatalogueReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    referenced_contract: tuple[ReferencedContract, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedContract",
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
    provider_party: ProviderParty = field(
        metadata={
            "name": "ProviderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    receiver_party: ReceiverParty = field(
        metadata={
            "name": "ReceiverParty",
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
    trading_terms: tuple[TradingTerms, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TradingTerms",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    default_language: DefaultLanguage | None = field(
        default=None,
        metadata={
            "name": "DefaultLanguage",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    catalogue_pricing_update_line: tuple[CataloguePricingUpdateLine, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "CataloguePricingUpdateLine",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
                "min_occurs": 1,
            },
        )
    )


@dataclass(frozen=True, kw_only=True)
class CataloguePricingUpdate(CataloguePricingUpdateType):
    """
    A document used to update information about prices in an existing
    Catalogue.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CataloguePricingUpdate-2"
