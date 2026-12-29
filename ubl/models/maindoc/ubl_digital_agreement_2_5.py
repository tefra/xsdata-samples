from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AgreementCountry,
    DigitalAgreementTerms,
    DigitalProcess,
    GovernorParty,
    ParticipantParty,
    RequiredCertificationDocumentReference,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    AgreementTypeCode,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    RequiredResponseMessageLevelCode,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:DigitalAgreement-2"
)


@dataclass(frozen=True, kw_only=True)
class DigitalAgreementType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Digital Agreement. Details
    - Definition: A document used to support business parties agreeing on a
      set of digital processes, terms and conditions to ensure
      interoperability.
    - ObjectClass: Digital Agreement
    - AlternativeBusinessTerms: Trading Partner Agreement, TPA

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.2
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: EESPA
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    agreement_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Agreement Type Code. Code
        - Definition: A code signifying the type of digital agreement (e.g.
          bi-lateral, multi-lateral).
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Agreement Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: multi-lateral
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Version Identifier.
          Identifier
        - Definition: Identifies the current version of this digital
          agreement.
        - Cardinality: 1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Previous Version
          Identifier. Identifier
        - Definition: Identifies the previous version of this digital
          agreement.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Previous Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1
    required_response_message_level_code
        - ComponentType: BBIE
        - DictionaryEntryName: Digital Agreement. Required_ Response Message
          Level Code. Code
        - Definition: A code signifying the minimum response message level
          the parties are required to provide (e.g. EESPA response message
          level).
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTermQualifier: Required
        - PropertyTerm: Response Message Level Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: RM2
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Digital Agreement
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    governor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Governor_ Party. Party
        - Definition: The Party who governs the Agreement (e.g. a
          multi-lateral Digital Agreement).
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTermQualifier: Governor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    participant_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Participant Party
        - Definition: The business parties agreeing on a set of digital
          processes, terms and conditions to ensure interoperability.
        - Cardinality: 1..n
        - ObjectClass: Digital Agreement
        - PropertyTerm: Participant Party
        - AssociatedObjectClass: Participant Party
        - RepresentationTerm: Participant Party
    agreement_country
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Agreement_ Country.
          Country
        - Definition: The country to which this digital agreement applies.
        - Cardinality: 0..n
        - ObjectClass: Digital Agreement
        - PropertyTermQualifier: Agreement
        - PropertyTerm: Country
        - AssociatedObjectClass: Country
        - RepresentationTerm: Country
    required_certification_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Required Certification_
          Document Reference. Document Reference
        - Definition: A reference to a certification document required by
          this digital agreement.
        - Cardinality: 0..n
        - ObjectClass: Digital Agreement
        - PropertyTermQualifier: Required Certification
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    digital_agreement_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Digital Agreement Terms
        - Definition: A reference to digital agreement terms and conditions.
        - Cardinality: 0..1
        - ObjectClass: Digital Agreement
        - PropertyTerm: Digital Agreement Terms
        - AssociatedObjectClass: Digital Agreement Terms
        - RepresentationTerm: Digital Agreement Terms
    digital_process
        - ComponentType: ASBIE
        - DictionaryEntryName: Digital Agreement. Digital Process
        - Definition: The digital processes in scope of this digital
          agreement.
        - Cardinality: 1..n
        - ObjectClass: Digital Agreement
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
    agreement_type_code: AgreementTypeCode | None = field(
        default=None,
        metadata={
            "name": "AgreementTypeCode",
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
    previous_version_id: PreviousVersionId | None = field(
        default=None,
        metadata={
            "name": "PreviousVersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    required_response_message_level_code: (
        RequiredResponseMessageLevelCode | None
    ) = field(
        default=None,
        metadata={
            "name": "RequiredResponseMessageLevelCode",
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
    governor_party: GovernorParty | None = field(
        default=None,
        metadata={
            "name": "GovernorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    participant_party: tuple[ParticipantParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ParticipantParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    agreement_country: tuple[AgreementCountry, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "AgreementCountry",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    required_certification_document_reference: tuple[
        RequiredCertificationDocumentReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "RequiredCertificationDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    digital_agreement_terms: DigitalAgreementTerms | None = field(
        default=None,
        metadata={
            "name": "DigitalAgreementTerms",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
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
class DigitalAgreement(DigitalAgreementType):
    """
    A document used to support business parties agreeing on a set of
    digital processes, terms and conditions to ensure interoperability.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:DigitalAgreement-2"
        )
