from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ReceiverParty,
    ReferencedConsignment,
    ReferencedGoodsItem,
    ReferencedPackage,
    ReferencedTransportEquipment,
    SenderParty,
    Signature,
    TransportationSegment,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    TransportExecutionPlanReferenceId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:GoodsItemItinerary-2"
)


@dataclass(frozen=True, kw_only=True)
class GoodsItemItineraryType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Goods Item Itinerary. Details
    - Definition: A document providing details relating to a transport
      service, such as transport movement, identification of equipment and
      goods, subcontracted service providers, etc.
    - ObjectClass: Goods Item Itinerary

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Version. Identifier
        - Definition: Identifies a version of a Goods Item Itinerary in
          order to distinguish updates.
        - Cardinality: 1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    transport_execution_plan_reference_id
        - ComponentType: BBIE
        - DictionaryEntryName: Goods Item Itinerary. Transport Execution
          Plan Reference. Identifier
        - Definition: The Transport Execution Plan associated with this
          Goods Item Itinerary.
        - Cardinality: 1
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Transport Execution Plan Reference
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Sender_ Party. Party
        - Definition: The Party who sends this Goods Item Itinerary.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Receiver_ Party. Party
        - Definition: The Party who receives this Goods Item Itinerary.
        - Cardinality: 0..1
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    referenced_consignment
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Referenced_
          Consignment. Consignment
        - Definition: A consignment being transported in the transport
          service associated with this Goods Item Itinerary.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Consignment
        - AssociatedObjectClass: Consignment
        - RepresentationTerm: Consignment
    referenced_transport_equipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Referenced_ Transport
          Equipment. Transport Equipment
        - Definition: Transport equipment being transported in the transport
          service associated with this Goods Item Itinerary.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Transport Equipment
        - AssociatedObjectClass: Transport Equipment
        - RepresentationTerm: Transport Equipment
    referenced_package
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Referenced_ Package.
          Package
        - Definition: A package being transported in the transport service
          associated with this Goods Item Itinerary.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Package
        - AssociatedObjectClass: Package
        - RepresentationTerm: Package
    referenced_goods_item
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Referenced_ Goods Item.
          Goods Item
        - Definition: An item of goods being transported in the transport
          service associated with this Goods Item Itinerary.
        - Cardinality: 0..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTermQualifier: Referenced
        - PropertyTerm: Goods Item
        - AssociatedObjectClass: Goods Item
        - RepresentationTerm: Goods Item
    transportation_segment
        - ComponentType: ASBIE
        - DictionaryEntryName: Goods Item Itinerary. Transportation Segment
        - Definition: A part of a transport service that has its own
          Transport Execution Plan. A Transportation Segment may cover
          services other than transport, such as terminal handling, document
          management, customs procedures, etc.
        - Cardinality: 1..n
        - ObjectClass: Goods Item Itinerary
        - PropertyTerm: Transportation Segment
        - AssociatedObjectClass: Transportation Segment
        - RepresentationTerm: Transportation Segment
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
    issue_time: IssueTime = field(
        metadata={
            "name": "IssueTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    version_id: VersionId = field(
        metadata={
            "name": "VersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    transport_execution_plan_reference_id: TransportExecutionPlanReferenceId = field(
        metadata={
            "name": "TransportExecutionPlanReferenceID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    sender_party: SenderParty | None = field(
        default=None,
        metadata={
            "name": "SenderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    receiver_party: ReceiverParty | None = field(
        default=None,
        metadata={
            "name": "ReceiverParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    referenced_consignment: tuple[ReferencedConsignment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedConsignment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    referenced_transport_equipment: tuple[
        ReferencedTransportEquipment, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedTransportEquipment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    referenced_package: tuple[ReferencedPackage, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedPackage",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    referenced_goods_item: tuple[ReferencedGoodsItem, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReferencedGoodsItem",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transportation_segment: tuple[TransportationSegment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportationSegment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class GoodsItemItinerary(GoodsItemItineraryType):
    """
    A document providing details relating to a transport service, such as
    transport movement, identification of equipment and goods,
    subcontracted service providers, etc.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:GoodsItemItinerary-2"
        )
