from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    CertificateOfOriginApplication,
    EmbassyEndorsement,
    EndorserParty,
    ExporterParty,
    ImporterParty,
    InsuranceEndorsement,
    IssuerEndorsement,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CertificateOfOrigin-2"
)


@dataclass(frozen=True, kw_only=True)
class CertificateOfOriginType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Certificate Of Origin. Details
    - Definition: A document that describes the Certificate of Origin.
    - ObjectClass: Certificate Of Origin

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Certificate Of Origin. Version. Identifier
        - Definition: Identifies the version of this Certificate of Origin.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    exporter_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Exporter_ Party. Party
        - Definition: The Party who makes the export declaration, or on
          whose behalf the export declaration is made, and who is the owner
          of the goods or has similar right of disposal over them at the
          time when the declaration is accepted.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTermQualifier: Exporter
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Exporter (WCO ID 41 and 42)
    importer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Importer_ Party. Party
        - Definition: The Party who imports the goods, or on whose behalf
          the goods are being imported.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTermQualifier: Importer
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Importer (WCO ID 39 and 40)
    endorser_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Endorser Party
        - Definition: The Party providing the endorsement.
        - Cardinality: 0..n
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Endorser Party
        - AssociatedObjectClass: Endorser Party
        - RepresentationTerm: Endorser Party
    certificate_of_origin_application
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Certificate Of Origin
          Application
        - Definition: Details of the application for a Certificate of
          Origin.
        - Cardinality: 1
        - ObjectClass: Certificate Of Origin
        - PropertyTerm: Certificate Of Origin Application
        - AssociatedObjectClass: Certificate Of Origin Application
        - RepresentationTerm: Certificate Of Origin Application
    issuer_endorsement
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Issuer_ Endorsement.
          Endorsement
        - Definition: Issuer Endorsement details.
        - Cardinality: 1
        - ObjectClass: Certificate Of Origin
        - PropertyTermQualifier: Issuer
        - PropertyTerm: Endorsement
        - AssociatedObjectClass: Endorsement
        - RepresentationTerm: Endorsement
    embassy_endorsement
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Embassy_ Endorsement.
          Endorsement
        - Definition: Embassy Endorsement details.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTermQualifier: Embassy
        - PropertyTerm: Endorsement
        - AssociatedObjectClass: Endorsement
        - RepresentationTerm: Endorsement
    insurance_endorsement
        - ComponentType: ASBIE
        - DictionaryEntryName: Certificate Of Origin. Insurance_
          Endorsement. Endorsement
        - Definition: Insurance Endorsement details.
        - Cardinality: 0..1
        - ObjectClass: Certificate Of Origin
        - PropertyTermQualifier: Insurance
        - PropertyTerm: Endorsement
        - AssociatedObjectClass: Endorsement
        - RepresentationTerm: Endorsement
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
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    exporter_party: ExporterParty | None = field(
        default=None,
        metadata={
            "name": "ExporterParty",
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
    endorser_party: tuple[EndorserParty, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "EndorserParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    certificate_of_origin_application: CertificateOfOriginApplication = field(
        metadata={
            "name": "CertificateOfOriginApplication",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    issuer_endorsement: IssuerEndorsement = field(
        metadata={
            "name": "IssuerEndorsement",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    embassy_endorsement: EmbassyEndorsement | None = field(
        default=None,
        metadata={
            "name": "EmbassyEndorsement",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    insurance_endorsement: InsuranceEndorsement | None = field(
        default=None,
        metadata={
            "name": "InsuranceEndorsement",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class CertificateOfOrigin(CertificateOfOriginType):
    """
    A document that describes the Certificate of Origin.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CertificateOfOrigin-2"
