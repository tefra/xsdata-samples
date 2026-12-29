from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    BusinessParty,
    DigitalProcess,
    ReceiverParty,
    SenderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:DigitalCapability-2"
)


@dataclass(frozen=True, kw_only=True)
class DigitalCapabilityType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Digital Capability. Details
    - Definition: A document used to provide information about a business
      party and its digital trade capabilities.
    - ObjectClass: Digital Capability

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.2
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Digital Capability
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Digital Capability
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Version Identifier.
          Identifier
        - Definition: Identifies the current version of party's digital
          capabilities.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Capability. Previous Version
          Identifier. Identifier
        - Definition: Identifies the previous version of party's digital
          capabilities.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTerm: Previous Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Capability. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Digital Capability
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Capability. Sender_ Party. Party
        - Definition: The Party who sends these Digital Capabilities. This
          Party may be the owner of these Digital Capabilities or a
          third-Party who acts on behalf of the owner (e.g. service
          provider).
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Capability. Receiver_ Party. Party
        - Definition: The Party who receives these Digital Capabilities.
        - Cardinality: 0..1
        - ObjectClass: Digital Capability
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    business_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Capability. Business_ Party. Party
        - Definition: The Party who owns these Digital Capabilities.
        - Cardinality: 1
        - ObjectClass: Digital Capability
        - PropertyTermQualifier: Business
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    digital_process
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Capability. Digital Process
        - Definition: The digital trade processes supported by the party.
        - Cardinality: 1..n
        - ObjectClass: Digital Capability
        - PropertyTerm: Digital Process
        - AssociatedObjectClass: Digital Process
        - RepresentationTerm: Digital Process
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
    business_party: BusinessParty = field(
        metadata={
            "name": "BusinessParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    digital_process: tuple[DigitalProcess, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DigitalProcess",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class DigitalCapability(DigitalCapabilityType):
    """
    A document used to provide information about a business party and its
    digital trade capabilities.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:DigitalCapability-2"
        )
