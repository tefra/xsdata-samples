from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ConsigneeParty,
    ConsignorParty,
    CustomsExitOfficeLocation,
    CustomsParty,
    FreightForwarderParty,
    ImporterParty,
    JurisdictionRegionAddress,
    NotifierParty,
    PreviousCustomsDeclaration,
    Shipment,
    Signature,
    ValidityPeriod,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    NatureOfTransactionCode,
    Note,
    ProfileExecutionId,
    ProfileId,
    SubTypeCode,
    TypeCode,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ImportCustomsDeclaration-2"
)


@dataclass(frozen=True, kw_only=True)
class ImportCustomsDeclarationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Import Customs Declaration. Details
    - Definition: A customs declaration document for importing goods.
    - ObjectClass: Import Customs Declaration

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Identifier
        - Definition: An identifier for this document.
        - Cardinality: 1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Type Code. Code
        - Definition: Code specifying the type of import.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    sub_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Sub_ Type Code.
          Code
        - Definition: Code specifying the subtype of import.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Sub
        - PropertyTerm: Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    nature_of_transaction_code
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Nature Of_
          Transaction Code. Code
        - Definition: Code specifying the type of transactions for this
          import
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Nature Of
        - PropertyTerm: Transaction Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Import Customs Declaration. Version.
          Identifier
        - Definition: Identifies a version of an Import Customs Declaration
          in order to distinguish updates.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Validity_ Period.
          Period
        - Definition: A period, assigned by the issuer, during which the
          information in the declaration is valid.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    customs_exit_office_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Customs Exit
          Office_ Location. Location
        - Definition: Customs exit office of the goods being declared.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Customs Exit Office
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    jurisdiction_region_address
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Jurisdiction
          Region_ Address. Address
        - Definition: A geographic area in which this declaration applies.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Jurisdiction Region
        - PropertyTerm: Address
        - AssociatedObjectClass: Address
        - RepresentationTerm: Address
    importer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Importer_ Party.
          Party
        - Definition: The Party who makes the import declaration, or on
          whose behalf the import declaration is made, and who is the owner
          of the goods or has similar right of disposal over them at the
          time when the declaration is accepted.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Importer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - Examples: Importer (WCO ID 74A)
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Consignor_ Party.
          Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Consignee_ Party.
          Party
        - Definition: The Party who receives the goods.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Consignee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Freight
          Forwarder_ Party. Party
        - Definition: The Party who combines individual smaller consignments
          into a single larger shipment (a so-called consolidated
          consignment or shipment) which is sent to a counterpart who
          mirrors the consolidator's activity by dividing the consolidated
          consignment into its original components.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Customs_ Party.
          Party
        - Definition: The Authority who is legally responsible for
          processing the Declaration.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    notifier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Notifier_ Party.
          Party
        - Definition: The Party who is responsible for contact on master
          level.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Notifier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Shipment
        - Definition: The shipment related to this trade certificate
        - Cardinality: 1
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    previous_customs_declaration
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Previous_ Customs
          Declaration. Customs Declaration
        - Definition: A reference to a previously sent customs declaration.
        - Cardinality: 0..1
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Previous
        - PropertyTerm: Customs Declaration
        - AssociatedObjectClass: Customs Declaration
        - RepresentationTerm: Customs Declaration
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Additional_
          Document Reference. Document Reference
        - Definition: A reference to additional documents related to or
          relevant for this customs declaration.
        - Cardinality: 0..n
        - ObjectClass: Import Customs Declaration
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Import Customs Declaration. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Import Customs Declaration
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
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
    issue_date: IssueDate | None = field(
        default=None,
        metadata={
            "name": "IssueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_time: IssueTime | None = field(
        default=None,
        metadata={
            "name": "IssueTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    type_code: TypeCode | None = field(
        default=None,
        metadata={
            "name": "TypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    sub_type_code: SubTypeCode | None = field(
        default=None,
        metadata={
            "name": "SubTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    nature_of_transaction_code: NatureOfTransactionCode | None = field(
        default=None,
        metadata={
            "name": "NatureOfTransactionCode",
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
    validity_period: ValidityPeriod | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    customs_exit_office_location: CustomsExitOfficeLocation | None = field(
        default=None,
        metadata={
            "name": "CustomsExitOfficeLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    jurisdiction_region_address: JurisdictionRegionAddress | None = field(
        default=None,
        metadata={
            "name": "JurisdictionRegionAddress",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    importer_party: ImporterParty | None = field(
        default=None,
        metadata={
            "name": "ImporterParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    consignor_party: ConsignorParty | None = field(
        default=None,
        metadata={
            "name": "ConsignorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    consignee_party: ConsigneeParty | None = field(
        default=None,
        metadata={
            "name": "ConsigneeParty",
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
    customs_party: CustomsParty | None = field(
        default=None,
        metadata={
            "name": "CustomsParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    notifier_party: NotifierParty | None = field(
        default=None,
        metadata={
            "name": "NotifierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    shipment: Shipment = field(
        metadata={
            "name": "Shipment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    previous_customs_declaration: PreviousCustomsDeclaration | None = field(
        default=None,
        metadata={
            "name": "PreviousCustomsDeclaration",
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


@dataclass(frozen=True, kw_only=True)
class ImportCustomsDeclaration(ImportCustomsDeclarationType):
    """
    A customs declaration document for importing goods.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ImportCustomsDeclaration-2"
