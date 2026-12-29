from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ContractingParty,
    EconomicOperatorParty,
    ProcurementProject,
    ProcurementProjectLotReference,
    Signature,
    UnsubscribeToProcedureDocumentReference,
)
from ..common.ubl_common_basic_components_2_5 import (
    ContractFolderId,
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:UnsubscribeFromProcedureResponse-2"


@dataclass(frozen=True, kw_only=True)
class UnsubscribeFromProcedureResponseType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Unsubscribe From Procedure Response. Details
    - Definition: A document sent from a Contracting Party to the Economic
      Operator confirming that the latter has been unsubscribed from a
      tendering procedure.
    - ObjectClass: Unsubscribe From Procedure Response

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. UBL
          Version Identifier. Identifier
        - Definition: The earliest version of the UBL 2 schema for this
          document type that defines all of the elements that might be
          encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Contract
          Folder Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Issue
          Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Issue
          Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Note.
          Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    unsubscribe_to_procedure_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Unsubscribe To Procedure_ Document Reference. Document Reference
        - Definition: A reference to the unsubscribe to procedure document
          associated with this confirmation.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTermQualifier: Unsubscribe To Procedure
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    economic_operator_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response. Economic
          Operator Party
        - Definition: The Economic Operator receiving this unsubscribe to
          procedure confirmation.
        - Cardinality: 1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Economic Operator Party
        - AssociatedObjectClass: Economic Operator Party
        - RepresentationTerm: Economic Operator Party
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Contracting Party
        - Definition: The Contracting Party.
        - Cardinality: 1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    procurement_project
        - ComponentType: ASBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Procurement Project
        - Definition: An overall definition of this procurement project.
        - Cardinality: 0..1
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Procurement Project
        - AssociatedObjectClass: Procurement Project
        - RepresentationTerm: Procurement Project
    procurement_project_lot_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Unsubscribe From Procedure Response.
          Procurement Project Lot Reference
        - Definition: One of the procurement project lots into which this
          contract can be split.
        - Cardinality: 0..n
        - ObjectClass: Unsubscribe From Procedure Response
        - PropertyTerm: Procurement Project Lot Reference
        - AssociatedObjectClass: Procurement Project Lot Reference
        - RepresentationTerm: Procurement Project Lot Reference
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
    contract_folder_id: ContractFolderId | None = field(
        default=None,
        metadata={
            "name": "ContractFolderID",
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
    unsubscribe_to_procedure_document_reference: (
        UnsubscribeToProcedureDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "UnsubscribeToProcedureDocumentReference",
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
    economic_operator_party: EconomicOperatorParty = field(
        metadata={
            "name": "EconomicOperatorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    contracting_party: ContractingParty = field(
        metadata={
            "name": "ContractingParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    procurement_project: ProcurementProject | None = field(
        default=None,
        metadata={
            "name": "ProcurementProject",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    procurement_project_lot_reference: tuple[
        ProcurementProjectLotReference, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "ProcurementProjectLotReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class UnsubscribeFromProcedureResponse(UnsubscribeFromProcedureResponseType):
    """
    A document sent from a Contracting Party to the Economic Operator
    confirming that the latter has been unsubscribed from a tendering
    procedure.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:UnsubscribeFromProcedureResponse-2"
