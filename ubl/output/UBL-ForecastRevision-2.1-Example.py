from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AddressLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import BuyerCustomerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import BuyersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import ForecastPeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import ForecastRevisionLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyTaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceiverParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SalesItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellerSupplierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxScheme
from ubl.models.common.ubl_common_basic_components_2_5 import AdjustmentReasonCode
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingName
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import CopyIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import CountrySubentity
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import ExemptionReason
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Line
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import Note
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import PurposeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationName
from ubl.models.common.ubl_common_basic_components_2_5 import RevisedForecastLineId
from ubl.models.common.ubl_common_basic_components_2_5 import RevisionStatusCode
from ubl.models.common.ubl_common_basic_components_2_5 import SequenceNumberId
from ubl.models.common.ubl_common_basic_components_2_5 import SourceForecastIssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import SourceForecastIssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TaxTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Telefax
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.maindoc.ubl_forecast_revision_2_5 import ForecastRevision
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = ForecastRevision(
    ublversion_id=UblversionId(
        value='2.1'
    ),
    profile_id=ProfileId(
        value='bpid:urn:oasis:names:draft:bpss:ubl-2-sbs-credit-notification-draft'
    ),
    id=Id(
        value='OFR_758494'
    ),
    copy_indicator=CopyIndicator(
        value=False
    ),
    uuid=Uuid(
        value='349ABBAE-DF9D-40B4-849F-94C5FF9D1AF4'
    ),
    issue_date=IssueDate(
        value=XmlDate(2002, 2, 10)
    ),
    issue_time=IssueTime(
        value=XmlTime(12, 0, 1, 0, 0)
    ),
    note=(
        Note(
            value='sample'
        ),
    ),
    sequence_number_id=SequenceNumberId(
        value='1'
    ),
    revision_status_code=RevisionStatusCode(
        value='NEW'
    ),
    purpose_code=PurposeCode(
        value='ORDER_FORECAST'
    ),
    forecast_period=ForecastPeriod(
        start_date=StartDate(
            value=XmlDate(2005, 2, 26)
        ),
        end_date=EndDate(
            value=XmlDate(2005, 12, 26)
        )
    ),
    sender_party=SenderParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='6903148000007'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Consortial'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Busy Street'
                ),
            ),
            building_name=BuildingName(
                value='Thereabouts'
            ),
            building_number=BuildingNumber(
                value='56A'
            ),
            city_name=(
                CityName(
                    value='Farthing'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='AA99 1BB'
                ),
            ),
            country_subentity=(
                CountrySubentity(
                    value='Heremouthshire'
                ),
            ),
            address_line=(
                AddressLine(
                    line=(
                        Line(
                            value='The Roundabout'
                        ),
                    )
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='GB'
                )
            )
        ),
        party_tax_scheme=(
            PartyTaxScheme(
                registration_name=RegistrationName(
                    value='Farthing Purchasing Consortium'
                ),
                company_id=CompanyId(
                    value='175 269 2355'
                ),
                exemption_reason=(
                    ExemptionReason(
                        value='N/A'
                    ),
                ),
                tax_scheme=TaxScheme(
                    id=Id(
                        value='VAT'
                    ),
                    tax_type_code=TaxTypeCode(
                        value='VAT'
                    )
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='Mrs Bouquet'
            ),
            telephone=Telephone(
                value='0158 1233714'
            ),
            telefax=Telefax(
                value='0158 1233856'
            ),
            electronic_mail=ElectronicMail(
                value='bouquet@fpconsortial.co.uk'
            )
        )
    ),
    receiver_party=ReceiverParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='2203148000007'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='IYT Corporation'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Avon Way'
                ),
            ),
            building_name=BuildingName(
                value='Thereabouts'
            ),
            building_number=BuildingNumber(
                value='56A'
            ),
            city_name=(
                CityName(
                    value='Bridgtow'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='ZZ99 1ZZ'
                ),
            ),
            country_subentity=(
                CountrySubentity(
                    value='Avon'
                ),
            ),
            address_line=(
                AddressLine(
                    line=(
                        Line(
                            value='3rd Floor, Room 5'
                        ),
                    )
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='GB'
                )
            )
        ),
        party_tax_scheme=(
            PartyTaxScheme(
                registration_name=RegistrationName(
                    value='Bridgtow District Council'
                ),
                company_id=CompanyId(
                    value='12356478'
                ),
                exemption_reason=(
                    ExemptionReason(
                        value='Local Authority'
                    ),
                ),
                tax_scheme=TaxScheme(
                    id=Id(
                        value='UK VAT'
                    ),
                    tax_type_code=TaxTypeCode(
                        value='VAT'
                    )
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='Mr Fred Churchill'
            ),
            telephone=Telephone(
                value='0127 2653214'
            ),
            telefax=Telefax(
                value='0127 2653215'
            ),
            electronic_mail=ElectronicMail(
                value='fred@iytcorporation.gov.uk'
            )
        )
    ),
    buyer_customer_party=BuyerCustomerParty(
        party=Party(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='0012345000359'
                    )
                ),
            )
        )
    ),
    seller_supplier_party=SellerSupplierParty(
        party=Party(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='0012345000058'
                    )
                ),
            )
        )
    ),
    forecast_revision_line=(
        ForecastRevisionLine(
            id=Id(
                value='FRL1'
            ),
            revised_forecast_line_id=RevisedForecastLineId(
                value='RFL1'
            ),
            source_forecast_issue_date=SourceForecastIssueDate(
                value=XmlDate(2005, 2, 17)
            ),
            source_forecast_issue_time=SourceForecastIssueTime(
                value=XmlTime(10, 0, 0, 0, 0)
            ),
            adjustment_reason_code=AdjustmentReasonCode(
                value='REVISED_PROMOTION'
            ),
            forecast_period=ForecastPeriod(
                start_date=StartDate(
                    value=XmlDate(2005, 2, 26)
                ),
                end_date=EndDate(
                    value=XmlDate(2005, 12, 26)
                )
            ),
            sales_item=SalesItem(
                quantity=Quantity(
                    value=Decimal(20),
                    unit_code='KGM'
                ),
                item=Item(
                    description=(
                        Description(
                            value='Acme beeswax'
                        ),
                    ),
                    name=(
                        Name(
                            value='beeswax'
                        ),
                    ),
                    buyers_item_identification=BuyersItemIdentification(
                        id=Id(
                            value='6578489'
                        )
                    ),
                    sellers_item_identification=SellersItemIdentification(
                        id=Id(
                            value='17589683'
                        )
                    )
                )
            )
        ),
    )
)
