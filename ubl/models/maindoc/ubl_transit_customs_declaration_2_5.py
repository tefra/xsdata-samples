from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ConsigneeParty,
    ConsignorParty,
    CustomsParty,
    ExportCustomsExitOfficeLocation,
    FreightForwarderParty,
    ImportCustomsExitOfficeLocation,
    JurisdictionRegionAddress,
    NotifierParty,
    PreviousCustomsDeclaration,
    Shipment,
    Signature,
    TransitCustomsExitOfficeLocation,
    TransitExporterParty,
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
    "urn:oasis:names:specification:ubl:schema:xsd:TransitCustomsDeclaration-2"
)


@dataclass(frozen=True, kw_only=True)
class TransitCustomsDeclarationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transit Customs Declaration. Details
    - Definition: A document that describes an import customs declaration.
    - ObjectClass: Transit Customs Declaration

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Identifier
        - Definition: An identifier for this document.
        - Cardinality: 1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Type Code. Code
        - Definition: Code specifying the type of transit customs
          declaration.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    sub_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Sub_ Type Code.
          Code
        - Definition: Code specifying the subtype of transit customs
          declaration.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Sub
        - PropertyTerm: Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    nature_of_transaction_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Nature Of_
          Transaction Code. Code
        - Definition: Code specifying the type of transaction for this
          export.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Nature Of
        - PropertyTerm: Transaction Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transit Customs Declaration. Version.
          Identifier
        - Definition: Identifies a version of a transit customs declaration
          in order to distinguish updates.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Validity_
          Period. Period
        - Definition: A period, assigned by the issuer, during which the
          information in this declaration is effective.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    export_customs_exit_office_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Export Customs
          Exit Office_ Location. Location
        - Definition: Customs office of exit of the goods being declared for
          export.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Export Customs Exit Office
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    transit_customs_exit_office_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Transit Customs
          Exit Office_ Location. Location
        - Definition: Customs office of exit of the goods being declared for
          transit.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Transit Customs Exit Office
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    import_customs_exit_office_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Import Customs
          Exit Office_ Location. Location
        - Definition: Customs office of exit of the goods being declared for
          import.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Import Customs Exit Office
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    jurisdiction_region_address
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Jurisdiction
          Region_ Address. Address
        - Definition: A geographic area in which this declaration is
          relevant.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Jurisdiction Region
        - PropertyTerm: Address
        - AssociatedObjectClass: Address
        - RepresentationTerm: Address
    transit_exporter_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Transit
          Exporter_ Party. Party
        - Definition: The Party who makes the Transit Customs Declaration,
          or on whose behalf the Transit Customs Declaration is made. This
          Party is the owner of the Goods or has similar right of disposal
          over them at the time when the Declaration is accepted.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Transit Exporter
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Consignor_
          Party. Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Consignee_
          Party. Party
        - Definition: The Party who receives the goods.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Consignee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Freight
          Forwarder_ Party. Party
        - Definition: The Party who combines individual smaller consignments
          into a single larger shipment (a so-called consolidated
          consignment or shipment) which is sent to a counterpart who
          mirrors the consolidator's activity by dividing the consolidated
          consignment into its original components.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Customs_ Party.
          Party
        - Definition: The Authority who is legally responsible for
          processing the Declaration.
        - Cardinality: 1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    notifier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Notifier_ Party.
          Party
        - Definition: The Party who is responsible for contact on master
          level.
        - Cardinality: 0..1
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Notifier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Shipment
        - Definition: The shipment related to this trade certificate.
        - Cardinality: 0..n
        - ObjectClass: Transit Customs Declaration
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    previous_customs_declaration
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Previous_
          Customs Declaration. Customs Declaration
        - Definition: A reference to a previously sent transit customs
          declaration.
        - Cardinality: 0..n
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Previous
        - PropertyTerm: Customs Declaration
        - AssociatedObjectClass: Customs Declaration
        - RepresentationTerm: Customs Declaration
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Additional_
          Document Reference. Document Reference
        - Definition: A reference to a additional documents relevant for
          this transit customs declaration.
        - Cardinality: 0..n
        - ObjectClass: Transit Customs Declaration
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transit Customs Declaration. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transit Customs Declaration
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
    export_customs_exit_office_location: (
        ExportCustomsExitOfficeLocation | None
    ) = field(
        default=None,
        metadata={
            "name": "ExportCustomsExitOfficeLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transit_customs_exit_office_location: (
        TransitCustomsExitOfficeLocation | None
    ) = field(
        default=None,
        metadata={
            "name": "TransitCustomsExitOfficeLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    import_customs_exit_office_location: (
        ImportCustomsExitOfficeLocation | None
    ) = field(
        default=None,
        metadata={
            "name": "ImportCustomsExitOfficeLocation",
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
    transit_exporter_party: TransitExporterParty | None = field(
        default=None,
        metadata={
            "name": "TransitExporterParty",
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
    customs_party: CustomsParty = field(
        metadata={
            "name": "CustomsParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    notifier_party: NotifierParty | None = field(
        default=None,
        metadata={
            "name": "NotifierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    shipment: tuple[Shipment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Shipment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    previous_customs_declaration: tuple[PreviousCustomsDeclaration, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "PreviousCustomsDeclaration",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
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
class TransitCustomsDeclaration(TransitCustomsDeclarationType):
    """
    A document that describes an import customs declaration.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransitCustomsDeclaration-2"
