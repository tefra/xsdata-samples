from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    Attachment,
    ParentDocumentLineReference,
    ReceiverParty,
    SenderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    DocumentType,
    DocumentTypeCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ParentDocumentId,
    ParentDocumentTypeCode,
    ParentDocumentVersionId,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:AttachedDocument-2"
)


@dataclass(frozen=True, kw_only=True)
class AttachedDocumentType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Attached Document. Details
    - Definition: (Deprecated) A wrapper that allows a document of any kind
      to be packaged with the UBL document that references it.
    - EndorsedCardinality: 0
    - EndorsedCardinalityRationale: Deprecated from UBL 2.5. Users are
      encouraged to use a specialized document envelope, such as the OASIS
      XHE (Exchange Header Envelope).
    - ObjectClass: Attached Document

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Attached Document
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Attached Document
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Attached Document
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Document Type Code. Code
        - Definition: A code signifying the type of document.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: Document Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    document_type
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Document Type. Text
        - Definition: Text specifying the type of document.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTerm: Document Type
        - RepresentationTerm: Text
        - DataType: Text. Type
    parent_document_id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Parent_ Document
          Identifier. Identifier
        - Definition: The Identifier of the parent document.
        - Cardinality: 1
        - ObjectClass: Attached Document
        - PropertyTermQualifier: Parent
        - PropertyTerm: Document Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    parent_document_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Parent_ Document Type
          Code. Code
        - Definition: A code signifying the type of parent document.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTermQualifier: Parent
        - PropertyTerm: Document Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    parent_document_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Attached Document. Parent Document_ Version.
          Identifier
        - Definition: Indicates the current version of the referred
          document.
        - Cardinality: 0..1
        - ObjectClass: Attached Document
        - PropertyTermQualifier: Parent Document
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Attached Document. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Attached Document
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Attached Document. Sender_ Party. Party
        - Definition: The Party who sends this Document.
        - Cardinality: 1
        - ObjectClass: Attached Document
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Attached Document. Receiver_ Party. Party
        - Definition: The Party who receives this Document.
        - Cardinality: 1
        - ObjectClass: Attached Document
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    attachment
        - ComponentType: ASBIE
        - DictionaryEntryName: Attached Document. Attachment
        - Definition: An attachment containing the document content.
        - Cardinality: 1
        - ObjectClass: Attached Document
        - PropertyTerm: Attachment
        - AssociatedObjectClass: Attachment
        - RepresentationTerm: Attachment
    parent_document_line_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Attached Document. Parent Document_ Line
          Reference. Line Reference
        - Definition: A reference to a line in the attached document.
        - Cardinality: 0..n
        - ObjectClass: Attached Document
        - PropertyTermQualifier: Parent Document
        - PropertyTerm: Line Reference
        - AssociatedObjectClass: Line Reference
        - RepresentationTerm: Line Reference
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
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    document_type_code: DocumentTypeCode | None = field(
        default=None,
        metadata={
            "name": "DocumentTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    document_type: DocumentType | None = field(
        default=None,
        metadata={
            "name": "DocumentType",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    parent_document_id: ParentDocumentId = field(
        metadata={
            "name": "ParentDocumentID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    parent_document_type_code: ParentDocumentTypeCode | None = field(
        default=None,
        metadata={
            "name": "ParentDocumentTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    parent_document_version_id: ParentDocumentVersionId | None = field(
        default=None,
        metadata={
            "name": "ParentDocumentVersionID",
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
    attachment: Attachment = field(
        metadata={
            "name": "Attachment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    parent_document_line_reference: tuple[ParentDocumentLineReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "ParentDocumentLineReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )


@dataclass(frozen=True, kw_only=True)
class AttachedDocument(AttachedDocumentType):
    """
    (Deprecated) A wrapper that allows a document of any kind to be
    packaged with the UBL document that references it.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:AttachedDocument-2"
        )
