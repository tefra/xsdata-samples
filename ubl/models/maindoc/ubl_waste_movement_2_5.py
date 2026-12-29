from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    DisposalFacilityParty,
    DocumentDistribution,
    DocumentReference,
    NotifierParty,
    ReceiverParty,
    RecoveryFacilityParty,
    SenderParty,
    Shipment,
    Signature,
    WasteNotificationDocumentReference,
    WasteProducerParty,
    WeightStatementDocumentReference,
)
from ..common.ubl_common_basic_components_2_5 import (
    ConsignmentQuantity,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    ProfileExecutionId,
    ProfileId,
    SequenceNumberId,
    UblversionId,
    Uuid,
    WasteMovementTypeCode,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:WasteMovement-2"


@dataclass(frozen=True, kw_only=True)
class WasteMovementType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Waste Movement. Details
    - Definition: A document used to report the transport of waste.
    - ObjectClass: Waste Movement

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    waste_movement_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Waste Movement Type. Code
        - Definition: A code signifying the type of this Waste Movement.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Waste Movement Type
        - RepresentationTerm: Code
        - DataType: Code. Type
    sequence_number_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Sequence Number Identifier.
          Identifier
        - Definition: Sequence number of this Waste Movement Document
          referring to the Waste Notification Document.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Sequence Number Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    consignment_quantity
        - ComponentType: BBIE
        - DictionaryEntryName: Waste Movement. Consignment Quantity.
          Quantity
        - Definition: Estimated total number of shipments for the Waste
          Notification document.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTerm: Consignment Quantity
        - RepresentationTerm: Quantity
        - DataType: Quantity. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Waste Movement
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Sender_ Party. Party
        - Definition: The Party sending this document.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Receiver_ Party. Party
        - Definition: The Party receiving this document.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    notifier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Notifier_ Party. Party
        - Definition: The Party that acts as the notifier in relation to the
          Waste Movements covered by this document.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Notifier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    disposal_facility_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Disposal Facility_ Party.
          Party
        - Definition: The Party disposing of the waste material.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Disposal Facility
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    recovery_facility_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Recovery Facility_ Party.
          Party
        - Definition: The Party recovering the waste material.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Recovery Facility
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    waste_producer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Waste Producer_ Party. Party
        - Definition: The Party producing the waste material.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Waste Producer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Shipment
        - Definition: The relevant shipment information describing the
          planned transport and the waste material.
        - Cardinality: 1
        - ObjectClass: Waste Movement
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    waste_notification_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Waste Notification_ Document
          Reference. Document Reference
        - Definition: A reference to the Waste Notification document.
        - Cardinality: 0..1
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Waste Notification
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    weight_statement_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Weight Statement_ Document
          Reference. Document Reference
        - Definition: A reference to a Weight Statement document.
        - Cardinality: 0..n
        - ObjectClass: Waste Movement
        - PropertyTermQualifier: Weight Statement
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Document Reference
        - Definition: A reference to a relevant document associated with
          this Waste Movement.
        - Cardinality: 0..n
        - ObjectClass: Waste Movement
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    document_distribution
        - ComponentType: ASBIE
        - DictionaryEntryName: Waste Movement. Document Distribution
        - Definition: A distribution of this document to an interested
          Party.
        - Cardinality: 0..n
        - ObjectClass: Waste Movement
        - PropertyTerm: Document Distribution
        - AssociatedObjectClass: Document Distribution
        - RepresentationTerm: Document Distribution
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
    waste_movement_type_code: WasteMovementTypeCode | None = field(
        default=None,
        metadata={
            "name": "WasteMovementTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    sequence_number_id: SequenceNumberId | None = field(
        default=None,
        metadata={
            "name": "SequenceNumberID",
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
    waste_notification_document_reference: (
        WasteNotificationDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "WasteNotificationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    weight_statement_document_reference: tuple[
        WeightStatementDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "WeightStatementDocumentReference",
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


@dataclass(frozen=True, kw_only=True)
class WasteMovement(WasteMovementType):
    """
    A document used to report the transport of waste.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:WasteMovement-2"
        )
