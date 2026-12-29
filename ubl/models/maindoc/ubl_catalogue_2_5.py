from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ApplicableTerritoryAddress,
    CatalogueLine,
    ContractorCustomerParty,
    DocumentReference,
    ProviderParty,
    ReceiverParty,
    ReferencedContract,
    SellerSupplierParty,
    Signature,
    SourceCatalogueReference,
    TradingTerms,
    ValidityPeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    ActionCode,
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    LineCountNumeric,
    Name,
    Note,
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    RevisionDate,
    RevisionTime,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Catalogue-2"


@dataclass(frozen=True, kw_only=True)
class CatalogueType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Catalogue. Details
    - Definition: A document that describes items, prices, and price
      validity.
    - ObjectClass: Catalogue

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Catalogue
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    action_code
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Action Code. Code
        - Definition: A code signifying whether the transaction is a
          replacement or an update.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Action Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: Replace , Update .
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
        - Examples: winter 2005 collection
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Catalogue
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    revision_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Revision Date. Date
        - Definition: The date, assigned by the seller party, on which the
          information in the Catalogue was last revised.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Revision Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    revision_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Revision Time. Time
        - Definition: The time, assigned by the Seller party, at which the
          information in the Catalogue was last revised.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Revision Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: computer accessories for laptops
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Version. Identifier
        - Definition: An identifier for the current version of the
          Catalogue.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Previous_ Version. Identifier
        - Definition: An identifier for the previous version of the
          Catalogue that is superseded by this version.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Previous
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.0
    line_count_numeric
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue. Line Count. Numeric
        - Definition: The number of Catalogue Lines in the document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTerm: Line Count
        - RepresentationTerm: Numeric
        - DataType: Numeric. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Validity_ Period. Period
        - Definition: A period, assigned by the seller, during which the
          information in the Catalogue is effective. This may be given as
          start and end dates or as a duration.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    referenced_contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Referenced_ Contract. Contract
        - Definition: A contract or framework agreement with which this
          Catalogue is associated.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    source_catalogue_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Source_ Catalogue Reference.
          Catalogue Reference
        - Definition: A reference to the source catalogue.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Source
        - PropertyTerm: Catalogue Reference
        - AssociatedObjectClass: Catalogue Reference
        - RepresentationTerm: Catalogue Reference
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    applicable_territory_address
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Applicable Territory_ Address.
          Address
        - Definition: A geographic or territorial area to which the
          Catalogue as a whole applies.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Applicable Territory
        - PropertyTerm: Address
        - AssociatedObjectClass: Address
        - RepresentationTerm: Address
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Provider_ Party. Party
        - Definition: The Party who provides this Catalogue.
        - Cardinality: 1
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Receiver_ Party. Party
        - Definition: The Party who receives this Catalogue.
        - Cardinality: 1
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Seller_ Supplier Party. Supplier
          Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    contractor_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Contractor_ Customer Party.
          Customer Party
        - Definition: The customer party responsible for the contracts with
          which the Catalogue is associated.
        - Cardinality: 0..1
        - ObjectClass: Catalogue
        - PropertyTermQualifier: Contractor
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    trading_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Trading Terms
        - Definition: The trading terms associated with this Catalogue.
        - Cardinality: 0..n
        - ObjectClass: Catalogue
        - PropertyTerm: Trading Terms
        - AssociatedObjectClass: Trading Terms
        - RepresentationTerm: Trading Terms
    catalogue_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue. Catalogue Line
        - Definition: A line in a Catalogue describing an item of sale.
        - Cardinality: 1..n
        - ObjectClass: Catalogue
        - PropertyTerm: Catalogue Line
        - AssociatedObjectClass: Catalogue Line
        - RepresentationTerm: Catalogue Line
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
    action_code: ActionCode | None = field(
        default=None,
        metadata={
            "name": "ActionCode",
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
    previous_version_id: PreviousVersionId | None = field(
        default=None,
        metadata={
            "name": "PreviousVersionID",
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
    referenced_contract: tuple[ReferencedContract, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedContract",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    source_catalogue_reference: SourceCatalogueReference | None = field(
        default=None,
        metadata={
            "name": "SourceCatalogueReference",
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
    catalogue_line: tuple[CatalogueLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CatalogueLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class Catalogue(CatalogueType):
    """
    A document that describes items, prices, and price validity.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Catalogue-2"
