from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AddressLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import BuyerCustomerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import BuyersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExceptionNotificationLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExceptionObservationPeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import ForecastException
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyTaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceiverParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellerSupplierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import StandardItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import SupplyItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxScheme
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingName
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CollaborationPriorityCode
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import ComparedValueMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import CopyIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import CountrySubentity
from ubl.models.common.ubl_common_basic_components_2_5 import DataSourceCode
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import ExceptionStatusCode
from ubl.models.common.ubl_common_basic_components_2_5 import ExemptionReason
from ubl.models.common.ubl_common_basic_components_2_5 import ForecastPurposeCode
from ubl.models.common.ubl_common_basic_components_2_5 import ForecastTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Line
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import Note
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationName
from ubl.models.common.ubl_common_basic_components_2_5 import ResolutionCode
from ubl.models.common.ubl_common_basic_components_2_5 import SourceValueMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TaxTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Telefax
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.common.ubl_common_basic_components_2_5 import VarianceQuantity
from ubl.models.maindoc.ubl_exception_notification_2_5 import ExceptionNotification
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = ExceptionNotification(
    ublversion_id=UblversionId(
        value='2.1'
    ),
    profile_id=ProfileId(
        value='bpid:urn:oasis:names:draft:bpss:ubl-2-1-cpfr-exception-notification-draft'
    ),
    id=Id(
        value='EN758494'
    ),
    copy_indicator=CopyIndicator(
        value=False
    ),
    uuid=Uuid(
        value='349ABBAE-DF9D-40B4-849F-94C5FF9D1AF4'
    ),
    issue_date=IssueDate(
        value=XmlDate(2010, 4, 26)
    ),
    issue_time=IssueTime(
        value=XmlTime(12, 0, 1, 0, 0)
    ),
    note=(
        Note(
            value='sample'
        ),
    ),
    exception_observation_period=ExceptionObservationPeriod(
        start_date=StartDate(
            value=XmlDate(2010, 3, 26)
        ),
        end_date=EndDate(
            value=XmlDate(2010, 4, 26)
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
    exception_notification_line=(
        ExceptionNotificationLine(
            id=Id(
                value='exceptionNotificationLineID'
            ),
            exception_status_code=ExceptionStatusCode(
                value='NEW'
            ),
            collaboration_priority_code=CollaborationPriorityCode(
                value='HIGH'
            ),
            resolution_code=ResolutionCode(
                value='LOCAL_INTERPOLATED_VALUE'
            ),
            compared_value_measure=ComparedValueMeasure(
                value=Decimal(2),
                unit_code='KGM'
            ),
            source_value_measure=SourceValueMeasure(
                value=Decimal('2.1'),
                unit_code='KGM'
            ),
            variance_quantity=VarianceQuantity(
                value=Decimal(20),
                unit_code='KGM'
            ),
            exception_observation_period=ExceptionObservationPeriod(
                start_date=StartDate(
                    value=XmlDate(2010, 3, 26)
                ),
                end_date=EndDate(
                    value=XmlDate(2010, 4, 10)
                )
            ),
            forecast_exception=ForecastException(
                forecast_purpose_code=ForecastPurposeCode(
                    value='ORDER_FORECAST'
                ),
                forecast_type_code=ForecastTypeCode(
                    value='TOTAL'
                ),
                issue_date=IssueDate(
                    value=XmlDate(2010, 4, 17)
                ),
                issue_time=IssueTime(
                    value=XmlTime(10, 0, 0, 0, 0)
                ),
                data_source_code=DataSourceCode(
                    value='BUYER'
                )
            ),
            supply_item=SupplyItem(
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
                ),
                standard_item_identification=StandardItemIdentification(
                    id=Id(
                        value='00123450000584'
                    )
                )
            )
        ),
    )
)
