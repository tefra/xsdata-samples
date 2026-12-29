from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    AllowanceCharge,
    ApproverParty,
    BillingReference,
    BuyerCustomerParty,
    OrderReference,
    ProjectReference,
    ReportedPeriod,
    SellerSupplierParty,
    Signature,
    StatementMonetaryTotal,
    TaxTotal,
    WorkQuantityTotal,
    WorkReportLine,
)
from ..common.ubl_common_basic_components_2_5 import (
    AccountingCost,
    AccountingCostCode,
    CustomizationId,
    Id,
    IssueDate,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:WorkReport-2"


@dataclass(frozen=True, kw_only=True)
class WorkReportType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Work Report. Details
    - Definition: A document used to report work performed.
    - ObjectClass: Work Report

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Identifier
        - Definition: An identifier for this Work Report.
        - Cardinality: 1
        - ObjectClass: Work Report
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Version. Identifier
        - Definition: Identifies a version of this work report.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Issue Date. Date
        - Definition: The date on which this work report was issued.
        - Cardinality: 1
        - ObjectClass: Work Report
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Accounting Cost Code. Code
        - Definition: An accounting cost code applied to this Work Report.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Work Report. Accounting Cost. Text
        - Definition: An accounting cost centre or account to which this
          Work Report is charged.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    work_quantity_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Work Quantity Total
        - Definition: A total quantity of work reported in this Work Report.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTerm: Work Quantity Total
        - AssociatedObjectClass: Work Quantity Total
        - RepresentationTerm: Work Quantity Total
    reported_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Reported_ Period. Period
        - Definition: The period during which the reported work was
          performed.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTermQualifier: Reported
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    order_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Order Reference
        - Definition: A reference to the related Order.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Order Reference
        - AssociatedObjectClass: Order Reference
        - RepresentationTerm: Order Reference
    project_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Project Reference
        - Definition: A reference to the related project.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTerm: Project Reference
        - AssociatedObjectClass: Project Reference
        - RepresentationTerm: Project Reference
    billing_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Billing Reference
        - Definition: A reference to a related billing document.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTerm: Billing Reference
        - AssociatedObjectClass: Billing Reference
        - RepresentationTerm: Billing Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Additional_ Document Reference.
          Document Reference
        - Definition: A reference to an additional supporting document.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Seller_ Supplier Party. Supplier
          Party
        - Definition: The party providing the work.
        - Cardinality: 1
        - ObjectClass: Work Report
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Buyer_ Customer Party. Customer
          Party
        - Definition: The party receiving the work.
        - Cardinality: 1
        - ObjectClass: Work Report
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    approver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Approver_ Party. Party
        - Definition: The party approving this work report.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTermQualifier: Approver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    allowance_charge
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Allowance Charge
        - Definition: A discount or charge applied at the document level.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTerm: Allowance Charge
        - AssociatedObjectClass: Allowance Charge
        - RepresentationTerm: Allowance Charge
    tax_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Tax Total
        - Definition: A total amount of taxes of a particular kind
          applicable to this Work Report.
        - Cardinality: 0..n
        - ObjectClass: Work Report
        - PropertyTerm: Tax Total
        - AssociatedObjectClass: Tax Total
        - RepresentationTerm: Tax Total
    statement_monetary_total
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Statement_ Monetary Total.
          Monetary Total
        - Definition: The total amounts for this Work Report.
        - Cardinality: 0..1
        - ObjectClass: Work Report
        - PropertyTermQualifier: Statement
        - PropertyTerm: Monetary Total
        - AssociatedObjectClass: Monetary Total
        - RepresentationTerm: Monetary Total
    work_report_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Work Report. Work Report Line
        - Definition: A line describing reported work.
        - Cardinality: 1..n
        - ObjectClass: Work Report
        - PropertyTerm: Work Report Line
        - AssociatedObjectClass: Work Report Line
        - RepresentationTerm: Work Report Line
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
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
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
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    accounting_cost_code: AccountingCostCode | None = field(
        default=None,
        metadata={
            "name": "AccountingCostCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    accounting_cost: AccountingCost | None = field(
        default=None,
        metadata={
            "name": "AccountingCost",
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
    work_quantity_total: tuple[WorkQuantityTotal, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "WorkQuantityTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    reported_period: ReportedPeriod | None = field(
        default=None,
        metadata={
            "name": "ReportedPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    order_reference: OrderReference | None = field(
        default=None,
        metadata={
            "name": "OrderReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    project_reference: ProjectReference | None = field(
        default=None,
        metadata={
            "name": "ProjectReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    billing_reference: tuple[BillingReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BillingReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    additional_document_reference: tuple[AdditionalDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "AdditionalDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    seller_supplier_party: SellerSupplierParty = field(
        metadata={
            "name": "SellerSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    buyer_customer_party: BuyerCustomerParty = field(
        metadata={
            "name": "BuyerCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    approver_party: ApproverParty | None = field(
        default=None,
        metadata={
            "name": "ApproverParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    allowance_charge: tuple[AllowanceCharge, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "AllowanceCharge",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tax_total: tuple[TaxTotal, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TaxTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    statement_monetary_total: StatementMonetaryTotal | None = field(
        default=None,
        metadata={
            "name": "StatementMonetaryTotal",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    work_report_line: tuple[WorkReportLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "WorkReportLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class WorkReport(WorkReportType):
    """
    A document used to report work performed.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:WorkReport-2"
