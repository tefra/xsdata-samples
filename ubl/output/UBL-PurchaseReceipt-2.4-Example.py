from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AccountingSupplierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Address
from ubl.models.common.ubl_common_aggregate_components_2_5 import AllowanceCharge
from ubl.models.common.ubl_common_aggregate_components_2_5 import CashRegister
from ubl.models.common.ubl_common_aggregate_components_2_5 import CashierContact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import LegalMonetaryTotal
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyTaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import Payment
from ubl.models.common.ubl_common_aggregate_components_2_5 import PaymentMeans
from ubl.models.common.ubl_common_aggregate_components_2_5 import PointOfSaleContact
from ubl.models.common.ubl_common_aggregate_components_2_5 import PointOfSaleLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import Price
from ubl.models.common.ubl_common_aggregate_components_2_5 import PurchaseReceiptLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import PurchaseReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import SalesDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxCategory
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxSubtotal
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxTotal
from ubl.models.common.ubl_common_basic_components_2_5 import AllowanceChargeReason
from ubl.models.common.ubl_common_basic_components_2_5 import AllowanceTotalAmount
from ubl.models.common.ubl_common_basic_components_2_5 import Amount
from ubl.models.common.ubl_common_basic_components_2_5 import BaseQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CashChangeAmount
from ubl.models.common.ubl_common_basic_components_2_5 import ChargeIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import ChargeTotalAmount
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import Department
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentCurrencyCode
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentType
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import JobTitle
from ubl.models.common.ubl_common_basic_components_2_5 import LineExtensionAmount
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import Note
from ubl.models.common.ubl_common_basic_components_2_5 import PaidAmount
from ubl.models.common.ubl_common_basic_components_2_5 import PaidCashAmount
from ubl.models.common.ubl_common_basic_components_2_5 import PayableAmount
from ubl.models.common.ubl_common_basic_components_2_5 import PaymentId
from ubl.models.common.ubl_common_basic_components_2_5 import PaymentMeansCode
from ubl.models.common.ubl_common_basic_components_2_5 import PaymentMeansDescription
from ubl.models.common.ubl_common_basic_components_2_5 import Percent
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import PriceAmount
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import PurchaseDate
from ubl.models.common.ubl_common_basic_components_2_5 import PurchaseTime
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import SerialNumberId
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TaxAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxExclusiveAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxInclusiveAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxInclusiveLineExtensionAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxInclusivePriceAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TaxableAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TransactionDate
from ubl.models.common.ubl_common_basic_components_2_5 import TransactionTime
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.maindoc.ubl_purchase_receipt_2_5 import PurchaseReceipt
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = PurchaseReceipt(
    ublversion_id=UblversionId(
        value='2.4'
    ),
    customization_id=CustomizationId(
        value='Sample-0.9'
    ),
    profile_id=ProfileId(
        value='ShopReceipt-0.9'
    ),
    id=Id(
        value='001-00010123'
    ),
    issue_date=IssueDate(
        value=XmlDate(2023, 1, 27)
    ),
    issue_time=IssueTime(
        value=XmlTime(11, 10, 0, 0, 0)
    ),
    transaction_date=TransactionDate(
        value=XmlDate(2023, 1, 27)
    ),
    transaction_time=TransactionTime(
        value=XmlTime(11, 10, 0, 0, 0)
    ),
    purchase_date=PurchaseDate(
        value=XmlDate(2023, 1, 27)
    ),
    purchase_time=PurchaseTime(
        value=XmlTime(11, 10, 0, 0, 0)
    ),
    note=(
        Note(
            value='This is an example shop purchase receipt',
            language_id='en'
        ),
    ),
    document_currency_code=DocumentCurrencyCode(
        value='EUR'
    ),
    purchase_reference=(
        PurchaseReference(
            id=Id(
                value='321987'
            ),
            description=(
                Description(
                    value='Customer Loyalty Number'
                ),
            )
        ),
    ),
    sales_document_reference=SalesDocumentReference(
        id=Id(
            value='PROFORMA001'
        ),
        document_type=(
            DocumentType(
                value='Preliminary sales receipt'
            ),
        )
    ),
    accounting_supplier_party=AccountingSupplierParty(
        party=Party(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='123456789',
                        scheme_id='ZZZ'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Gadgets R Us, Inc.'
                    )
                ),
            ),
            postal_address=PostalAddress(
                street_name=(
                    StreetName(
                        value='High Street'
                    ),
                ),
                building_number=BuildingNumber(
                    value='1'
                ),
                city_name=(
                    CityName(
                        value='Copenhagen'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='1001'
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='DK'
                    )
                )
            ),
            party_tax_scheme=(
                PartyTaxScheme(
                    company_id=CompanyId(
                        value='DK12345',
                        scheme_id='DKVAT'
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='VAT',
                            scheme_id='UN/ECE 5153'
                        )
                    )
                ),
            )
        )
    ),
    cashier_contact=CashierContact(
        name=Name(
            value='John D. Salesman'
        ),
        department=Department(
            value='Gadgets'
        )
    ),
    cash_register=CashRegister(
        id=Id(
            value='7'
        ),
        serial_number_id=SerialNumberId(
            value='7f49b2b8-9e75-11ed-a8fc-0242ac120002'
        )
    ),
    point_of_sale_location=PointOfSaleLocation(
        id=Id(
            value='37'
        ),
        description=(
            Description(
                value='Shop number #37 at H.C. Andersens Boulevard, Copenhagen'
            ),
        ),
        name=Name(
            value='Shop 37'
        ),
        address=Address(
            street_name=(
                StreetName(
                    value='Hans Christian Andersens Boulevard'
                ),
            ),
            building_number=BuildingNumber(
                value='777'
            ),
            city_name=(
                CityName(
                    value='Copenhagen'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='1234'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DK'
                )
            )
        )
    ),
    point_of_sale_contact=PointOfSaleContact(
        name=Name(
            value='Jane D.'
        ),
        job_title=JobTitle(
            value='Store manager'
        ),
        electronic_mail=ElectronicMail(
            value='shop37@GadgetsR.us'
        )
    ),
    payment=(
        Payment(
            id=Id(
                value='1'
            ),
            paid_amount=PaidAmount(
                value=Decimal('25.00'),
                currency_id='EUR'
            ),
            paid_cash_amount=PaidCashAmount(
                value=Decimal('30.00'),
                currency_id='EUR'
            ),
            cash_change_amount=CashChangeAmount(
                value=Decimal('5.00'),
                currency_id='EUR'
            )
        ),
    ),
    payment_means=(
        PaymentMeans(
            payment_means_code=PaymentMeansCode(
                value='10',
                list_id='UN/ECE 4461'
            ),
            payment_means_description=(
                PaymentMeansDescription(
                    value='Cash'
                ),
            ),
            payment_id=(
                PaymentId(
                    value='1'
                ),
            )
        ),
    ),
    allowance_charge=(
        AllowanceCharge(
            charge_indicator=ChargeIndicator(
                value=True
            ),
            allowance_charge_reason=(
                AllowanceChargeReason(
                    value='Donation to the Red Cross'
                ),
            ),
            amount=Amount(
                value=Decimal('1.00'),
                currency_id='EUR'
            ),
            tax_inclusive_amount=TaxInclusiveAmount(
                value=Decimal('1.00'),
                currency_id='EUR'
            ),
            tax_category=(
                TaxCategory(
                    id=Id(
                        value='O',
                        scheme_id='UN/ECE 5305'
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='VAT',
                            scheme_id='UN/ECE 5153'
                        )
                    )
                ),
            )
        ),
        AllowanceCharge(
            charge_indicator=ChargeIndicator(
                value=False
            ),
            allowance_charge_reason=(
                AllowanceChargeReason(
                    value='Paid 10,000 loyalty points = €5'
                ),
            ),
            amount=Amount(
                value=Decimal('5.00'),
                currency_id='EUR'
            ),
            tax_inclusive_amount=TaxInclusiveAmount(
                value=Decimal('5.00'),
                currency_id='EUR'
            )
        ),
    ),
    tax_total=(
        TaxTotal(
            tax_amount=TaxAmount(
                value=Decimal('5.80'),
                currency_id='EUR'
            ),
            tax_subtotal=(
                TaxSubtotal(
                    taxable_amount=TaxableAmount(
                        value=Decimal('23.20'),
                        currency_id='EUR'
                    ),
                    tax_amount=TaxAmount(
                        value=Decimal('5.80'),
                        currency_id='EUR'
                    ),
                    tax_inclusive_amount=TaxInclusiveAmount(
                        value=Decimal('29.00'),
                        currency_id='EUR'
                    ),
                    tax_category=TaxCategory(
                        id=Id(
                            value='S',
                            scheme_id='UN/ECE 5305'
                        ),
                        percent=Percent(
                            value=Decimal(25)
                        ),
                        tax_scheme=TaxScheme(
                            id=Id(
                                value='VAT',
                                scheme_id='UN/ECE 5153'
                            )
                        )
                    )
                ),
                TaxSubtotal(
                    taxable_amount=TaxableAmount(
                        value=Decimal('1.00'),
                        currency_id='EUR'
                    ),
                    tax_amount=TaxAmount(
                        value=Decimal('0.00'),
                        currency_id='EUR'
                    ),
                    tax_inclusive_amount=TaxInclusiveAmount(
                        value=Decimal('1.00'),
                        currency_id='EUR'
                    ),
                    tax_category=TaxCategory(
                        id=Id(
                            value='O',
                            scheme_id='UN/ECE 5305'
                        ),
                        tax_scheme=TaxScheme(
                            id=Id(
                                value='VAT',
                                scheme_id='UN/ECE 5153'
                            )
                        )
                    )
                ),
            )
        ),
    ),
    legal_monetary_total=LegalMonetaryTotal(
        line_extension_amount=LineExtensionAmount(
            value=Decimal('23.20'),
            currency_id='EUR'
        ),
        tax_exclusive_amount=TaxExclusiveAmount(
            value=Decimal('23.20'),
            currency_id='EUR'
        ),
        tax_inclusive_amount=TaxInclusiveAmount(
            value=Decimal('29.00'),
            currency_id='EUR'
        ),
        allowance_total_amount=AllowanceTotalAmount(
            value=Decimal('5.00'),
            currency_id='EUR'
        ),
        charge_total_amount=ChargeTotalAmount(
            value=Decimal('1.00'),
            currency_id='EUR'
        ),
        payable_amount=PayableAmount(
            value=Decimal('25.00'),
            currency_id='EUR'
        )
    ),
    purchase_receipt_line=(
        PurchaseReceiptLine(
            id=Id(
                value='1'
            ),
            quantity=Quantity(
                value=Decimal(1)
            ),
            line_extension_amount=LineExtensionAmount(
                value=Decimal('16.00'),
                currency_id='EUR'
            ),
            tax_inclusive_line_extension_amount=TaxInclusiveLineExtensionAmount(
                value=Decimal('20.00'),
                currency_id='EUR'
            ),
            tax_total=(
                TaxTotal(
                    tax_amount=TaxAmount(
                        value=Decimal('4.00'),
                        currency_id='EUR'
                    ),
                    tax_subtotal=(
                        TaxSubtotal(
                            taxable_amount=TaxableAmount(
                                value=Decimal('16.00'),
                                currency_id='EUR'
                            ),
                            tax_amount=TaxAmount(
                                value=Decimal('4.00'),
                                currency_id='EUR'
                            ),
                            tax_inclusive_amount=TaxInclusiveAmount(
                                value=Decimal('20.00'),
                                currency_id='EUR'
                            ),
                            tax_category=TaxCategory(
                                id=Id(
                                    value='S',
                                    scheme_id='UN/ECE 5305'
                                ),
                                percent=Percent(
                                    value=Decimal(25)
                                ),
                                tax_scheme=TaxScheme(
                                    id=Id(
                                        value='VAT',
                                        scheme_id='UN/ECE 5153'
                                    )
                                )
                            )
                        ),
                    )
                ),
            ),
            item=Item(
                name=(
                    Name(
                        value='Philosophical lamp'
                    ),
                ),
                sellers_item_identification=SellersItemIdentification(
                    id=Id(
                        value='PL001'
                    )
                )
            ),
            price=Price(
                price_amount=PriceAmount(
                    value=Decimal('16.00'),
                    currency_id='EUR'
                ),
                tax_inclusive_price_amount=TaxInclusivePriceAmount(
                    value=Decimal('20.00'),
                    currency_id='EUR'
                ),
                base_quantity=BaseQuantity(
                    value=Decimal(1)
                )
            )
        ),
        PurchaseReceiptLine(
            id=Id(
                value='2'
            ),
            quantity=Quantity(
                value=Decimal(1)
            ),
            line_extension_amount=LineExtensionAmount(
                value=Decimal('7.20'),
                currency_id='EUR'
            ),
            tax_inclusive_line_extension_amount=TaxInclusiveLineExtensionAmount(
                value=Decimal('9.00'),
                currency_id='EUR'
            ),
            allowance_charge=(
                AllowanceCharge(
                    charge_indicator=ChargeIndicator(
                        value=False
                    ),
                    allowance_charge_reason=(
                        AllowanceChargeReason(
                            value='Discount'
                        ),
                    ),
                    amount=Amount(
                        value=Decimal('4.80'),
                        currency_id='EUR'
                    ),
                    tax_inclusive_amount=TaxInclusiveAmount(
                        value=Decimal('6.00'),
                        currency_id='EUR'
                    )
                ),
            ),
            tax_total=(
                TaxTotal(
                    tax_amount=TaxAmount(
                        value=Decimal('1.80'),
                        currency_id='EUR'
                    ),
                    tax_subtotal=(
                        TaxSubtotal(
                            taxable_amount=TaxableAmount(
                                value=Decimal('7.20'),
                                currency_id='EUR'
                            ),
                            tax_amount=TaxAmount(
                                value=Decimal('1.80'),
                                currency_id='EUR'
                            ),
                            tax_inclusive_amount=TaxInclusiveAmount(
                                value=Decimal('9.00'),
                                currency_id='EUR'
                            ),
                            tax_category=TaxCategory(
                                id=Id(
                                    value='S',
                                    scheme_id='UN/ECE 5305'
                                ),
                                percent=Percent(
                                    value=Decimal(25)
                                ),
                                tax_scheme=TaxScheme(
                                    id=Id(
                                        value='VAT',
                                        scheme_id='UN/ECE 5153'
                                    )
                                )
                            )
                        ),
                    )
                ),
            ),
            item=Item(
                name=(
                    Name(
                        value='Magic cloak'
                    ),
                ),
                sellers_item_identification=SellersItemIdentification(
                    id=Id(
                        value='MC002'
                    )
                )
            ),
            price=Price(
                price_amount=PriceAmount(
                    value=Decimal('12.00'),
                    currency_id='EUR'
                ),
                tax_inclusive_price_amount=TaxInclusivePriceAmount(
                    value=Decimal('15.00'),
                    currency_id='EUR'
                ),
                base_quantity=BaseQuantity(
                    value=Decimal(1)
                )
            )
        ),
    )
)
