from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AuthorityParty,
    ConsigneeParty,
    ConsignorParty,
    CrewPerson,
    DocumentDistribution,
    DocumentReference,
    PassengerPerson,
    SendingLogisticsOperatorParty,
    Shipment,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    AdValoremIndicator,
    CustomizationId,
    DeclaredCarriageValueAmount,
    Description,
    Id,
    IssueDate,
    IssueTime,
    ManifestTypeCode,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_basic_components_2_5 import (
    ManifestType as UblCommonBasicComponents25ManifestType,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Manifest-2"


@dataclass(frozen=True, kw_only=True)
class ManifestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Manifest. Details
    - Definition: A document listing the contents, cargo, passengers and
      crew of an airplane, a ship, a truck or a wagon.
    - ObjectClass: Manifest

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Identifier
        - Definition: An identifier for this document.
        - Cardinality: 1
        - ObjectClass: Manifest
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    manifest_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Manifest Type Code. Code
        - Definition: The type of Manifest, expressed as a code.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Manifest Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    manifest_type
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Manifest Type. Text
        - Definition: The type of Manifest, expressed as text.
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTerm: Manifest Type
        - RepresentationTerm: Text
        - DataType: Text. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Description. Text
        - Definition: Textual description of this document instance.
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Version. Identifier
        - Definition: Identifies a version of a common transportation report
          in order to distinguish updates.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    ad_valorem_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Ad Valorem_ Indicator. Indicator
        - Definition: An indicator of whether ad valorem duties are levied
          on commodities described in this manifest (true) or not (false).
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTermQualifier: Ad Valorem
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    declared_carriage_value_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Manifest. Declared_ Carriage Value. Amount
        - Definition: Value declared by the shipper or his agent for the
          purpose of varying the carrier's level of liability from that
          provided in the contract of carriage in case of loss or damage to
          goods or delayed delivery.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTermQualifier: Declared
        - PropertyTerm: Carriage Value
        - RepresentationTerm: Amount
        - DataType: Amount. Type
        - AlternativeBusinessTerms: Interest in Delivery
    sending_logistics_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Sending Logistics Operator_ Party.
          Party
        - Definition: The Party who issues this Manifest.This Party is
          normally the Logistics Operator.
        - Cardinality: 1
        - ObjectClass: Manifest
        - PropertyTermQualifier: Sending Logistics Operator
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    authority_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Authority_ Party. Party
        - Definition: The Authority or regulator who receives this Manifest.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTermQualifier: Authority
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Consignor_ Party. Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Consignee_ Party. Party
        - Definition: The Party who receives the goods.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTermQualifier: Consignee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    crew_person
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Crew_ Person. Person
        - Definition: A person registred as crew in this manifest.
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTermQualifier: Crew
        - PropertyTerm: Person
        - AssociatedObjectClass: Person
        - RepresentationTerm: Person
    passenger_person
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Passenger_ Person. Person
        - Definition: A person registred as passenger in this manifest
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTermQualifier: Passenger
        - PropertyTerm: Person
        - AssociatedObjectClass: Person
        - RepresentationTerm: Person
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Shipment
        - Definition: A shipment associated with this manifest.
        - Cardinality: 0..1
        - ObjectClass: Manifest
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Document Reference
        - Definition: A reference to a document relevant for or associated
          with this common transportation report.
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    document_distribution
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Document Distribution
        - Definition: An interested party to whom this document is
          distributed.
        - Cardinality: 0..n
        - ObjectClass: Manifest
        - PropertyTerm: Document Distribution
        - AssociatedObjectClass: Document Distribution
        - RepresentationTerm: Document Distribution
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Manifest. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Manifest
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
    manifest_type_code: ManifestTypeCode | None = field(
        default=None,
        metadata={
            "name": "ManifestTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    manifest_type: tuple[UblCommonBasicComponents25ManifestType, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ManifestType",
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
    ad_valorem_indicator: AdValoremIndicator | None = field(
        default=None,
        metadata={
            "name": "AdValoremIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    declared_carriage_value_amount: DeclaredCarriageValueAmount | None = field(
        default=None,
        metadata={
            "name": "DeclaredCarriageValueAmount",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    sending_logistics_operator_party: SendingLogisticsOperatorParty = field(
        metadata={
            "name": "SendingLogisticsOperatorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    authority_party: AuthorityParty | None = field(
        default=None,
        metadata={
            "name": "AuthorityParty",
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
    crew_person: tuple[CrewPerson, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CrewPerson",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    passenger_person: tuple[PassengerPerson, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "PassengerPerson",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    shipment: Shipment | None = field(
        default=None,
        metadata={
            "name": "Shipment",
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
    document_distribution: tuple[DocumentDistribution, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentDistribution",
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


@dataclass(frozen=True, kw_only=True)
class Manifest(ManifestType):
    """
    A document listing the contents, cargo, passengers and crew of an
    airplane, a ship, a truck or a wagon.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Manifest-2"
