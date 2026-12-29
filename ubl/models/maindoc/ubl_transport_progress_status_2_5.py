from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ReceiverParty,
    SenderParty,
    Signature,
    SourceIssuerParty,
    TransportMeans,
    TransportProgressStatusRequestDocumentReference,
    TransportSchedule,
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
    StatusAvailableIndicator,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:TransportProgressStatus-2"
)


@dataclass(frozen=True, kw_only=True)
class TransportProgressStatusType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transport Progress Status. Details
    - Definition: A document sent from a Transportation Network Manager to
      a Transport Service Provider giving the status of the whereabouts and
      schedule of the transport means involved in a transport service.
    - ObjectClass: Transport Progress Status

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Transport Progress Status
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    status_available_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Progress Status. Status Available_
          Indicator. Indicator
        - Definition: Indicates whether transport progress information is
          available.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTermQualifier: Status Available
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Sender_ Party.
          Party
        - Definition: The Party who sends the Transport Progress Status.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Receiver_ Party.
          Party
        - Definition: The Party who receives the Transport Progress Status.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    source_issuer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Source Issuer_
          Party. Party
        - Definition: The Party who issues the Transport Progress Status.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTermQualifier: Source Issuer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transport_progress_status_request_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Transport Progress
          Status Request_ Document Reference. Document Reference
        - Definition: A reference to the Transport Progress Status Request
          document to which this status report is a response.
        - Cardinality: 0..1
        - ObjectClass: Transport Progress Status
        - PropertyTermQualifier: Transport Progress Status Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    transport_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Transport Means
        - Definition: The transport means by which the current transport
          service is effectuated.
        - Cardinality: 1
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Transport Means
        - AssociatedObjectClass: Transport Means
        - RepresentationTerm: Transport Means
    transport_schedule
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Progress Status. Transport Schedule
        - Definition: Describes the status and schedule of the transport
          means operating the transport service as well as the current
          location of the transport means.
        - Cardinality: 0..n
        - ObjectClass: Transport Progress Status
        - PropertyTerm: Transport Schedule
        - AssociatedObjectClass: Transport Schedule
        - RepresentationTerm: Transport Schedule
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
    status_available_indicator: StatusAvailableIndicator | None = field(
        default=None,
        metadata={
            "name": "StatusAvailableIndicator",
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
    source_issuer_party: SourceIssuerParty | None = field(
        default=None,
        metadata={
            "name": "SourceIssuerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_progress_status_request_document_reference: (
        TransportProgressStatusRequestDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "TransportProgressStatusRequestDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_means: TransportMeans = field(
        metadata={
            "name": "TransportMeans",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    transport_schedule: tuple[TransportSchedule, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportSchedule",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class TransportProgressStatus(TransportProgressStatusType):
    """
    A document sent from a Transportation Network Manager to a Transport
    Service Provider giving the status of the whereabouts and schedule of
    the transport means involved in a transport service.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransportProgressStatus-2"
