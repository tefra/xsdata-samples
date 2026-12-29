from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ReceiverParty,
    ResponsibleParty,
    SenderParty,
    Shipment,
    ShipperParty,
    Signature,
    WeighingParty,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    WeightStatementTypeCode,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:WeightStatement-2"
)


@dataclass(frozen=True, kw_only=True)
class WeightStatementType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Weight Statement. Details
    - Definition: A document used to report weight or verified mass
      measurements in the transport chain.
    - ObjectClass: Weight Statement
    - AlternativeBusinessTerms: Weight Declaration, Weight Certificate

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.2
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: SMDG
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: SOLAS
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Weight Statement
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Weight Statement
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    weight_statement_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Weight Statement. Weight Statement Type Code.
          Code
        - Definition: A code signifying the type of Weight Statement.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTerm: Weight Statement Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: VGM, WeightCertificate
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Weight Statement
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Sender_ Party. Party
        - Definition: The Party who sends this Weight Statement (e.g.
          Weighing Station, Shipper, Freight Forwarder, Carrier, ...).
        - Cardinality: 1
        - ObjectClass: Weight Statement
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Receiver_ Party. Party
        - Definition: The Party who receives this Weight Statement (e.g.
          carrier, terminal operator, ...).
        - Cardinality: 1
        - ObjectClass: Weight Statement
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    weighing_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Weighing_ Party. Party
        - Definition: The Party who executes the weight measure (e.g.
          weighing station).
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTermQualifier: Weighing
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipper_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Shipper_ Party. Party
        - Definition: The Party who plays the role of the Shipper (BCO, FF
          or NVOCC) who is responsible for the VGM (e.g. according the SOLAS
          Convention).
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTermQualifier: Shipper
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    responsible_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Responsible_ Party. Party
        - Definition: The Party who signs the Verified Gross Mass (VGM) on
          behalf of the Shipper.
        - Cardinality: 0..1
        - ObjectClass: Weight Statement
        - PropertyTermQualifier: Responsible
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Weight Statement. Shipment
        - Definition: The relevant shipment information with details on the
          transport equipment weight or mass measurements, including
          verified gross mass (VGM) information.
        - Cardinality: 1
        - ObjectClass: Weight Statement
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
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
    weight_statement_type_code: WeightStatementTypeCode | None = field(
        default=None,
        metadata={
            "name": "WeightStatementTypeCode",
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
    weighing_party: WeighingParty | None = field(
        default=None,
        metadata={
            "name": "WeighingParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    shipper_party: ShipperParty | None = field(
        default=None,
        metadata={
            "name": "ShipperParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    responsible_party: ResponsibleParty | None = field(
        default=None,
        metadata={
            "name": "ResponsibleParty",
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


@dataclass(frozen=True, kw_only=True)
class WeightStatement(WeightStatementType):
    """
    A document used to report weight or verified mass measurements in the
    transport chain.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:WeightStatement-2"
        )
