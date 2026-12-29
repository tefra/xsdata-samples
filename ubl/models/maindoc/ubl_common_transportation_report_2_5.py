from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AuthorityParty,
    DocumentReference,
    ReceiverParty,
    ReporterParty,
    ReportingLocation,
    SenderParty,
    Shipment,
    Signature,
    TransportMeans,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Description,
    DocumentStatusCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    ReportType,
    ReportTypeCode,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CommonTransportationReport-2"
)


@dataclass(frozen=True, kw_only=True)
class CommonTransportationReportType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Common Transportation Report. Details
    - Definition: A common document used for reporting transport related
      issues to authorities or regulators.
    - ObjectClass: Common Transportation Report
    - Examples: Single window documents, border crossing reports.

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Identifier
        - Definition: An identifier for this document.
        - Cardinality: 1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    document_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Document Status
          Code. Code
        - Definition: A code signifying the status of this Common
          Transportation Report with respect to its original state.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Document Status Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    report_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Report Type
          Code. Code
        - Definition: A code signifying the type of report being provided
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Report Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    report_type
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Report Type.
          Text
        - Definition: A text that identifies the type of report to business
          users.
        - Cardinality: 0..n
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Report Type
        - RepresentationTerm: Text
        - DataType: Text. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Description.
          Text
        - Definition: Textual description of this document instance.
        - Cardinality: 0..n
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Common Transportation Report. Version.
          Identifier
        - Definition: Identifies a version of a common transportation report
          in order to distinguish updates.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    reporter_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Reporter_
          Party. Party
        - Definition: The Party who provides this Common Transportation
          Report.
        - Cardinality: 1
        - ObjectClass: Common Transportation Report
        - PropertyTermQualifier: Reporter
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    authority_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Authority_
          Party. Party
        - Definition: The Party who receives the Common Transportation
          Report. This Party is normally an Authority or regulator.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTermQualifier: Authority
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - Examples: Harbour, Customs authorites, Department of Transport
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Sender_ Party.
          Party
        - Definition: The Party who sends this Report.
        - Cardinality: 1
        - ObjectClass: Common Transportation Report
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Receiver_
          Party. Party
        - Definition: The Party who receives this Report.
        - Cardinality: 1
        - ObjectClass: Common Transportation Report
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    reporting_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Reporting_
          Location. Location
        - Definition: A location to which this common transportation report
          applies.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTermQualifier: Reporting
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Shipment
        - Definition: A shipment to which this common transportation report
          applies.
        - Cardinality: 0..1
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    transport_means
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Transport Means
        - Definition: A means of transport used in relation to this common
          transportation report.
        - Cardinality: 0..n
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Transport Means
        - AssociatedObjectClass: Transport Means
        - RepresentationTerm: Transport Means
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Document
          Reference
        - Definition: A reference to a document relevant for or associated
          with this common transportation report.
        - Cardinality: 0..n
        - ObjectClass: Common Transportation Report
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Common Transportation Report. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Common Transportation Report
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
    document_status_code: DocumentStatusCode | None = field(
        default=None,
        metadata={
            "name": "DocumentStatusCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    report_type_code: ReportTypeCode | None = field(
        default=None,
        metadata={
            "name": "ReportTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    report_type: tuple[ReportType, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReportType",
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
    reporter_party: ReporterParty = field(
        metadata={
            "name": "ReporterParty",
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
    reporting_location: ReportingLocation | None = field(
        default=None,
        metadata={
            "name": "ReportingLocation",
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
    transport_means: tuple[TransportMeans, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportMeans",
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
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class CommonTransportationReport(CommonTransportationReportType):
    """
    A common document used for reporting transport related issues to
    authorities or regulators.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonTransportationReport-2"
