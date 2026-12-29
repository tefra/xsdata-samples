from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    CustomsParty,
    DisposalFacilityParty,
    DocumentReference,
    NotifierParty,
    ReceiverParty,
    RecoveryFacilityParty,
    SenderParty,
    Shipment,
    Signature,
    WasteProducerParty,
)
from ..common.ubl_common_basic_components_2_5 import (
    ConsignmentQuantity,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    WasteNotificationTypeCode,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:WasteNotification-2"
)


@dataclass(frozen=True, kw_only=True)
class WasteNotificationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Waste Notification. Details
    - Definition: A document used to notify the competent authorities of
      planned movements of waste.
    - ObjectClass: Waste Notification

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    waste_notification_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Waste Notification Type.
          Code
        - Definition: A code signifying the type of this Waste Notification.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: Waste Notification Type
        - RepresentationTerm: Code
        - DataType: Code. Type
    consignment_quantity
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Notification. Consignment Quantity.
          Quantity
        - Definition: Estimated total number of shipments for this
          Notification Document.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTerm: Consignment Quantity
        - RepresentationTerm: Quantity
        - DataType: Quantity. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Waste Notification
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Sender_ Party. Party
        - Definition: The Party sending this document.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Receiver_ Party. Party
        - Definition: The Party receiving this document.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    notifier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Notifier_ Party. Party
        - Definition: The Party responsible for providing the Waste
          Notification information and acting in the role of notifier in the
          waste movement process.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Notifier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Customs_ Party. Party
        - Definition: The competent authority granting a permit to export or
          import the waste.
        - Cardinality: 1..n
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    disposal_facility_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Disposal Facility_ Party.
          Party
        - Definition: The Party disposing of the waste material.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Disposal Facility
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    recovery_facility_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Recovery Facility_ Party.
          Party
        - Definition: The Party recovering the waste material.
        - Cardinality: 0..1
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Recovery Facility
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    waste_producer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Waste Producer_ Party.
          Party
        - Definition: The Party producing the waste material.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTermQualifier: Waste Producer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Shipment
        - Definition: The relevant shipment information describing the
          planned transport and the waste material.
        - Cardinality: 1
        - ObjectClass: Waste Notification
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Notification. Document Reference
        - Definition: A reference to a relevant document associated with
          this Waste Movement.
        - Cardinality: 0..n
        - ObjectClass: Waste Notification
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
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
    waste_notification_type_code: WasteNotificationTypeCode | None = field(
        default=None,
        metadata={
            "name": "WasteNotificationTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    consignment_quantity: ConsignmentQuantity | None = field(
        default=None,
        metadata={
            "name": "ConsignmentQuantity",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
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
    sender_party: SenderParty = field(
        metadata={
            "name": "SenderParty",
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
    notifier_party: NotifierParty = field(
        metadata={
            "name": "NotifierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    customs_party: tuple[CustomsParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "CustomsParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    disposal_facility_party: DisposalFacilityParty | None = field(
        default=None,
        metadata={
            "name": "DisposalFacilityParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    recovery_facility_party: RecoveryFacilityParty | None = field(
        default=None,
        metadata={
            "name": "RecoveryFacilityParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    waste_producer_party: WasteProducerParty = field(
        metadata={
            "name": "WasteProducerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    shipment: Shipment = field(
        metadata={
            "name": "Shipment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    document_reference: tuple[DocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class WasteNotification(WasteNotificationType):
    """
    A document used to notify the competent authorities of planned
    movements of waste.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:WasteNotification-2"
        )
