from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractorCustomerParty,
    DeletedCatalogueReference,
    ProviderParty,
    ReceiverParty,
    ReferencedContract,
    SellerSupplierParty,
    Signature,
    ValidityPeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Description,
    EffectiveDate,
    EffectiveTime,
    Id,
    IssueDate,
    IssueTime,
    Name,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CatalogueDeletion-2"
)


@dataclass(frozen=True, kw_only=True)
class CatalogueDeletionType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Catalogue Deletion. Details
    - Definition: A document used to cancel an entire Catalogue.
    - ObjectClass: Catalogue Deletion

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    effective_date
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Effective Date. Date
        - Definition: The effective date, assigned by the seller, on which
          the Catalogue expires.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Effective Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    effective_time
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Effective Time. Time
        - Definition: The effective time, assigned by the seller, at which
          the Catalogue expires.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Effective Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Version. Identifier
        - Definition: Identifies the current version of the Catalogue.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Catalogue Deletion. Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: stock no longer provided
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Validity_ Period. Period
        - Definition: The period during which the Deletion of the catalogue
          becomes effective. This may be given as start (after date) and end
          dates (before date).
        - Cardinality: 0..n
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    deleted_catalogue_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Deleted_ Catalogue
          Reference. Catalogue Reference
        - Definition: A reference to the Catalogue being deleted.
        - Cardinality: 1
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Deleted
        - PropertyTerm: Catalogue Reference
        - AssociatedObjectClass: Catalogue Reference
        - RepresentationTerm: Catalogue Reference
    referenced_contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Referenced_ Contract.
          Contract
        - Definition: A contract or framework agreement with which the
          Catalogue was associated.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Catalogue Deletion
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Receiver_ Party. Party
        - Definition: The Party who receives the Catalogue Deletion.
        - Cardinality: 1
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Provider_ Party. Party
        - Definition: The Party who sends the Catalogue Deletion.
        - Cardinality: 1
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    contractor_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Catalogue Deletion. Contractor_ Customer
          Party. Customer Party
        - Definition: The customer party responsible for the contracts with
          which the Catalogue was associated.
        - Cardinality: 0..1
        - ObjectClass: Catalogue Deletion
        - PropertyTermQualifier: Contractor
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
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
    effective_date: EffectiveDate | None = field(
        default=None,
        metadata={
            "name": "EffectiveDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    effective_time: EffectiveTime | None = field(
        default=None,
        metadata={
            "name": "EffectiveTime",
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
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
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
    validity_period: tuple[ValidityPeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    deleted_catalogue_reference: DeletedCatalogueReference = field(
        metadata={
            "name": "DeletedCatalogueReference",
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


@dataclass(frozen=True, kw_only=True)
class CatalogueDeletion(CatalogueDeletionType):
    """
    A document used to cancel an entire Catalogue.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:CatalogueDeletion-2"
        )
