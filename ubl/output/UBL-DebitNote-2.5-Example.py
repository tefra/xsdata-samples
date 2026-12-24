from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AccountingCustomerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import AccountingSupplierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import AllowanceCharge
from ubl.models.common.ubl_common_aggregate_components_2_5 import BillingReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import DebitNoteLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import InvoiceDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import LegalMonetaryTotal
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyTaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import Price
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxCategory
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxSubtotal
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxTotal
from ubl.models.common.ubl_common_basic_components_2_5 import AllowanceChargeReason
from ubl.models.common.ubl_common_basic_components_2_5 import AllowanceTotalAmount
from ubl.models.common.ubl_common_basic_components_2_5 import Amount
from ubl.models.common.ubl_common_basic_components_2_5 import ChargeIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import ChargeTotalAmount
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import DebitedQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentCurrencyCode
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import LineExtensionAmount
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import PayableAmount
from ubl.models.common.ubl_common_basic_components_2_5 import Percent
from ubl.models.common.ubl_common_basic_components_2_5 import PriceAmount
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import TaxAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxExclusiveAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxInclusiveAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxableAmount
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.maindoc.ubl_debit_note_2_5 import DebitNote
from xsdata.models.datatype import XmlDate


obj = DebitNote(
    ublversion_id=UblversionId(
        value='2.5'
    ),
    customization_id=CustomizationId(
        value='urn:oasis:names:specification:ubl:default'
    ),
    profile_id=ProfileId(
        value='ExampleProfile'
    ),
    id=Id(
        value='DN0001'
    ),
    issue_date=IssueDate(
        value=XmlDate(2025, 7, 24)
    ),
    document_currency_code=DocumentCurrencyCode(
        value='EUR'
    ),
    billing_reference=(
        BillingReference(
            invoice_document_reference=InvoiceDocumentReference(
                id=Id(
                    value='INV000123'
                ),
                issue_date=IssueDate(
                    value=XmlDate(2025, 7, 1)
                )
            )
        ),
    ),
    accounting_supplier_party=AccountingSupplierParty(
        party=Party(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='Supp123',
                        scheme_id='ZZZ'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Example Supplies Ltd.'
                    )
                ),
            ),
            party_tax_scheme=(
                PartyTaxScheme(
                    company_id=CompanyId(
                        value='DK123456789'
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='VAT'
                        )
                    )
                ),
            )
        )
    ),
    accounting_customer_party=AccountingCustomerParty(
        party=Party(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='345KS5324',
                        scheme_id='ZZZ'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='ACME Corporation'
                    )
                ),
            ),
            party_tax_scheme=(
                PartyTaxScheme(
                    company_id=CompanyId(
                        value='BE987654321'
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='VAT'
                        )
                    )
                ),
            )
        )
    ),
    allowance_charge=(
        AllowanceCharge(
            charge_indicator=ChargeIndicator(
                value=False
            ),
            allowance_charge_reason=(
                AllowanceChargeReason(
                    value='Remove previously granted discount'
                ),
            ),
            amount=Amount(
                value=Decimal('5.00'),
                currency_id='EUR'
            ),
            tax_category=(
                TaxCategory(
                    id=Id(
                        value='S'
                    ),
                    percent=Percent(
                        value=Decimal('21.00')
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='VAT'
                        )
                    )
                ),
            )
        ),
        AllowanceCharge(
            charge_indicator=ChargeIndicator(
                value=True
            ),
            allowance_charge_reason=(
                AllowanceChargeReason(
                    value='Handling fee'
                ),
            ),
            amount=Amount(
                value=Decimal('10.00'),
                currency_id='EUR'
            ),
            tax_category=(
                TaxCategory(
                    id=Id(
                        value='S'
                    ),
                    percent=Percent(
                        value=Decimal('21.00')
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='VAT'
                        )
                    )
                ),
            )
        ),
    ),
    tax_total=(
        TaxTotal(
            tax_amount=TaxAmount(
                value=Decimal('42.55'),
                currency_id='EUR'
            ),
            tax_subtotal=(
                TaxSubtotal(
                    taxable_amount=TaxableAmount(
                        value=Decimal('202.50'),
                        currency_id='EUR'
                    ),
                    tax_amount=TaxAmount(
                        value=Decimal('42.55'),
                        currency_id='EUR'
                    ),
                    tax_category=TaxCategory(
                        percent=Percent(
                            value=Decimal('21.00')
                        ),
                        tax_scheme=TaxScheme(
                            id=Id(
                                value='VAT'
                            )
                        )
                    )
                ),
            )
        ),
    ),
    legal_monetary_total=LegalMonetaryTotal(
        line_extension_amount=LineExtensionAmount(
            value=Decimal('200.00'),
            currency_id='EUR'
        ),
        tax_exclusive_amount=TaxExclusiveAmount(
            value=Decimal('205.00'),
            currency_id='EUR'
        ),
        tax_inclusive_amount=TaxInclusiveAmount(
            value=Decimal('247.55'),
            currency_id='EUR'
        ),
        allowance_total_amount=AllowanceTotalAmount(
            value=Decimal('5.00'),
            currency_id='EUR'
        ),
        charge_total_amount=ChargeTotalAmount(
            value=Decimal('10.00'),
            currency_id='EUR'
        ),
        payable_amount=PayableAmount(
            value=Decimal('247.55'),
            currency_id='EUR'
        )
    ),
    debit_note_line=(
        DebitNoteLine(
            id=Id(
                value='1'
            ),
            debited_quantity=DebitedQuantity(
                value=Decimal(1),
                unit_code='EA'
            ),
            line_extension_amount=LineExtensionAmount(
                value=Decimal('120.00'),
                currency_id='EUR'
            ),
            item=Item(
                name=(
                    Name(
                        value='High-grade Widget'
                    ),
                )
            ),
            price=Price(
                price_amount=PriceAmount(
                    value=Decimal('120.00'),
                    currency_id='EUR'
                )
            )
        ),
        DebitNoteLine(
            id=Id(
                value='2'
            ),
            debited_quantity=DebitedQuantity(
                value=Decimal(2),
                unit_code='EA'
            ),
            line_extension_amount=LineExtensionAmount(
                value=Decimal('80.00'),
                currency_id='EUR'
            ),
            item=Item(
                name=(
                    Name(
                        value='Auxiliary Tool'
                    ),
                )
            ),
            price=Price(
                price_amount=PriceAmount(
                    value=Decimal('40.00'),
                    currency_id='EUR'
                )
            )
        ),
    )
)
