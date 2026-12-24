from __future__ import annotations

from dataclasses import dataclass

from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    AmountType as BdndrUnqualifiedDataTypes11AmountType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    BinaryObjectType,
    IdentifierType,
    IndicatorType,
    NumericType,
    TimeType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    CodeType as BdndrUnqualifiedDataTypes11CodeType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    DateType as BdndrUnqualifiedDataTypes11DateType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    MeasureType as BdndrUnqualifiedDataTypes11MeasureType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    NameType as BdndrUnqualifiedDataTypes11NameType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    PercentType as BdndrUnqualifiedDataTypes11PercentType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    QuantityType as BdndrUnqualifiedDataTypes11QuantityType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    RateType as BdndrUnqualifiedDataTypes11RateType,
)
from ubl.models.common.bdndr_unqualified_data_types_1_1 import (
    TextType as BdndrUnqualifiedDataTypes11TextType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    AllowanceChargeReasonCodeType as UblQualifiedDataTypes25AllowanceChargeReasonCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    ChannelCodeType as UblQualifiedDataTypes25ChannelCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    ChipCodeType,
    CountryIdentificationCodeType,
    LanguageCodeType,
    OperatorCodeType,
    UnitOfMeasureCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    CurrencyCodeType as UblQualifiedDataTypes25CurrencyCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    DocumentStatusCodeType as UblQualifiedDataTypes25DocumentStatusCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    LatitudeDirectionCodeType as UblQualifiedDataTypes25LatitudeDirectionCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    LineStatusCodeType as UblQualifiedDataTypes25LineStatusCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    LongitudeDirectionCodeType as UblQualifiedDataTypes25LongitudeDirectionCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    PackagingTypeCodeType as UblQualifiedDataTypes25PackagingTypeCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    PaymentMeansCodeType as UblQualifiedDataTypes25PaymentMeansCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    ReceiptAdviceTypeCodeType as UblQualifiedDataTypes25ReceiptAdviceTypeCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    SubstitutionStatusCodeType as UblQualifiedDataTypes25SubstitutionStatusCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    TransportEquipmentTypeCodeType as UblQualifiedDataTypes25TransportEquipmentTypeCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    TransportModeCodeType as UblQualifiedDataTypes25TransportModeCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    WeekDayCodeType as UblQualifiedDataTypes25WeekDayCodeType,
)
from ubl.models.common.ubl_qualified_data_types_2_5 import (
    WeighingMethodCodeType as UblQualifiedDataTypes25WeighingMethodCodeType,
)

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"
)


@dataclass(frozen=True, kw_only=True)
class AcceptanceIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AcceptedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AcceptedVariantsDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AccessToolsUritype(IdentifierType):
    class Meta:
        name = "AccessToolsURIType"


@dataclass(frozen=True, kw_only=True)
class AccountFormatCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AccountIdtype(IdentifierType):
    class Meta:
        name = "AccountIDType"


@dataclass(frozen=True, kw_only=True)
class AccountTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AccountingCostCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AccountingCostType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActivityLevelMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActivityTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActivityTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualDeliveryDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualDeliveryTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualDespatchDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualDespatchTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualPickupDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualPickupTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ActualTemperatureReductionQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class AdValoremIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdditionalAccountIdtype(IdentifierType):
    class Meta:
        name = "AdditionalAccountIDType"


@dataclass(frozen=True, kw_only=True)
class AdditionalConditionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdditionalInformationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdditionalMattersDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdditionalStreetNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class AddressFormatCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AddressTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdjustmentReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdmissionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AdvertisementAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class AgencyIdtype(IdentifierType):
    class Meta:
        name = "AgencyIDType"


@dataclass(frozen=True, kw_only=True)
class AgencyNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class AgreementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AirFlowPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class AircraftIdtype(IdentifierType):
    class Meta:
        name = "AircraftIDType"


@dataclass(frozen=True, kw_only=True)
class AliasNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class AllocatedEnergyMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class AllowanceChargeReasonCodeType(
    UblQualifiedDataTypes25AllowanceChargeReasonCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class AllowanceChargeReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AllowanceTotalAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class AllowanceTotalTaxInclusiveAmountType(
    BdndrUnqualifiedDataTypes11AmountType
):
    pass


@dataclass(frozen=True, kw_only=True)
class AltitudeMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class AmountRateType(BdndrUnqualifiedDataTypes11RateType):
    pass


@dataclass(frozen=True, kw_only=True)
class AmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class AnimalFoodApprovedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AnimalFoodIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AnnotationContentType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AnnualAverageAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class AntennaLocusType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ApplicableCategoryCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ApplicableCategoryType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ApplicationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ApplicationStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ApprovalDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ApprovalStatusType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ArticleType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AtAnchorageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AttributeIdtype(IdentifierType):
    class Meta:
        name = "AttributeIDType"


@dataclass(frozen=True, kw_only=True)
class AuctionConstraintIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class AuctionUritype(IdentifierType):
    class Meta:
        name = "AuctionURIType"


@dataclass(frozen=True, kw_only=True)
class AuthorizationIdtype(IdentifierType):
    class Meta:
        name = "AuthorizationIDType"


@dataclass(frozen=True, kw_only=True)
class AvailabilityDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class AvailabilityStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AvailabilityTimePercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class AverageAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class AverageSubsequentContractAmountType(
    BdndrUnqualifiedDataTypes11AmountType
):
    pass


@dataclass(frozen=True, kw_only=True)
class AwardDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class AwardIdtype(IdentifierType):
    class Meta:
        name = "AwardIDType"


@dataclass(frozen=True, kw_only=True)
class AwardTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AwardingCriterionDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class AwardingCriterionIdtype(IdentifierType):
    class Meta:
        name = "AwardingCriterionIDType"


@dataclass(frozen=True, kw_only=True)
class AwardingCriterionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class AwardingMethodTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class BackOrderAllowedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class BackorderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class BackorderReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class BalanceAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class BalanceBroughtForwardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class BarcodeSymbologyIdtype(IdentifierType):
    class Meta:
        name = "BarcodeSymbologyIDType"


@dataclass(frozen=True, kw_only=True)
class BaseAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class BaseQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class BaseUnitMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class BasedOnConsensusIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class BasicConsumedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class BatchQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class BestBeforeDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class BindingOnBuyerIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class BirthDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class BirthplaceNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class BlockNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class BlockchainIdtype(IdentifierType):
    class Meta:
        name = "BlockchainIDType"


@dataclass(frozen=True, kw_only=True)
class BrandNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class BriefDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class BrokerAssignedIdtype(IdentifierType):
    class Meta:
        name = "BrokerAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class BudgetYearNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class BuildingNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class BuildingNumberType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class BulkCargoIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class BuriedAtSeaIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class BusinessClassificationEvidenceIdtype(IdentifierType):
    class Meta:
        name = "BusinessClassificationEvidenceIDType"


@dataclass(frozen=True, kw_only=True)
class BusinessIdentityEvidenceIdtype(IdentifierType):
    class Meta:
        name = "BusinessIdentityEvidenceIDType"


@dataclass(frozen=True, kw_only=True)
class BuyerEventIdtype(IdentifierType):
    class Meta:
        name = "BuyerEventIDType"


@dataclass(frozen=True, kw_only=True)
class BuyerProfileUritype(IdentifierType):
    class Meta:
        name = "BuyerProfileURIType"


@dataclass(frozen=True, kw_only=True)
class BuyerReferenceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class BuyerReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class Cv2Idtype(IdentifierType):
    class Meta:
        name = "CV2IDType"


@dataclass(frozen=True, kw_only=True)
class CabotageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class CalculationExpressionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CalculationExpressionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CalculationMethodCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CalculationRateType(BdndrUnqualifiedDataTypes11RateType):
    pass


@dataclass(frozen=True, kw_only=True)
class CalculationSequenceNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class CallBaseAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CallDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class CallExtensionAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CallTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CancellationNoteType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CandidateReductionConstraintIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class CandidateStatementType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CanonicalizationMethodType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CapabilityTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CardChipCodeType(ChipCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CardTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CargoAndBallastTankConditionDescriptionType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class CargoTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CarrierAssignedIdtype(IdentifierType):
    class Meta:
        name = "CarrierAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class CarrierServiceInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CashChangeAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CatalogueIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class CategoryNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class CertificateReferenceIdtype(IdentifierType):
    class Meta:
        name = "CertificateReferenceIDType"


@dataclass(frozen=True, kw_only=True)
class CertificateTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CertificateTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CertificateUritype(IdentifierType):
    class Meta:
        name = "CertificateURIType"


@dataclass(frozen=True, kw_only=True)
class CertificationLevelDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChangeConditionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChannelCodeType(UblQualifiedDataTypes25ChannelCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChannelType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CharacterSetCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CharacteristicsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChargeBearerCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChargeIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChargeTotalAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChargeTotalTaxInclusiveAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChargeableQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChargeableWeightMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChildConsignmentQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ChipApplicationIdtype(IdentifierType):
    class Meta:
        name = "ChipApplicationIDType"


@dataclass(frozen=True, kw_only=True)
class CircularityTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CityNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class CitySubdivisionNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class CodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CodeValueType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CollaborationPriorityCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CommentType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CommodityCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CompanyIdtype(IdentifierType):
    class Meta:
        name = "CompanyIDType"


@dataclass(frozen=True, kw_only=True)
class CompanyLegalFormCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CompanyLegalFormType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CompanyLiquidationStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ComparedValueMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ComparisonDataCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ComparisonDataSourceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ComparisonForecastIssueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ComparisonForecastIssueTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CompletionIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class CompletionPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConditionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConditionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConditionsDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConditionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConfidentialityLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsigneeAssignedIdtype(IdentifierType):
    class Meta:
        name = "ConsigneeAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class ConsignmentQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsignorAssignedIdtype(IdentifierType):
    class Meta:
        name = "ConsignorAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class ConsolidatableIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsolidatedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConstitutionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumerIncentiveTacticTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumerUnitQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumersEnergyLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumersEnergyLevelType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionEnergyQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionIdtype(IdentifierType):
    class Meta:
        name = "ConsumptionIDType"


@dataclass(frozen=True, kw_only=True)
class ConsumptionLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionLevelType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionReportIdtype(IdentifierType):
    class Meta:
        name = "ConsumptionReportIDType"


@dataclass(frozen=True, kw_only=True)
class ConsumptionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ConsumptionWaterQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContainerizedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContentType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContentUnitQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContractFolderIdtype(IdentifierType):
    class Meta:
        name = "ContractFolderIDType"


@dataclass(frozen=True, kw_only=True)
class ContractNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContractSubdivisionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContractTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContractTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContractedCarrierAssignedIdtype(IdentifierType):
    class Meta:
        name = "ContractedCarrierAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class ContractingSystemCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ContractingSystemTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CoordinateSystemCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CopyIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class CopyQualityTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CorporateRegistrationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CorporateStockAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CorrectionAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CorrectionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CorrectionTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CorrectionUnitAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CountrySubentityCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CountrySubentityType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CourseOverGroundDirectionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CreditLineAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class CreditNoteTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CreditedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class CrewQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class CriterionDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CriterionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CurrentChargeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CurrentChargeTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CurrentOperatingSecurityLevelCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class CustomerAssignedAccountIdtype(IdentifierType):
    class Meta:
        name = "CustomerAssignedAccountIDType"


@dataclass(frozen=True, kw_only=True)
class CustomerReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class CustomizationIdtype(IdentifierType):
    class Meta:
        name = "CustomizationIDType"


@dataclass(frozen=True, kw_only=True)
class CustomsClearanceServiceInstructionsType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class CustomsImportClassifiedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class CustomsProcedureCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CustomsStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class CustomsTariffQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class DamageRemarksType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DangerousGoodsApprovedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class DataSendingCapabilityType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DataSourceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class DebitLineAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class DebitNoteTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DebitedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeclarationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeclaredCarriageValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeclaredCustomsValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeclaredForCarriageValueAmountType(
    BdndrUnqualifiedDataTypes11AmountType
):
    pass


@dataclass(frozen=True, kw_only=True)
class DeclaredStatisticsValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeductibleAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class DefaultLanguageCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeliveredQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeliveryAcceptanceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DeliveryInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DemurrageInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DepartmentType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DescriptionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DespatchAdviceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DiedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class DifferenceTemperatureReductionQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class DirectionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DisplayTacticTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DispositionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DistributionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DistributionTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DistrictType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentHashType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentIdtype(IdentifierType):
    class Meta:
        name = "DocumentIDType"


@dataclass(frozen=True, kw_only=True)
class DocumentStatusCodeType(UblQualifiedDataTypes25DocumentStatusCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentStatusReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentStatusReasonDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class DocumentationFeeAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class DueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class DurationMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class DutyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class DutyType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class EarliestPickupDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class EarliestPickupTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EconomicOperatorGroupNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class EconomicOperatorRegistryUritype(IdentifierType):
    class Meta:
        name = "EconomicOperatorRegistryURIType"


@dataclass(frozen=True, kw_only=True)
class EffectDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class EffectiveDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class EffectiveTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ElectronicAddressIdtype(IdentifierType):
    class Meta:
        name = "ElectronicAddressIDType"


@dataclass(frozen=True, kw_only=True)
class ElectronicCatalogueUsageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ElectronicDeviceDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ElectronicInvoiceAcceptedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ElectronicMailType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ElectronicOrderUsageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ElectronicPaymentUsageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class EmbeddedDocumentBinaryObjectType(BinaryObjectType):
    pass


@dataclass(frozen=True, kw_only=True)
class EmbeddedDocumentType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class EmergencyProceduresCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EmissionFactorSourceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class EmissionStandardReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class EmployeeQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class EncodingCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EndDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class EndTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EndpointIdtype(IdentifierType):
    class Meta:
        name = "EndpointIDType"


@dataclass(frozen=True, kw_only=True)
class EndpointUritype(IdentifierType):
    class Meta:
        name = "EndpointURIType"


@dataclass(frozen=True, kw_only=True)
class EnergySourceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EntitySizeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EnvelopeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EnvironmentalEmissionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedConsumedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedDeliveryDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedDeliveryTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedDespatchDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedDespatchTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedGeneratedUntilNextPortMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedMaximumValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedOverallContractAmountType(
    BdndrUnqualifiedDataTypes11AmountType
):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedOverallContractQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedOverallFrameworkContractsAmountType(
    BdndrUnqualifiedDataTypes11AmountType
):
    pass


@dataclass(frozen=True, kw_only=True)
class EstimatedTimingFurtherPublicationType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class EvacuatedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class EvaluationCriterionTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EvaluationMethodTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class EvidenceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExceptionResolutionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExceptionStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExcessAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExchangeMarketIdtype(IdentifierType):
    class Meta:
        name = "ExchangeMarketIDType"


@dataclass(frozen=True, kw_only=True)
class ExchangeMethodCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExchangeNetworkIdtype(IdentifierType):
    class Meta:
        name = "ExchangeNetworkIDType"


@dataclass(frozen=True, kw_only=True)
class ExchangedPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExclusionReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExecutionRequirementCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExemptionReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExemptionReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedAnchorageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedIdtype(IdentifierType):
    class Meta:
        name = "ExpectedIDType"


@dataclass(frozen=True, kw_only=True)
class ExpectedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedOperatorQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpectedUritype(IdentifierType):
    class Meta:
        name = "ExpectedURIType"


@dataclass(frozen=True, kw_only=True)
class ExpectedValueNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpenseCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpiryDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpiryTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExportReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExportReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExportTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpressionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExpressionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ExtendedIdtype(IdentifierType):
    class Meta:
        name = "ExtendedIDType"


@dataclass(frozen=True, kw_only=True)
class ExtensionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class FaceValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class FamilyNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class FeatureTacticTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FeeAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class FeeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class FeeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FileNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class FinalReexportationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class FinancingInstrumentCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FirstNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class FirstShipmentAvailabilityDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class FirstShipmentAvailibilityDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class FissileCriticalitySafetyIndexNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class FloorType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class FollowupContractIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ForecastPurposeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ForecastTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FormatCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FormatIdtype(IdentifierType):
    class Meta:
        name = "FormatIDType"


@dataclass(frozen=True, kw_only=True)
class ForwarderServiceInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class FreeOfChargeIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class FreeOnBoardValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class FreightForwarderAssignedIdtype(IdentifierType):
    class Meta:
        name = "FreightForwarderAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class FreightRateClassCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FrequencyType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class FridayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class FrozenDocumentIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class FrozenPeriodDaysNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class FuelConsumptionMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class FuelTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FuelTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class FulfilmentIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class FulfilmentIndicatorTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FullnessIndicationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FullyPaidSharesIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class FumigatedCargoTransportIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class FunctionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FundingProgramCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class FundingProgramType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class GasPressureQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class GateIdtype(IdentifierType):
    class Meta:
        name = "GateIDType"


@dataclass(frozen=True, kw_only=True)
class GenderCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class GeneralCargoIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class GivenTreatmentDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class GoodsItemPassportCounterfoilIdtype(IdentifierType):
    class Meta:
        name = "GoodsItemPassportCounterfoilIDType"


@dataclass(frozen=True, kw_only=True)
class GoodsItemPassportIdtype(IdentifierType):
    class Meta:
        name = "GoodsItemPassportIDType"


@dataclass(frozen=True, kw_only=True)
class GovernmentAgreementConstraintIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class GrossMassMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class GrossTonnageMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class GrossVolumeMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class GrossWeightMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class GroupTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class GroupTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class GroupingLotsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class GuaranteeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class GuaranteedDespatchDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class GuaranteedDespatchTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class HandlingCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class HandlingInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class HashAlgorithmMethodType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class HaulageInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class HazardClassIdtype(IdentifierType):
    class Meta:
        name = "HazardClassIDType"


@dataclass(frozen=True, kw_only=True)
class HazardousCategoryCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class HazardousRegulationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class HazardousRiskIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class HazardousTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class HeatingTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class HeatingTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class HigherTenderAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class HolderNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class HumanFoodApprovedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class HumanFoodIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class HumidityPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class Idtype(IdentifierType):
    class Meta:
        name = "IDType"


@dataclass(frozen=True, kw_only=True)
class ImoguidelinesOnBoardIndicatorType(IndicatorType):
    class Meta:
        name = "IMOGuidelinesOnBoardIndicatorType"


@dataclass(frozen=True, kw_only=True)
class InfshipClassCodeType(BdndrUnqualifiedDataTypes11CodeType):
    class Meta:
        name = "INFShipClassCodeType"


@dataclass(frozen=True, kw_only=True)
class IsscabsenceReasonType(BdndrUnqualifiedDataTypes11TextType):
    class Meta:
        name = "ISSCAbsenceReasonType"


@dataclass(frozen=True, kw_only=True)
class IsscexpiryDateType(BdndrUnqualifiedDataTypes11DateType):
    class Meta:
        name = "ISSCExpiryDateType"


@dataclass(frozen=True, kw_only=True)
class IdentificationCodeType(CountryIdentificationCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class IdentificationIdtype(IdentifierType):
    class Meta:
        name = "IdentificationIDType"


@dataclass(frozen=True, kw_only=True)
class ImmobilizationCertificateIdtype(IdentifierType):
    class Meta:
        name = "ImmobilizationCertificateIDType"


@dataclass(frozen=True, kw_only=True)
class ImpactCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ImportanceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class IndicationIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class IndustryClassificationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class InfectiousDiseaseCaseOnBoardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class InformationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class InformationUritype(IdentifierType):
    class Meta:
        name = "InformationURIType"


@dataclass(frozen=True, kw_only=True)
class InhalationToxicityZoneCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class InhouseMailType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class InitiatingPartyIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class InspectionMethodCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class InstallmentDueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class InstructionIdtype(IdentifierType):
    class Meta:
        name = "InstructionIDType"


@dataclass(frozen=True, kw_only=True)
class InstructionNoteType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class InstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class InsurancePremiumAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class InsuranceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class InsuranceTypeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class InsuranceValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class InsuredValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class InterestRatePercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class InventoryValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class InvoiceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class InvoicedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class InvoicingPartyReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class IssueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class IssueNumberIdtype(IdentifierType):
    class Meta:
        name = "IssueNumberIDType"


@dataclass(frozen=True, kw_only=True)
class IssueTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class IssuerIdtype(IdentifierType):
    class Meta:
        name = "IssuerIDType"


@dataclass(frozen=True, kw_only=True)
class IssuerScopeIdtype(IdentifierType):
    class Meta:
        name = "IssuerScopeIDType"


@dataclass(frozen=True, kw_only=True)
class ItemClassificationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ItemTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ItemUpdateRequestIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class JobTitleType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class JoinedShipDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class JourneyIdtype(IdentifierType):
    class Meta:
        name = "JourneyIDType"


@dataclass(frozen=True, kw_only=True)
class JurisdictionLevelType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class JustificationDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class JustificationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class KeywordType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LanguageIdtype(IdentifierType):
    class Meta:
        name = "LanguageIDType"


@dataclass(frozen=True, kw_only=True)
class LastDrinkingWaterAnalysisDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LastRevisionDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LastRevisionTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestDeliveryDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestDeliveryTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestMeterQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestMeterReadingDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestMeterReadingMethodCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestMeterReadingMethodType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestPickupDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestPickupTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestProposalAcceptanceDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestReplyDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestReplyTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatestSecurityClearanceDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatitudeDegreesMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class LatitudeDirectionCodeType(
    UblQualifiedDataTypes25LatitudeDirectionCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class LatitudeMinutesMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class LeadTimeMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class LegalReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LegalStatusIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class LiabilityAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class LicensePlateIdtype(IdentifierType):
    class Meta:
        name = "LicensePlateIDType"


@dataclass(frozen=True, kw_only=True)
class LifeCycleStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LifecycleStageCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LifecycleStageDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LimitationDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LineCountNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class LineExtensionAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class LineIdtype(IdentifierType):
    class Meta:
        name = "LineIDType"


@dataclass(frozen=True, kw_only=True)
class LineNumberNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class LineStatusCodeType(UblQualifiedDataTypes25LineStatusCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LineType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ListValueType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LivestockIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class LoadingLengthMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class LoadingSequenceIdtype(IdentifierType):
    class Meta:
        name = "LoadingSequenceIDType"


@dataclass(frozen=True, kw_only=True)
class LocaleCodeType(LanguageCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LocationIdtype(IdentifierType):
    class Meta:
        name = "LocationIDType"


@dataclass(frozen=True, kw_only=True)
class LocationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LocationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LoginType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LogoReferenceIdtype(IdentifierType):
    class Meta:
        name = "LogoReferenceIDType"


@dataclass(frozen=True, kw_only=True)
class LongitudeDegreesMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class LongitudeDirectionCodeType(
    UblQualifiedDataTypes25LongitudeDirectionCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class LongitudeMinutesMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class LossRiskResponsibilityCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class LossRiskType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LotNumberIdtype(IdentifierType):
    class Meta:
        name = "LotNumberIDType"


@dataclass(frozen=True, kw_only=True)
class LotsGroupIdtype(IdentifierType):
    class Meta:
        name = "LotsGroupIDType"


@dataclass(frozen=True, kw_only=True)
class LowTendersDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class LowerOrangeHazardPlacardIdtype(IdentifierType):
    class Meta:
        name = "LowerOrangeHazardPlacardIDType"


@dataclass(frozen=True, kw_only=True)
class LowerTenderAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MmsiregistrationIdtype(IdentifierType):
    class Meta:
        name = "MMSIRegistrationIDType"


@dataclass(frozen=True, kw_only=True)
class MaintenanceFrequencyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaintenanceFrequencyDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ManagementPlanImplementedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ManagementPlanOnBoardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class MandateTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ManifestTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ManifestTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ManufactureDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ManufactureTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaritimePollutantCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarkAttentionIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarkAttentionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarkCareIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarkCareType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarketCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarketNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarketValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MarkingIdtype(IdentifierType):
    class Meta:
        name = "MarkingIDType"


@dataclass(frozen=True, kw_only=True)
class MathematicOperatorCodeType(OperatorCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaxDedicatedStorageCapacityMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumAdvertisementAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumBackorderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumCopiesNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumDataLossDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumIncidentNotificationDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumLotsAwardedNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumLotsSubmittedNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumNumberNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumOperatorQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumOrderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumOriginalsNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumPaidAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumPaymentInstructionsNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumValueNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumValueType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MaximumVariantQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeanTimeToRecoverDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class MeasureCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class MedicalFirstAidGuideCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MedicalPractitionerConsultedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class MerchantIdtype(IdentifierType):
    class Meta:
        name = "MerchantIDType"


@dataclass(frozen=True, kw_only=True)
class MessageFormatType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterConstantCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterConstantType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterNumberType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterReadingCommentsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterReadingTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeterReadingTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MiddleNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class MimeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumBackorderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumDownTimeScheduleDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumImprovementBidType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumInventoryQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumNumberNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumOrderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumResponseTimeDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumValueNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class MinimumValueType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MiscellaneousEventTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ModelNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class ModificationReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ModificationReasonDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MondayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class MonetaryScopeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MoreIllThanExpectedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class MovieTitleType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class MultipleOrderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class MultipleTendersCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class MultiplierFactorNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class NameCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NameSuffixType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class NameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class NationalIdtype(IdentifierType):
    class Meta:
        name = "NationalIDType"


@dataclass(frozen=True, kw_only=True)
class NationalityCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NationalityIdtype(IdentifierType):
    class Meta:
        name = "NationalityIDType"


@dataclass(frozen=True, kw_only=True)
class NatureCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NatureOfIllnessDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class NatureOfTransactionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NavigationStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NegotiationDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class NetNetWeightMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class NetTonnageMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class NetVolumeMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class NetWeightMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class NetworkIdtype(IdentifierType):
    class Meta:
        name = "NetworkIDType"


@dataclass(frozen=True, kw_only=True)
class NoControlActionsReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class NoFurtherNegotiationIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class NominationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class NominationTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NormalTemperatureReductionQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class NoteType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class NoticeLanguageCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NoticeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class NotificationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class Oidtype(IdentifierType):
    class Meta:
        name = "OIDType"


@dataclass(frozen=True, kw_only=True)
class OccurrenceDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class OccurrenceTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class OfficialUseType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OnCarriageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class OneTimeChargeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class OneTimeChargeTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OnsetDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class OntologyUritype(IdentifierType):
    class Meta:
        name = "OntologyURIType"


@dataclass(frozen=True, kw_only=True)
class OpenTenderIdtype(IdentifierType):
    class Meta:
        name = "OpenTenderIDType"


@dataclass(frozen=True, kw_only=True)
class OperatingYearsQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class OptionalLineItemIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class OptionsDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderIntervalDaysNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderQuantityIncrementNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderResponseCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderableIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderableUnitFactorRateType(BdndrUnqualifiedDataTypes11RateType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrderableUnitType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OrganizationDepartmentType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OriginalContractingSystemIdtype(IdentifierType):
    class Meta:
        name = "OriginalContractingSystemIDType"


@dataclass(frozen=True, kw_only=True)
class OriginalJobIdtype(IdentifierType):
    class Meta:
        name = "OriginalJobIDType"


@dataclass(frozen=True, kw_only=True)
class OtherConditionsIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class OtherControlActionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OtherInstructionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OtherNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class OutstandingQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class OutstandingReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class OversupplyQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class OwnerTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackSizeNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackageLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackagingDangerLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackagingTypeCodeType(UblQualifiedDataTypes25PackagingTypeCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackagingTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackingCriteriaCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PackingMaterialType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaidAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaidCashAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaidDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaidTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ParentDocumentIdtype(IdentifierType):
    class Meta:
        name = "ParentDocumentIDType"


@dataclass(frozen=True, kw_only=True)
class ParentDocumentLineReferenceIdtype(IdentifierType):
    class Meta:
        name = "ParentDocumentLineReferenceIDType"


@dataclass(frozen=True, kw_only=True)
class ParentDocumentTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ParentDocumentVersionIdtype(IdentifierType):
    class Meta:
        name = "ParentDocumentVersionIDType"


@dataclass(frozen=True, kw_only=True)
class PartPresentationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PartecipationPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class PartialDeliveryIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ParticipantIdtype(IdentifierType):
    class Meta:
        name = "ParticipantIDType"


@dataclass(frozen=True, kw_only=True)
class ParticipationPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class PartyCapacityAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PartyTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PartyTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PassengerQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class PasswordType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PayPerViewType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PayableAlternativeAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PayableAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PayableRoundingAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PayerReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentAlternativeCurrencyCodeType(
    UblQualifiedDataTypes25CurrencyCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentChannelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentDueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentFrequencyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentIdtype(IdentifierType):
    class Meta:
        name = "PaymentIDType"


@dataclass(frozen=True, kw_only=True)
class PaymentMeansCodeType(UblQualifiedDataTypes25PaymentMeansCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentMeansDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentMeansIdtype(IdentifierType):
    class Meta:
        name = "PaymentMeansIDType"


@dataclass(frozen=True, kw_only=True)
class PaymentNoteType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentOrderReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentPlatformIdtype(IdentifierType):
    class Meta:
        name = "PaymentPlatformIDType"


@dataclass(frozen=True, kw_only=True)
class PaymentPurposeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PaymentRailIdtype(IdentifierType):
    class Meta:
        name = "PaymentRailIDType"


@dataclass(frozen=True, kw_only=True)
class PaymentTerminalIdtype(IdentifierType):
    class Meta:
        name = "PaymentTerminalIDType"


@dataclass(frozen=True, kw_only=True)
class PaymentTermsDetailsUritype(IdentifierType):
    class Meta:
        name = "PaymentTermsDetailsURIType"


@dataclass(frozen=True, kw_only=True)
class PenaltyAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PenaltySurchargePercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class PerUnitAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class PerformanceMetricTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PerformanceValueQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class PerformingCarrierAssignedIdtype(IdentifierType):
    class Meta:
        name = "PerformingCarrierAssignedIDType"


@dataclass(frozen=True, kw_only=True)
class PersonalSituationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PhoneNumberType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlacardEndorsementType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlacardNotationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlannedDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlannedInspectionsDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlannedOperationsDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlannedWorksDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PlotIdentificationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PositionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PositionInPortIdtype(IdentifierType):
    class Meta:
        name = "PositionInPortIDType"


@dataclass(frozen=True, kw_only=True)
class PostEventNotificationDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class PostalZoneType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PostboxType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PowerIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreCarriageIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreEventNotificationDurationMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class PreferenceCriterionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreferredLanguageLocaleCodeType(LanguageCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrepaidAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrepaidIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrepaidPaymentReferenceIdtype(IdentifierType):
    class Meta:
        name = "PrepaidPaymentReferenceIDType"


@dataclass(frozen=True, kw_only=True)
class PreviousCancellationReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreviousJobIdtype(IdentifierType):
    class Meta:
        name = "PreviousJobIDType"


@dataclass(frozen=True, kw_only=True)
class PreviousMeterQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreviousMeterReadingDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreviousMeterReadingMethodCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreviousMeterReadingMethodType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PreviousVersionIdtype(IdentifierType):
    class Meta:
        name = "PreviousVersionIDType"


@dataclass(frozen=True, kw_only=True)
class PriceAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class PriceChangeReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PriceEvaluationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PriceRevisionFormulaDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PriceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PriceTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PricingCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PricingUpdateRequestIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrimaryAccountNumberIdtype(IdentifierType):
    class Meta:
        name = "PrimaryAccountNumberIDType"


@dataclass(frozen=True, kw_only=True)
class PrintQualifierType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PriorityType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrivacyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrivatePartyIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrizeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PrizeIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcedureCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcessDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcessReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcessReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcessingTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcurementSubTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcurementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProcurementTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProductTraceIdtype(IdentifierType):
    class Meta:
        name = "ProductTraceIDType"


@dataclass(frozen=True, kw_only=True)
class ProfileExecutionIdtype(IdentifierType):
    class Meta:
        name = "ProfileExecutionIDType"


@dataclass(frozen=True, kw_only=True)
class ProfileIdtype(IdentifierType):
    class Meta:
        name = "ProfileIDType"


@dataclass(frozen=True, kw_only=True)
class ProfileStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProgressPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class PromotionalEventTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProperShippingNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class PropertyGroupTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ProtocolIdtype(IdentifierType):
    class Meta:
        name = "ProtocolIDType"


@dataclass(frozen=True, kw_only=True)
class ProviderTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PublicPartyIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PublishAwardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class PurchaseDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class PurchaseTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PurposeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PurposeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class PurposeTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class PurposeType1(BdndrUnqualifiedDataTypes11TextType):
    class Meta:
        name = "PurposeType"


@dataclass(frozen=True, kw_only=True)
class QualificationApplicationTypeCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class QualityControlCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class QuantityDiscrepancyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class QuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class RadioCallSignIdtype(IdentifierType):
    class Meta:
        name = "RadioCallSignIDType"


@dataclass(frozen=True, kw_only=True)
class RailCarIdtype(IdentifierType):
    class Meta:
        name = "RailCarIDType"


@dataclass(frozen=True, kw_only=True)
class RankCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RankType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RateOfTurnMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class RateType(BdndrUnqualifiedDataTypes11RateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceiptAdviceTypeCodeType(
    UblQualifiedDataTypes25ReceiptAdviceTypeCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceivedDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceivedElectronicTenderQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceivedForeignTenderQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceivedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceivedTenderQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReceivedTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RecurringProcurementDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RecurringProcurementIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class RecyclabilityPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class RecycledContentPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReferenceDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReferenceEventCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReferenceIdtype(IdentifierType):
    class Meta:
        name = "ReferenceIDType"


@dataclass(frozen=True, kw_only=True)
class ReferenceTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReferenceType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReferencedConsignmentIdtype(IdentifierType):
    class Meta:
        name = "ReferencedConsignmentIDType"


@dataclass(frozen=True, kw_only=True)
class ReferencedDocumentInternalAddressType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class RefrigeratedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class RefrigerationOnIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegisteredDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegisteredTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegistrationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegistrationExpirationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegistrationIdtype(IdentifierType):
    class Meta:
        name = "RegistrationIDType"


@dataclass(frozen=True, kw_only=True)
class RegistrationNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegistrationNationalityIdtype(IdentifierType):
    class Meta:
        name = "RegistrationNationalityIDType"


@dataclass(frozen=True, kw_only=True)
class RegistrationNationalityType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RegulatoryDomainType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReinspectionRequiredIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class RejectActionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RejectReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RejectReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RejectedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class RejectionNoteType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReleaseIdtype(IdentifierType):
    class Meta:
        name = "ReleaseIDType"


@dataclass(frozen=True, kw_only=True)
class ReliabilityPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class RemarksType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReminderSequenceNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReminderTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RenewalsIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReplenishmentOwnerDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReportTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReportTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReportedToMedicalOfficerIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class RepresentationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RepresentationTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestForQuotationLineIdtype(IdentifierType):
    class Meta:
        name = "RequestForQuotationLineIDType"


@dataclass(frozen=True, kw_only=True)
class RequestTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestedDeliveryDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestedDespatchDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestedDespatchTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestedInvoiceCurrencyCodeType(
    UblQualifiedDataTypes25CurrencyCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class RequestedPublicationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequiredCurriculaCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequiredCurriculaIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequiredCustomsIdtype(IdentifierType):
    class Meta:
        name = "RequiredCustomsIDType"


@dataclass(frozen=True, kw_only=True)
class RequiredDeliveryDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequiredDeliveryTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequiredFeeAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class RequiredResponseMessageLevelCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class ResidenceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResidenceTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResidentOccupantsNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResolutionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResolutionDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResolutionTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResolutionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResourceOriginDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResourceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseBinaryObjectType(BinaryObjectType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseIdtype(IdentifierType):
    class Meta:
        name = "ResponseIDType"


@dataclass(frozen=True, kw_only=True)
class ResponseIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ResponseUritype(IdentifierType):
    class Meta:
        name = "ResponseURIType"


@dataclass(frozen=True, kw_only=True)
class RetailEventNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class RetailEventStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RetainedOnBoardMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReturnabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReturnableMaterialIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ReturnableQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class RevisedForecastLineIdtype(IdentifierType):
    class Meta:
        name = "RevisedForecastLineIDType"


@dataclass(frozen=True, kw_only=True)
class RevisionDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class RevisionStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RevisionTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RoamingPartnerNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class RoleCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class RoleDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RoomType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class RoundingAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class SmesuitableIndicatorType(IndicatorType):
    class Meta:
        name = "SMESuitableIndicatorType"


@dataclass(frozen=True, kw_only=True)
class SsponBoardIndicatorType(IndicatorType):
    class Meta:
        name = "SSPOnBoardIndicatorType"


@dataclass(frozen=True, kw_only=True)
class SspsecurityMeasuresAppliedIndicatorType(IndicatorType):
    class Meta:
        name = "SSPSecurityMeasuresAppliedIndicatorType"


@dataclass(frozen=True, kw_only=True)
class SalesOrderIdtype(IdentifierType):
    class Meta:
        name = "SalesOrderIDType"


@dataclass(frozen=True, kw_only=True)
class SalesOrderLineIdtype(IdentifierType):
    class Meta:
        name = "SalesOrderLineIDType"


@dataclass(frozen=True, kw_only=True)
class SalinityMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class SanitaryMeasureTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SanitaryMeasuresAppliedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class SaturdayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class SchemaUritype(IdentifierType):
    class Meta:
        name = "SchemaURIType"


@dataclass(frozen=True, kw_only=True)
class SchemeUritype(IdentifierType):
    class Meta:
        name = "SchemeURIType"


@dataclass(frozen=True, kw_only=True)
class ScoreNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class ScoringSystemCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SeaHeightMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class SealIssuerTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SealStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SealingPartyTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SecurityClassificationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SecurityIdtype(IdentifierType):
    class Meta:
        name = "SecurityIDType"


@dataclass(frozen=True, kw_only=True)
class SecurityLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SegregatedBallastMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class SellerEventIdtype(IdentifierType):
    class Meta:
        name = "SellerEventIDType"


@dataclass(frozen=True, kw_only=True)
class SequenceIdtype(IdentifierType):
    class Meta:
        name = "SequenceIDType"


@dataclass(frozen=True, kw_only=True)
class SequenceNumberIdtype(IdentifierType):
    class Meta:
        name = "SequenceNumberIDType"


@dataclass(frozen=True, kw_only=True)
class SequenceNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class SerialIdtype(IdentifierType):
    class Meta:
        name = "SerialIDType"


@dataclass(frozen=True, kw_only=True)
class SerialNumberIdtype(IdentifierType):
    class Meta:
        name = "SerialNumberIDType"


@dataclass(frozen=True, kw_only=True)
class ServiceInformationPreferenceCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class ServiceLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ServiceNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class ServiceNumberCalledType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ServiceProviderPartyIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ServiceTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ServiceTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SettlementDiscountAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class SettlementDiscountPercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class SharesNumberQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShipConfigurationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShipmentStageTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShipmentStageTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShippingMarksType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShippingOrderIdtype(IdentifierType):
    class Meta:
        name = "ShippingOrderIDType"


@dataclass(frozen=True, kw_only=True)
class ShippingPriorityLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShipsRequirementsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShortQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ShortageActionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SickAnimalDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SickAnimalOnBoardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class SignatureIdtype(IdentifierType):
    class Meta:
        name = "SignatureIDType"


@dataclass(frozen=True, kw_only=True)
class SignatureMethodType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SizeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SocialMediaTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SoleProprietorshipIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class SourceCurrencyBaseRateType(BdndrUnqualifiedDataTypes11RateType):
    pass


@dataclass(frozen=True, kw_only=True)
class SourceCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SourceForecastIssueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class SourceForecastIssueTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SourceValueMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecialFormDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecialInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecialSecurityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecialServiceInstructionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecialTermsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecialTransportRequirementsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpecificationIdtype(IdentifierType):
    class Meta:
        name = "SpecificationIDType"


@dataclass(frozen=True, kw_only=True)
class SpecificationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SpeedOverGroundMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class SplitConsignmentIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class StartDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class StartTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class StatementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class StatusAvailableIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class StatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class StatusReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class StatusReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class StatusType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class StillIllIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class StillOnBoardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class StowagePositionIdtype(IdentifierType):
    class Meta:
        name = "StowagePositionIDType"


@dataclass(frozen=True, kw_only=True)
class StowawayDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class StowawaysFoundOnBoardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class StreetNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubTypeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubcontractingConditionsCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubjectCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubjectType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubmissionDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubmissionDueDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubmissionMethodCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubscriberIdtype(IdentifierType):
    class Meta:
        name = "SubscriberIDType"


@dataclass(frozen=True, kw_only=True)
class SubscriberTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubscriberTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SubstitutionStatusCodeType(
    UblQualifiedDataTypes25SubstitutionStatusCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class SuccessiveSequenceIdtype(IdentifierType):
    class Meta:
        name = "SuccessiveSequenceIDType"


@dataclass(frozen=True, kw_only=True)
class SummaryDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class SundayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class SupplierAssignedAccountIdtype(IdentifierType):
    class Meta:
        name = "SupplierAssignedAccountIDType"


@dataclass(frozen=True, kw_only=True)
class SupplyChainActivityTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class SupplyTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TankIdtype(IdentifierType):
    class Meta:
        name = "TankIDType"


@dataclass(frozen=True, kw_only=True)
class TankTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TanksExchangedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TanksInBallastQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TanksNotExchangedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TareWeightMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class TargetCurrencyBaseRateType(BdndrUnqualifiedDataTypes11RateType):
    pass


@dataclass(frozen=True, kw_only=True)
class TargetCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TargetInventoryQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TargetServicePercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class TariffClassCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TariffCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TariffDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxEnergyAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxEnergyBalanceAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxEnergyOnAccountAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxEvidenceIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxExclusiveAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxExemptionReasonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxExemptionReasonType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxIncludedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxInclusiveAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxInclusiveLineExtensionAmountType(
    BdndrUnqualifiedDataTypes11AmountType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxInclusivePriceAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxLevelCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxPointDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TaxableAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TechnicalCommitteeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TechnicalNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCallCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCallType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCategoryCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCategoryType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsSupplyTypeCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsSupplyTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TelefaxType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TelephoneType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TenderEnvelopeIdtype(IdentifierType):
    class Meta:
        name = "TenderEnvelopeIDType"


@dataclass(frozen=True, kw_only=True)
class TenderEnvelopeTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TenderLanguageLocaleCodeType(LanguageCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TenderResultCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TenderTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TendererRequirementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TendererRoleCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TerminatedIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TestIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TestMethodType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TextType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ThirdPartyPayerIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ThresholdAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ThresholdQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ThresholdValueComparisonCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ThursdayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TierRangeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TierRatePercentType(BdndrUnqualifiedDataTypes11PercentType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimeAmountType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimeBasisCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimeDeltaDaysQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimeFrequencyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimezoneOffsetType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimingComplaintCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TimingComplaintType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TitleType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ToBeDeliveredMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ToOrderIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalBalanceAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalBallastTanksOnBoardQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalBallastWaterCapacityMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalBallastWaterOnBoardMeasureType(
    BdndrUnqualifiedDataTypes11MeasureType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalConsumedQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalCreditAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalDeadPersonQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalDebitAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalDeliveredQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalGoodsItemQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalIllPersonQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalInvoiceAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalMeteredQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalPackageQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalPackagesQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalPaymentAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalTaskAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalTaxAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TotalTransportHandlingUnitQuantityType(
    BdndrUnqualifiedDataTypes11QuantityType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TraceIdtype(IdentifierType):
    class Meta:
        name = "TraceIDType"


@dataclass(frozen=True, kw_only=True)
class TrackingDeviceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TrackingIdtype(IdentifierType):
    class Meta:
        name = "TrackingIDType"


@dataclass(frozen=True, kw_only=True)
class TradeItemPackingLabelingTypeCodeType(
    BdndrUnqualifiedDataTypes11CodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TradeServiceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TradingRestrictionsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TrailerLicensePlateIdtype(IdentifierType):
    class Meta:
        name = "TrailerLicensePlateIDType"


@dataclass(frozen=True, kw_only=True)
class TrainIdtype(IdentifierType):
    class Meta:
        name = "TrainIDType"


@dataclass(frozen=True, kw_only=True)
class TransactionCurrencyTaxAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransactionDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransactionIdtype(IdentifierType):
    class Meta:
        name = "TransactionIDType"


@dataclass(frozen=True, kw_only=True)
class TransactionTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransitDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransitDirectionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TranslationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportAuthorizationCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportEmergencyCardCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportEquipmentTypeCodeType(
    UblQualifiedDataTypes25TransportEquipmentTypeCodeType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportEventTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportExecutionPlanReferenceIdtype(IdentifierType):
    class Meta:
        name = "TransportExecutionPlanReferenceIDType"


@dataclass(frozen=True, kw_only=True)
class TransportExecutionStatusCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportHandlingUnitTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportIndexNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportMeansTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportModeCodeType(UblQualifiedDataTypes25TransportModeCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportServiceCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportServiceProviderRemarksType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportServiceProviderSpecialTermsType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportUserRemarksType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportUserSpecialTermsType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportationServiceDescriptionType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class TransportationServiceDetailsUritype(IdentifierType):
    class Meta:
        name = "TransportationServiceDetailsURIType"


@dataclass(frozen=True, kw_only=True)
class TransportationStatusTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TreatmentPathwayCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TuesdayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class TunnelRestrictionCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class TypeIdtype(IdentifierType):
    class Meta:
        name = "TypeIDType"


@dataclass(frozen=True, kw_only=True)
class UblversionIdtype(IdentifierType):
    class Meta:
        name = "UBLVersionIDType"


@dataclass(frozen=True, kw_only=True)
class UndgcodeType(BdndrUnqualifiedDataTypes11CodeType):
    class Meta:
        name = "UNDGCodeType"


@dataclass(frozen=True, kw_only=True)
class UnpackingGroupCodeType(BdndrUnqualifiedDataTypes11CodeType):
    class Meta:
        name = "UNPackingGroupCodeType"


@dataclass(frozen=True, kw_only=True)
class UnpackingGroupType(BdndrUnqualifiedDataTypes11TextType):
    class Meta:
        name = "UNPackingGroupType"


@dataclass(frozen=True, kw_only=True)
class Uritype(IdentifierType):
    class Meta:
        name = "URIType"


@dataclass(frozen=True, kw_only=True)
class Uuidtype(IdentifierType):
    class Meta:
        name = "UUIDType"


@dataclass(frozen=True, kw_only=True)
class UnknownPriceIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class UpperOrangeHazardPlacardIdtype(IdentifierType):
    class Meta:
        name = "UpperOrangeHazardPlacardIDType"


@dataclass(frozen=True, kw_only=True)
class UrgencyCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class UtilityStatementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidIsscindicatorType(IndicatorType):
    class Meta:
        name = "ValidISSCIndicatorType"


@dataclass(frozen=True, kw_only=True)
class ValidSanitationCertificateOnBoardIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidateProcessType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidateToolType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidateToolVersionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidatedCriterionPropertyIdtype(IdentifierType):
    class Meta:
        name = "ValidatedCriterionPropertyIDType"


@dataclass(frozen=True, kw_only=True)
class ValidationDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidationResultCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidationTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValidatorIdtype(IdentifierType):
    class Meta:
        name = "ValidatorIDType"


@dataclass(frozen=True, kw_only=True)
class ValidityStartDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueBaseMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueCurrencyCodeType(UblQualifiedDataTypes25CurrencyCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueDataTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueFactorNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueQualifierType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueUnitCodeType(UnitOfMeasureCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class VarianceQuantityType(BdndrUnqualifiedDataTypes11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class VariantConstraintCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class VariantConstraintIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class VariantIdtype(IdentifierType):
    class Meta:
        name = "VariantIDType"


@dataclass(frozen=True, kw_only=True)
class VersionIdtype(IdentifierType):
    class Meta:
        name = "VersionIDType"


@dataclass(frozen=True, kw_only=True)
class VesselIdtype(IdentifierType):
    class Meta:
        name = "VesselIDType"


@dataclass(frozen=True, kw_only=True)
class VesselNameType(BdndrUnqualifiedDataTypes11NameType):
    pass


@dataclass(frozen=True, kw_only=True)
class VisitDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class VolumeMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class WarrantyInformationType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WasteMeasureType(BdndrUnqualifiedDataTypes11MeasureType):
    pass


@dataclass(frozen=True, kw_only=True)
class WasteMovementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WasteNotificationTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WasteTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WasteTypeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WaybillTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WebSiteTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WebsiteUritype(IdentifierType):
    class Meta:
        name = "WebsiteURIType"


@dataclass(frozen=True, kw_only=True)
class WednesdayAvailabilityIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeekDayCodeType(UblQualifiedDataTypes25WeekDayCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeighingDateType(BdndrUnqualifiedDataTypes11DateType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeighingDeviceIdtype(IdentifierType):
    class Meta:
        name = "WeighingDeviceIDType"


@dataclass(frozen=True, kw_only=True)
class WeighingDeviceTypeType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeighingMethodCodeType(UblQualifiedDataTypes25WeighingMethodCodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeighingTimeType(TimeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightNumericType(NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightScoringMethodologyNoteType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightStatementTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightingAlgorithmCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightingConsiderationDescriptionType(
    BdndrUnqualifiedDataTypes11TextType
):
    pass


@dataclass(frozen=True, kw_only=True)
class WeightingTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WithdrawOfferIndicatorType(IndicatorType):
    pass


@dataclass(frozen=True, kw_only=True)
class WithholdingTaxTotalAmountType(BdndrUnqualifiedDataTypes11AmountType):
    pass


@dataclass(frozen=True, kw_only=True)
class WorkItemDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WorkItemIdtype(IdentifierType):
    class Meta:
        name = "WorkItemIDType"


@dataclass(frozen=True, kw_only=True)
class WorkPhaseCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WorkPhaseType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class WorkTypeCodeType(BdndrUnqualifiedDataTypes11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class WorkTypeDescriptionType(BdndrUnqualifiedDataTypes11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class XpathType(BdndrUnqualifiedDataTypes11TextType):
    class Meta:
        name = "XPathType"


@dataclass(frozen=True, kw_only=True)
class AcceptanceIndicator(AcceptanceIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AcceptedIndicator(AcceptedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AcceptedVariantsDescription(AcceptedVariantsDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AccessToolsUri(AccessToolsUritype):
    class Meta:
        name = "AccessToolsURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AccountFormatCode(AccountFormatCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AccountId(AccountIdtype):
    class Meta:
        name = "AccountID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AccountTypeCode(AccountTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AccountingCost(AccountingCostType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AccountingCostCode(AccountingCostCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActionCode(ActionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActivityLevelMeasure(ActivityLevelMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActivityType(ActivityTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActivityTypeCode(ActivityTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualDeliveryDate(ActualDeliveryDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualDeliveryTime(ActualDeliveryTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualDespatchDate(ActualDespatchDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualDespatchTime(ActualDespatchTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualPickupDate(ActualPickupDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualPickupTime(ActualPickupTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ActualTemperatureReductionQuantity(
    ActualTemperatureReductionQuantityType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdValoremIndicator(AdValoremIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdditionalAccountId(AdditionalAccountIdtype):
    class Meta:
        name = "AdditionalAccountID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdditionalConditions(AdditionalConditionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdditionalInformation(AdditionalInformationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdditionalMattersDescription(AdditionalMattersDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdditionalStreetName(AdditionalStreetNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AddressFormatCode(AddressFormatCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AddressTypeCode(AddressTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdjustmentReasonCode(AdjustmentReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdmissionCode(AdmissionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AdvertisementAmount(AdvertisementAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AgencyId(AgencyIdtype):
    class Meta:
        name = "AgencyID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AgencyName(AgencyNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AgreementTypeCode(AgreementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AirFlowPercent(AirFlowPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AircraftId(AircraftIdtype):
    class Meta:
        name = "AircraftID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AliasName(AliasNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AllocatedEnergyMeasure(AllocatedEnergyMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AllowanceChargeReason(AllowanceChargeReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AllowanceChargeReasonCode(AllowanceChargeReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AllowanceTotalAmount(AllowanceTotalAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AllowanceTotalTaxInclusiveAmount(AllowanceTotalTaxInclusiveAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AltitudeMeasure(AltitudeMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Amount(AmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AmountRate(AmountRateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AnimalFoodApprovedIndicator(AnimalFoodApprovedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AnimalFoodIndicator(AnimalFoodIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AnnotationContent(AnnotationContentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AnnualAverageAmount(AnnualAverageAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AntennaLocus(AntennaLocusType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ApplicableCategory(ApplicableCategoryType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ApplicableCategoryCode(ApplicableCategoryCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ApplicationDate(ApplicationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ApplicationStatusCode(ApplicationStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ApprovalDate(ApprovalDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ApprovalStatus(ApprovalStatusType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Article(ArticleType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AtAnchorageIndicator(AtAnchorageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AttributeId(AttributeIdtype):
    class Meta:
        name = "AttributeID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AuctionConstraintIndicator(AuctionConstraintIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AuctionUri(AuctionUritype):
    class Meta:
        name = "AuctionURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AuthorizationId(AuthorizationIdtype):
    class Meta:
        name = "AuthorizationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AvailabilityDate(AvailabilityDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AvailabilityStatusCode(AvailabilityStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AvailabilityTimePercent(AvailabilityTimePercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AverageAmount(AverageAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AverageSubsequentContractAmount(AverageSubsequentContractAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardDate(AwardDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardId(AwardIdtype):
    class Meta:
        name = "AwardID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardTime(AwardTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardingCriterionDescription(AwardingCriterionDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardingCriterionId(AwardingCriterionIdtype):
    class Meta:
        name = "AwardingCriterionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardingCriterionTypeCode(AwardingCriterionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class AwardingMethodTypeCode(AwardingMethodTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BackOrderAllowedIndicator(BackOrderAllowedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BackorderQuantity(BackorderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BackorderReason(BackorderReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BalanceAmount(BalanceAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BalanceBroughtForwardIndicator(BalanceBroughtForwardIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BarcodeSymbologyId(BarcodeSymbologyIdtype):
    class Meta:
        name = "BarcodeSymbologyID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BaseAmount(BaseAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BaseQuantity(BaseQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BaseUnitMeasure(BaseUnitMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BasedOnConsensusIndicator(BasedOnConsensusIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BasicConsumedQuantity(BasicConsumedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BatchQuantity(BatchQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BestBeforeDate(BestBeforeDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BindingOnBuyerIndicator(BindingOnBuyerIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BirthDate(BirthDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BirthplaceName(BirthplaceNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BlockName(BlockNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BlockchainId(BlockchainIdtype):
    class Meta:
        name = "BlockchainID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BrandName(BrandNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BriefDescription(BriefDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BrokerAssignedId(BrokerAssignedIdtype):
    class Meta:
        name = "BrokerAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BudgetYearNumeric(BudgetYearNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuildingName(BuildingNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuildingNumber(BuildingNumberType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BulkCargoIndicator(BulkCargoIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuriedAtSeaIndicator(BuriedAtSeaIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BusinessClassificationEvidenceId(BusinessClassificationEvidenceIdtype):
    class Meta:
        name = "BusinessClassificationEvidenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BusinessIdentityEvidenceId(BusinessIdentityEvidenceIdtype):
    class Meta:
        name = "BusinessIdentityEvidenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuyerEventId(BuyerEventIdtype):
    class Meta:
        name = "BuyerEventID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuyerProfileUri(BuyerProfileUritype):
    class Meta:
        name = "BuyerProfileURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuyerReference(BuyerReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class BuyerReferenceCode(BuyerReferenceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Cv2Id(Cv2Idtype):
    class Meta:
        name = "CV2ID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CabotageIndicator(CabotageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CalculationExpression(CalculationExpressionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CalculationExpressionCode(CalculationExpressionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CalculationMethodCode(CalculationMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CalculationRate(CalculationRateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CalculationSequenceNumeric(CalculationSequenceNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CallBaseAmount(CallBaseAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CallDate(CallDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CallExtensionAmount(CallExtensionAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CallTime(CallTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CancellationNote(CancellationNoteType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CandidateReductionConstraintIndicator(
    CandidateReductionConstraintIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CandidateStatement(CandidateStatementType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CanonicalizationMethod(CanonicalizationMethodType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CapabilityTypeCode(CapabilityTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CardChipCode(CardChipCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CardTypeCode(CardTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CargoAndBallastTankConditionDescription(
    CargoAndBallastTankConditionDescriptionType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CargoTypeCode(CargoTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CarrierAssignedId(CarrierAssignedIdtype):
    class Meta:
        name = "CarrierAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CarrierServiceInstructions(CarrierServiceInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CashChangeAmount(CashChangeAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CatalogueIndicator(CatalogueIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CategoryName(CategoryNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CertificateReferenceId(CertificateReferenceIdtype):
    class Meta:
        name = "CertificateReferenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CertificateType(CertificateTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CertificateTypeCode(CertificateTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CertificateUri(CertificateUritype):
    class Meta:
        name = "CertificateURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CertificationLevelDescription(CertificationLevelDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChangeConditions(ChangeConditionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Channel(ChannelType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChannelCode(ChannelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CharacterSetCode(CharacterSetCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Characteristics(CharacteristicsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChargeBearerCode(ChargeBearerCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChargeIndicator(ChargeIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChargeTotalAmount(ChargeTotalAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChargeTotalTaxInclusiveAmount(ChargeTotalTaxInclusiveAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChargeableQuantity(ChargeableQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChargeableWeightMeasure(ChargeableWeightMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChildConsignmentQuantity(ChildConsignmentQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ChipApplicationId(ChipApplicationIdtype):
    class Meta:
        name = "ChipApplicationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CircularityTypeCode(CircularityTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CityName(CityNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CitySubdivisionName(CitySubdivisionNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Code(CodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CodeValue(CodeValueType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CollaborationPriorityCode(CollaborationPriorityCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Comment(CommentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CommodityCode(CommodityCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CompanyId(CompanyIdtype):
    class Meta:
        name = "CompanyID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CompanyLegalForm(CompanyLegalFormType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CompanyLegalFormCode(CompanyLegalFormCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CompanyLiquidationStatusCode(CompanyLiquidationStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ComparedValueMeasure(ComparedValueMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ComparisonDataCode(ComparisonDataCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ComparisonDataSourceCode(ComparisonDataSourceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ComparisonForecastIssueDate(ComparisonForecastIssueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ComparisonForecastIssueTime(ComparisonForecastIssueTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CompletionIndicator(CompletionIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CompletionPercent(CompletionPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Condition(ConditionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConditionCode(ConditionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Conditions(ConditionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConditionsDescription(ConditionsDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConfidentialityLevelCode(ConfidentialityLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsigneeAssignedId(ConsigneeAssignedIdtype):
    class Meta:
        name = "ConsigneeAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsignmentQuantity(ConsignmentQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsignorAssignedId(ConsignorAssignedIdtype):
    class Meta:
        name = "ConsignorAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsolidatableIndicator(ConsolidatableIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsolidatedIndicator(ConsolidatedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConstitutionCode(ConstitutionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumerIncentiveTacticTypeCode(ConsumerIncentiveTacticTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumerUnitQuantity(ConsumerUnitQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumersEnergyLevel(ConsumersEnergyLevelType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumersEnergyLevelCode(ConsumersEnergyLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionEnergyQuantity(ConsumptionEnergyQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionId(ConsumptionIdtype):
    class Meta:
        name = "ConsumptionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionLevel(ConsumptionLevelType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionLevelCode(ConsumptionLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionMeasure(ConsumptionMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionReportId(ConsumptionReportIdtype):
    class Meta:
        name = "ConsumptionReportID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionType(ConsumptionTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionTypeCode(ConsumptionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ConsumptionWaterQuantity(ConsumptionWaterQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContainerizedIndicator(ContainerizedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Content(ContentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContentUnitQuantity(ContentUnitQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractFolderId(ContractFolderIdtype):
    class Meta:
        name = "ContractFolderID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractName(ContractNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractSubdivision(ContractSubdivisionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractType(ContractTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractTypeCode(ContractTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractedCarrierAssignedId(ContractedCarrierAssignedIdtype):
    class Meta:
        name = "ContractedCarrierAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractingSystemCode(ContractingSystemCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ContractingSystemTypeCode(ContractingSystemTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CoordinateSystemCode(CoordinateSystemCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CopyIndicator(CopyIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CopyQualityTypeCode(CopyQualityTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CorporateRegistrationTypeCode(CorporateRegistrationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CorporateStockAmount(CorporateStockAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CorrectionAmount(CorrectionAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CorrectionType(CorrectionTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CorrectionTypeCode(CorrectionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CorrectionUnitAmount(CorrectionUnitAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CountrySubentity(CountrySubentityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CountrySubentityCode(CountrySubentityCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CourseOverGroundDirection(CourseOverGroundDirectionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CreditLineAmount(CreditLineAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CreditNoteTypeCode(CreditNoteTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CreditedQuantity(CreditedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CrewQuantity(CrewQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CriterionDescription(CriterionDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CriterionTypeCode(CriterionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CurrencyCode(CurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CurrentChargeType(CurrentChargeTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CurrentChargeTypeCode(CurrentChargeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CurrentOperatingSecurityLevelCode(CurrentOperatingSecurityLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomerAssignedAccountId(CustomerAssignedAccountIdtype):
    class Meta:
        name = "CustomerAssignedAccountID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomerReference(CustomerReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomizationId(CustomizationIdtype):
    class Meta:
        name = "CustomizationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomsClearanceServiceInstructions(
    CustomsClearanceServiceInstructionsType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomsImportClassifiedIndicator(CustomsImportClassifiedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomsProcedureCode(CustomsProcedureCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomsStatusCode(CustomsStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class CustomsTariffQuantity(CustomsTariffQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DamageRemarks(DamageRemarksType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DangerousGoodsApprovedIndicator(DangerousGoodsApprovedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DataSendingCapability(DataSendingCapabilityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DataSourceCode(DataSourceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Date(DateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DebitLineAmount(DebitLineAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DebitNoteTypeCode(DebitNoteTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DebitedQuantity(DebitedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeclarationTypeCode(DeclarationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeclaredCarriageValueAmount(DeclaredCarriageValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeclaredCustomsValueAmount(DeclaredCustomsValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeclaredForCarriageValueAmount(DeclaredForCarriageValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeclaredStatisticsValueAmount(DeclaredStatisticsValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeductibleAmount(DeductibleAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DefaultLanguageCode(DefaultLanguageCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeliveredQuantity(DeliveredQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeliveryAcceptanceCode(DeliveryAcceptanceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DeliveryInstructions(DeliveryInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DemurrageInstructions(DemurrageInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Department(DepartmentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Description(DescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DescriptionCode(DescriptionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DespatchAdviceTypeCode(DespatchAdviceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DiedIndicator(DiedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DifferenceTemperatureReductionQuantity(
    DifferenceTemperatureReductionQuantityType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DirectionCode(DirectionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DisplayTacticTypeCode(DisplayTacticTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DispositionCode(DispositionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DistributionType(DistributionTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DistributionTypeCode(DistributionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class District(DistrictType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentCurrencyCode(DocumentCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentDescription(DocumentDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentHash(DocumentHashType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentId(DocumentIdtype):
    class Meta:
        name = "DocumentID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentStatusCode(DocumentStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentStatusReasonCode(DocumentStatusReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentStatusReasonDescription(DocumentStatusReasonDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentType(DocumentTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentTypeCode(DocumentTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DocumentationFeeAmount(DocumentationFeeAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DueDate(DueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DurationMeasure(DurationMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Duty(DutyType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class DutyCode(DutyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EarliestPickupDate(EarliestPickupDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EarliestPickupTime(EarliestPickupTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EconomicOperatorGroupName(EconomicOperatorGroupNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EconomicOperatorRegistryUri(EconomicOperatorRegistryUritype):
    class Meta:
        name = "EconomicOperatorRegistryURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EffectDescription(EffectDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EffectiveDate(EffectiveDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EffectiveTime(EffectiveTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicAddressId(ElectronicAddressIdtype):
    class Meta:
        name = "ElectronicAddressID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicCatalogueUsageIndicator(ElectronicCatalogueUsageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicDeviceDescription(ElectronicDeviceDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicInvoiceAcceptedIndicator(
    ElectronicInvoiceAcceptedIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicMail(ElectronicMailType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicOrderUsageIndicator(ElectronicOrderUsageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ElectronicPaymentUsageIndicator(ElectronicPaymentUsageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EmbeddedDocument(EmbeddedDocumentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EmbeddedDocumentBinaryObject(EmbeddedDocumentBinaryObjectType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EmergencyProceduresCode(EmergencyProceduresCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EmissionFactorSource(EmissionFactorSourceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EmissionStandardReference(EmissionStandardReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EmployeeQuantity(EmployeeQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EncodingCode(EncodingCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EndDate(EndDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EndTime(EndTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EndpointId(EndpointIdtype):
    class Meta:
        name = "EndpointID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EndpointUri(EndpointUritype):
    class Meta:
        name = "EndpointURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EnergySourceTypeCode(EnergySourceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EntitySizeCode(EntitySizeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EnvelopeTypeCode(EnvelopeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EnvironmentalEmissionTypeCode(EnvironmentalEmissionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedAmount(EstimatedAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedConsumedQuantity(EstimatedConsumedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedDeliveryDate(EstimatedDeliveryDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedDeliveryTime(EstimatedDeliveryTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedDespatchDate(EstimatedDespatchDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedDespatchTime(EstimatedDespatchTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedGeneratedUntilNextPortMeasure(
    EstimatedGeneratedUntilNextPortMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedMaximumValueAmount(EstimatedMaximumValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedOverallContractAmount(EstimatedOverallContractAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedOverallContractQuantity(EstimatedOverallContractQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedOverallFrameworkContractsAmount(
    EstimatedOverallFrameworkContractsAmountType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EstimatedTimingFurtherPublication(EstimatedTimingFurtherPublicationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EvacuatedIndicator(EvacuatedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EvaluationCriterionTypeCode(EvaluationCriterionTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EvaluationMethodTypeCode(EvaluationMethodTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class EvidenceTypeCode(EvidenceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExceptionResolutionCode(ExceptionResolutionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExceptionStatusCode(ExceptionStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExcessAmount(ExcessAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExchangeMarketId(ExchangeMarketIdtype):
    class Meta:
        name = "ExchangeMarketID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExchangeMethodCode(ExchangeMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExchangeNetworkId(ExchangeNetworkIdtype):
    class Meta:
        name = "ExchangeNetworkID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExchangedPercent(ExchangedPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExclusionReason(ExclusionReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExecutionRequirementCode(ExecutionRequirementCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExemptionReason(ExemptionReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExemptionReasonCode(ExemptionReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedAmount(ExpectedAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedAnchorageIndicator(ExpectedAnchorageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedCode(ExpectedCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedDescription(ExpectedDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedId(ExpectedIdtype):
    class Meta:
        name = "ExpectedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedIndicator(ExpectedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedOperatorQuantity(ExpectedOperatorQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedQuantity(ExpectedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedUri(ExpectedUritype):
    class Meta:
        name = "ExpectedURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpectedValueNumeric(ExpectedValueNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpenseCode(ExpenseCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpiryDate(ExpiryDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpiryTime(ExpiryTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExportReason(ExportReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExportReasonCode(ExportReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExportTypeCode(ExportTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Expression(ExpressionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExpressionCode(ExpressionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ExtendedId(ExtendedIdtype):
    class Meta:
        name = "ExtendedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Extension(ExtensionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FaceValueAmount(FaceValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FamilyName(FamilyNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FeatureTacticTypeCode(FeatureTacticTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FeeAmount(FeeAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FeeDescription(FeeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FeeTypeCode(FeeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FileName(FileNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FinalReexportationDate(FinalReexportationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FinancingInstrumentCode(FinancingInstrumentCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FirstName(FirstNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FirstShipmentAvailabilityDate(FirstShipmentAvailabilityDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FirstShipmentAvailibilityDate(FirstShipmentAvailibilityDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FissileCriticalitySafetyIndexNumeric(
    FissileCriticalitySafetyIndexNumericType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Floor(FloorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FollowupContractIndicator(FollowupContractIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ForecastPurposeCode(ForecastPurposeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ForecastTypeCode(ForecastTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FormatCode(FormatCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FormatId(FormatIdtype):
    class Meta:
        name = "FormatID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ForwarderServiceInstructions(ForwarderServiceInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FreeOfChargeIndicator(FreeOfChargeIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FreeOnBoardValueAmount(FreeOnBoardValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FreightForwarderAssignedId(FreightForwarderAssignedIdtype):
    class Meta:
        name = "FreightForwarderAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FreightRateClassCode(FreightRateClassCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Frequency(FrequencyType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FridayAvailabilityIndicator(FridayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FrozenDocumentIndicator(FrozenDocumentIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FrozenPeriodDaysNumeric(FrozenPeriodDaysNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FuelConsumptionMeasure(FuelConsumptionMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FuelType(FuelTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FuelTypeCode(FuelTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FulfilmentIndicator(FulfilmentIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FulfilmentIndicatorTypeCode(FulfilmentIndicatorTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FullnessIndicationCode(FullnessIndicationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FullyPaidSharesIndicator(FullyPaidSharesIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FumigatedCargoTransportIndicator(FumigatedCargoTransportIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FunctionCode(FunctionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FundingProgram(FundingProgramType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class FundingProgramCode(FundingProgramCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GasPressureQuantity(GasPressureQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GateId(GateIdtype):
    class Meta:
        name = "GateID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GenderCode(GenderCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GeneralCargoIndicator(GeneralCargoIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GivenTreatmentDescription(GivenTreatmentDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GoodsItemPassportCounterfoilId(GoodsItemPassportCounterfoilIdtype):
    class Meta:
        name = "GoodsItemPassportCounterfoilID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GoodsItemPassportId(GoodsItemPassportIdtype):
    class Meta:
        name = "GoodsItemPassportID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GovernmentAgreementConstraintIndicator(
    GovernmentAgreementConstraintIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GrossMassMeasure(GrossMassMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GrossTonnageMeasure(GrossTonnageMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GrossVolumeMeasure(GrossVolumeMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GrossWeightMeasure(GrossWeightMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GroupType(GroupTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GroupTypeCode(GroupTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GroupingLots(GroupingLotsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GuaranteeTypeCode(GuaranteeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GuaranteedDespatchDate(GuaranteedDespatchDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class GuaranteedDespatchTime(GuaranteedDespatchTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HandlingCode(HandlingCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HandlingInstructions(HandlingInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HashAlgorithmMethod(HashAlgorithmMethodType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HaulageInstructions(HaulageInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HazardClassId(HazardClassIdtype):
    class Meta:
        name = "HazardClassID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HazardousCategoryCode(HazardousCategoryCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HazardousRegulationCode(HazardousRegulationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HazardousRiskIndicator(HazardousRiskIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HazardousTypeCode(HazardousTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HeatingType(HeatingTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HeatingTypeCode(HeatingTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HigherTenderAmount(HigherTenderAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HolderName(HolderNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HumanFoodApprovedIndicator(HumanFoodApprovedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HumanFoodIndicator(HumanFoodIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class HumidityPercent(HumidityPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Id(Idtype):
    class Meta:
        name = "ID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ImoguidelinesOnBoardIndicator(ImoguidelinesOnBoardIndicatorType):
    class Meta:
        name = "IMOGuidelinesOnBoardIndicator"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InfshipClassCode(InfshipClassCodeType):
    class Meta:
        name = "INFShipClassCode"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IsscabsenceReason(IsscabsenceReasonType):
    class Meta:
        name = "ISSCAbsenceReason"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IsscexpiryDate(IsscexpiryDateType):
    class Meta:
        name = "ISSCExpiryDate"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IdentificationCode(IdentificationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IdentificationId(IdentificationIdtype):
    class Meta:
        name = "IdentificationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ImmobilizationCertificateId(ImmobilizationCertificateIdtype):
    class Meta:
        name = "ImmobilizationCertificateID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ImpactCode(ImpactCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ImportanceCode(ImportanceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IndicationIndicator(IndicationIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IndustryClassificationCode(IndustryClassificationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InfectiousDiseaseCaseOnBoardIndicator(
    InfectiousDiseaseCaseOnBoardIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Information(InformationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InformationUri(InformationUritype):
    class Meta:
        name = "InformationURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InhalationToxicityZoneCode(InhalationToxicityZoneCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InhouseMail(InhouseMailType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InitiatingPartyIndicator(InitiatingPartyIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InspectionMethodCode(InspectionMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InstallmentDueDate(InstallmentDueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InstructionId(InstructionIdtype):
    class Meta:
        name = "InstructionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InstructionNote(InstructionNoteType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Instructions(InstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InsurancePremiumAmount(InsurancePremiumAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InsuranceTypeCode(InsuranceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InsuranceTypeDescription(InsuranceTypeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InsuranceValueAmount(InsuranceValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InsuredValueAmount(InsuredValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InterestRatePercent(InterestRatePercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InventoryValueAmount(InventoryValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InvoiceTypeCode(InvoiceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InvoicedQuantity(InvoicedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class InvoicingPartyReference(InvoicingPartyReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IssueDate(IssueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IssueNumberId(IssueNumberIdtype):
    class Meta:
        name = "IssueNumberID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IssueTime(IssueTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IssuerId(IssuerIdtype):
    class Meta:
        name = "IssuerID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class IssuerScopeId(IssuerScopeIdtype):
    class Meta:
        name = "IssuerScopeID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ItemClassificationCode(ItemClassificationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ItemTypeCode(ItemTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ItemUpdateRequestIndicator(ItemUpdateRequestIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class JobTitle(JobTitleType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class JoinedShipDate(JoinedShipDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class JourneyId(JourneyIdtype):
    class Meta:
        name = "JourneyID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class JurisdictionLevel(JurisdictionLevelType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Justification(JustificationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class JustificationDescription(JustificationDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Keyword(KeywordType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LanguageId(LanguageIdtype):
    class Meta:
        name = "LanguageID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LastDrinkingWaterAnalysisDate(LastDrinkingWaterAnalysisDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LastRevisionDate(LastRevisionDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LastRevisionTime(LastRevisionTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestDeliveryDate(LatestDeliveryDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestDeliveryTime(LatestDeliveryTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestMeterQuantity(LatestMeterQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestMeterReadingDate(LatestMeterReadingDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestMeterReadingMethod(LatestMeterReadingMethodType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestMeterReadingMethodCode(LatestMeterReadingMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestPickupDate(LatestPickupDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestPickupTime(LatestPickupTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestProposalAcceptanceDate(LatestProposalAcceptanceDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestReplyDate(LatestReplyDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestReplyTime(LatestReplyTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatestSecurityClearanceDate(LatestSecurityClearanceDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatitudeDegreesMeasure(LatitudeDegreesMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatitudeDirectionCode(LatitudeDirectionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LatitudeMinutesMeasure(LatitudeMinutesMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LeadTimeMeasure(LeadTimeMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LegalReference(LegalReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LegalStatusIndicator(LegalStatusIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LiabilityAmount(LiabilityAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LicensePlateId(LicensePlateIdtype):
    class Meta:
        name = "LicensePlateID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LifeCycleStatusCode(LifeCycleStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LifecycleStageCode(LifecycleStageCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LifecycleStageDescription(LifecycleStageDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LimitationDescription(LimitationDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Line(LineType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LineCountNumeric(LineCountNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LineExtensionAmount(LineExtensionAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LineId(LineIdtype):
    class Meta:
        name = "LineID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LineNumberNumeric(LineNumberNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LineStatusCode(LineStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ListValue(ListValueType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LivestockIndicator(LivestockIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LoadingLengthMeasure(LoadingLengthMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LoadingSequenceId(LoadingSequenceIdtype):
    class Meta:
        name = "LoadingSequenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LocaleCode(LocaleCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Location(LocationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LocationId(LocationIdtype):
    class Meta:
        name = "LocationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LocationTypeCode(LocationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Login(LoginType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LogoReferenceId(LogoReferenceIdtype):
    class Meta:
        name = "LogoReferenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LongitudeDegreesMeasure(LongitudeDegreesMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LongitudeDirectionCode(LongitudeDirectionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LongitudeMinutesMeasure(LongitudeMinutesMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LossRisk(LossRiskType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LossRiskResponsibilityCode(LossRiskResponsibilityCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LotNumberId(LotNumberIdtype):
    class Meta:
        name = "LotNumberID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LotsGroupId(LotsGroupIdtype):
    class Meta:
        name = "LotsGroupID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LowTendersDescription(LowTendersDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LowerOrangeHazardPlacardId(LowerOrangeHazardPlacardIdtype):
    class Meta:
        name = "LowerOrangeHazardPlacardID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class LowerTenderAmount(LowerTenderAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MmsiregistrationId(MmsiregistrationIdtype):
    class Meta:
        name = "MMSIRegistrationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaintenanceFrequencyCode(MaintenanceFrequencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaintenanceFrequencyDescription(MaintenanceFrequencyDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ManagementPlanImplementedIndicator(
    ManagementPlanImplementedIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ManagementPlanOnBoardIndicator(ManagementPlanOnBoardIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MandateTypeCode(MandateTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ManifestType(ManifestTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ManifestTypeCode(ManifestTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ManufactureDate(ManufactureDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ManufactureTime(ManufactureTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaritimePollutantCode(MaritimePollutantCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarkAttention(MarkAttentionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarkAttentionIndicator(MarkAttentionIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarkCare(MarkCareType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarkCareIndicator(MarkCareIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarketCode(MarketCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarketName(MarketNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarketValueAmount(MarketValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MarkingId(MarkingIdtype):
    class Meta:
        name = "MarkingID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MathematicOperatorCode(MathematicOperatorCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaxDedicatedStorageCapacityMeasure(
    MaxDedicatedStorageCapacityMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumAdvertisementAmount(MaximumAdvertisementAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumAmount(MaximumAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumBackorderQuantity(MaximumBackorderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumCopiesNumeric(MaximumCopiesNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumDataLossDurationMeasure(MaximumDataLossDurationMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumIncidentNotificationDurationMeasure(
    MaximumIncidentNotificationDurationMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumLotsAwardedNumeric(MaximumLotsAwardedNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumLotsSubmittedNumeric(MaximumLotsSubmittedNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumMeasure(MaximumMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumNumberNumeric(MaximumNumberNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumOperatorQuantity(MaximumOperatorQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumOrderQuantity(MaximumOrderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumOriginalsNumeric(MaximumOriginalsNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumPaidAmount(MaximumPaidAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumPaymentInstructionsNumeric(MaximumPaymentInstructionsNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumPercent(MaximumPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumQuantity(MaximumQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumValue(MaximumValueType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumValueAmount(MaximumValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumValueNumeric(MaximumValueNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MaximumVariantQuantity(MaximumVariantQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeanTimeToRecoverDurationMeasure(MeanTimeToRecoverDurationMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Measure(MeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeasureCode(MeasureCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MedicalFirstAidGuideCode(MedicalFirstAidGuideCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MedicalPractitionerConsultedIndicator(
    MedicalPractitionerConsultedIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MerchantId(MerchantIdtype):
    class Meta:
        name = "MerchantID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MessageFormat(MessageFormatType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterConstant(MeterConstantType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterConstantCode(MeterConstantCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterName(MeterNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterNumber(MeterNumberType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterReadingComments(MeterReadingCommentsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterReadingType(MeterReadingTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MeterReadingTypeCode(MeterReadingTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MiddleName(MiddleNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MimeCode(MimeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumAmount(MinimumAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumBackorderQuantity(MinimumBackorderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumDownTimeScheduleDurationMeasure(
    MinimumDownTimeScheduleDurationMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumImprovementBid(MinimumImprovementBidType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumInventoryQuantity(MinimumInventoryQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumMeasure(MinimumMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumNumberNumeric(MinimumNumberNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumOrderQuantity(MinimumOrderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumPercent(MinimumPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumQuantity(MinimumQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumResponseTimeDurationMeasure(
    MinimumResponseTimeDurationMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumValue(MinimumValueType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MinimumValueNumeric(MinimumValueNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MiscellaneousEventTypeCode(MiscellaneousEventTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ModelName(ModelNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ModificationReasonCode(ModificationReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ModificationReasonDescription(ModificationReasonDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MondayAvailabilityIndicator(MondayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MonetaryScope(MonetaryScopeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MoreIllThanExpectedIndicator(MoreIllThanExpectedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MovieTitle(MovieTitleType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MultipleOrderQuantity(MultipleOrderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MultipleTendersCode(MultipleTendersCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class MultiplierFactorNumeric(MultiplierFactorNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Name(NameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NameCode(NameCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NameSuffix(NameSuffixType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NationalId(NationalIdtype):
    class Meta:
        name = "NationalID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NationalityCode(NationalityCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NationalityId(NationalityIdtype):
    class Meta:
        name = "NationalityID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NatureCode(NatureCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NatureOfIllnessDescription(NatureOfIllnessDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NatureOfTransactionCode(NatureOfTransactionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NavigationStatusCode(NavigationStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NegotiationDescription(NegotiationDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NetNetWeightMeasure(NetNetWeightMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NetTonnageMeasure(NetTonnageMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NetVolumeMeasure(NetVolumeMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NetWeightMeasure(NetWeightMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NetworkId(NetworkIdtype):
    class Meta:
        name = "NetworkID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NoControlActionsReason(NoControlActionsReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NoFurtherNegotiationIndicator(NoFurtherNegotiationIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NominationDate(NominationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NominationTime(NominationTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NormalTemperatureReductionQuantity(
    NormalTemperatureReductionQuantityType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Note(NoteType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NoticeLanguageCode(NoticeLanguageCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NoticeTypeCode(NoticeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class NotificationTypeCode(NotificationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Oid(Oidtype):
    class Meta:
        name = "OID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OccurrenceDate(OccurrenceDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OccurrenceTime(OccurrenceTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OfficialUse(OfficialUseType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OnCarriageIndicator(OnCarriageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OneTimeChargeType(OneTimeChargeTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OneTimeChargeTypeCode(OneTimeChargeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OnsetDate(OnsetDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OntologyUri(OntologyUritype):
    class Meta:
        name = "OntologyURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OpenTenderId(OpenTenderIdtype):
    class Meta:
        name = "OpenTenderID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OperatingYearsQuantity(OperatingYearsQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OptionalLineItemIndicator(OptionalLineItemIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OptionsDescription(OptionsDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderIntervalDaysNumeric(OrderIntervalDaysNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderQuantityIncrementNumeric(OrderQuantityIncrementNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderResponseCode(OrderResponseCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderTypeCode(OrderTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderableIndicator(OrderableIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderableUnit(OrderableUnitType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrderableUnitFactorRate(OrderableUnitFactorRateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OrganizationDepartment(OrganizationDepartmentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OriginalContractingSystemId(OriginalContractingSystemIdtype):
    class Meta:
        name = "OriginalContractingSystemID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OriginalJobId(OriginalJobIdtype):
    class Meta:
        name = "OriginalJobID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OtherConditionsIndicator(OtherConditionsIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OtherControlActions(OtherControlActionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OtherInstruction(OtherInstructionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OtherName(OtherNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OutstandingQuantity(OutstandingQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OutstandingReason(OutstandingReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OversupplyQuantity(OversupplyQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class OwnerTypeCode(OwnerTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackLevelCode(PackLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackQuantity(PackQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackSizeNumeric(PackSizeNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackageLevelCode(PackageLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackagingDangerLevelCode(PackagingDangerLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackagingType(PackagingTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackagingTypeCode(PackagingTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackingCriteriaCode(PackingCriteriaCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PackingMaterial(PackingMaterialType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaidAmount(PaidAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaidCashAmount(PaidCashAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaidDate(PaidDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaidTime(PaidTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ParentDocumentId(ParentDocumentIdtype):
    class Meta:
        name = "ParentDocumentID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ParentDocumentLineReferenceId(ParentDocumentLineReferenceIdtype):
    class Meta:
        name = "ParentDocumentLineReferenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ParentDocumentTypeCode(ParentDocumentTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ParentDocumentVersionId(ParentDocumentVersionIdtype):
    class Meta:
        name = "ParentDocumentVersionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PartPresentationCode(PartPresentationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PartecipationPercent(PartecipationPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PartialDeliveryIndicator(PartialDeliveryIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ParticipantId(ParticipantIdtype):
    class Meta:
        name = "ParticipantID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ParticipationPercent(ParticipationPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PartyCapacityAmount(PartyCapacityAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PartyType(PartyTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PartyTypeCode(PartyTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PassengerQuantity(PassengerQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Password(PasswordType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PayPerView(PayPerViewType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PayableAlternativeAmount(PayableAlternativeAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PayableAmount(PayableAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PayableRoundingAmount(PayableRoundingAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PayerReference(PayerReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentAlternativeCurrencyCode(PaymentAlternativeCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentChannelCode(PaymentChannelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentCurrencyCode(PaymentCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentDescription(PaymentDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentDueDate(PaymentDueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentFrequencyCode(PaymentFrequencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentId(PaymentIdtype):
    class Meta:
        name = "PaymentID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentMeansCode(PaymentMeansCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentMeansDescription(PaymentMeansDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentMeansId(PaymentMeansIdtype):
    class Meta:
        name = "PaymentMeansID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentNote(PaymentNoteType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentOrderReference(PaymentOrderReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentPercent(PaymentPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentPlatformId(PaymentPlatformIdtype):
    class Meta:
        name = "PaymentPlatformID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentPurposeCode(PaymentPurposeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentRailId(PaymentRailIdtype):
    class Meta:
        name = "PaymentRailID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentTerminalId(PaymentTerminalIdtype):
    class Meta:
        name = "PaymentTerminalID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PaymentTermsDetailsUri(PaymentTermsDetailsUritype):
    class Meta:
        name = "PaymentTermsDetailsURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PenaltyAmount(PenaltyAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PenaltySurchargePercent(PenaltySurchargePercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PerUnitAmount(PerUnitAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Percent(PercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PerformanceMetricTypeCode(PerformanceMetricTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PerformanceValueQuantity(PerformanceValueQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PerformingCarrierAssignedId(PerformingCarrierAssignedIdtype):
    class Meta:
        name = "PerformingCarrierAssignedID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PersonalSituation(PersonalSituationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PhoneNumber(PhoneNumberType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlacardEndorsement(PlacardEndorsementType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlacardNotation(PlacardNotationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlannedDate(PlannedDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlannedInspectionsDescription(PlannedInspectionsDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlannedOperationsDescription(PlannedOperationsDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlannedWorksDescription(PlannedWorksDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PlotIdentification(PlotIdentificationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PositionCode(PositionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PositionInPortId(PositionInPortIdtype):
    class Meta:
        name = "PositionInPortID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PostEventNotificationDurationMeasure(
    PostEventNotificationDurationMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PostalZone(PostalZoneType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Postbox(PostboxType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PowerIndicator(PowerIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreCarriageIndicator(PreCarriageIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreEventNotificationDurationMeasure(
    PreEventNotificationDurationMeasureType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreferenceCriterionCode(PreferenceCriterionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreferredLanguageLocaleCode(PreferredLanguageLocaleCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrepaidAmount(PrepaidAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrepaidIndicator(PrepaidIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrepaidPaymentReferenceId(PrepaidPaymentReferenceIdtype):
    class Meta:
        name = "PrepaidPaymentReferenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousCancellationReasonCode(PreviousCancellationReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousJobId(PreviousJobIdtype):
    class Meta:
        name = "PreviousJobID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousMeterQuantity(PreviousMeterQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousMeterReadingDate(PreviousMeterReadingDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousMeterReadingMethod(PreviousMeterReadingMethodType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousMeterReadingMethodCode(PreviousMeterReadingMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PreviousVersionId(PreviousVersionIdtype):
    class Meta:
        name = "PreviousVersionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PriceAmount(PriceAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PriceChangeReason(PriceChangeReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PriceEvaluationCode(PriceEvaluationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PriceRevisionFormulaDescription(PriceRevisionFormulaDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PriceType(PriceTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PriceTypeCode(PriceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PricingCurrencyCode(PricingCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PricingUpdateRequestIndicator(PricingUpdateRequestIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrimaryAccountNumberId(PrimaryAccountNumberIdtype):
    class Meta:
        name = "PrimaryAccountNumberID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrintQualifier(PrintQualifierType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Priority(PriorityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrivacyCode(PrivacyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrivatePartyIndicator(PrivatePartyIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrizeDescription(PrizeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PrizeIndicator(PrizeIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcedureCode(ProcedureCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcessDescription(ProcessDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcessReason(ProcessReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcessReasonCode(ProcessReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcessingTypeCode(ProcessingTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcurementSubTypeCode(ProcurementSubTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcurementType(ProcurementTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProcurementTypeCode(ProcurementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProductTraceId(ProductTraceIdtype):
    class Meta:
        name = "ProductTraceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProfileExecutionId(ProfileExecutionIdtype):
    class Meta:
        name = "ProfileExecutionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProfileId(ProfileIdtype):
    class Meta:
        name = "ProfileID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProfileStatusCode(ProfileStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProgressPercent(ProgressPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PromotionalEventTypeCode(PromotionalEventTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProperShippingName(ProperShippingNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PropertyGroupTypeCode(PropertyGroupTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProtocolId(ProtocolIdtype):
    class Meta:
        name = "ProtocolID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ProviderTypeCode(ProviderTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PublicPartyIndicator(PublicPartyIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PublishAwardIndicator(PublishAwardIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PurchaseDate(PurchaseDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PurchaseTime(PurchaseTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Purpose(PurposeType1):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PurposeCode(PurposeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PurposeType(PurposeTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class PurposeTypeCode(PurposeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class QualificationApplicationTypeCode(QualificationApplicationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class QualityControlCode(QualityControlCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Quantity(QuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class QuantityDiscrepancyCode(QuantityDiscrepancyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RadioCallSignId(RadioCallSignIdtype):
    class Meta:
        name = "RadioCallSignID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RailCarId(RailCarIdtype):
    class Meta:
        name = "RailCarID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Rank(RankType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RankCode(RankCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Rate(RateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RateOfTurnMeasure(RateOfTurnMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReasonCode(ReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceiptAdviceTypeCode(ReceiptAdviceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceivedDate(ReceivedDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceivedElectronicTenderQuantity(ReceivedElectronicTenderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceivedForeignTenderQuantity(ReceivedForeignTenderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceivedQuantity(ReceivedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceivedTenderQuantity(ReceivedTenderQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReceivedTime(ReceivedTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RecurringProcurementDescription(RecurringProcurementDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RecurringProcurementIndicator(RecurringProcurementIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RecyclabilityPercent(RecyclabilityPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RecycledContentPercent(RecycledContentPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Reference(ReferenceType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReferenceDate(ReferenceDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReferenceEventCode(ReferenceEventCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReferenceId(ReferenceIdtype):
    class Meta:
        name = "ReferenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReferenceTime(ReferenceTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReferencedConsignmentId(ReferencedConsignmentIdtype):
    class Meta:
        name = "ReferencedConsignmentID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReferencedDocumentInternalAddress(ReferencedDocumentInternalAddressType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RefrigeratedIndicator(RefrigeratedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RefrigerationOnIndicator(RefrigerationOnIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Region(RegionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegisteredDate(RegisteredDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegisteredTime(RegisteredTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegistrationDate(RegistrationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegistrationExpirationDate(RegistrationExpirationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegistrationId(RegistrationIdtype):
    class Meta:
        name = "RegistrationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegistrationName(RegistrationNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegistrationNationality(RegistrationNationalityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegistrationNationalityId(RegistrationNationalityIdtype):
    class Meta:
        name = "RegistrationNationalityID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RegulatoryDomain(RegulatoryDomainType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReinspectionRequiredIndicator(ReinspectionRequiredIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RejectActionCode(RejectActionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RejectReason(RejectReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RejectReasonCode(RejectReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RejectedQuantity(RejectedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RejectionNote(RejectionNoteType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReleaseId(ReleaseIdtype):
    class Meta:
        name = "ReleaseID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReliabilityPercent(ReliabilityPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Remarks(RemarksType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReminderSequenceNumeric(ReminderSequenceNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReminderTypeCode(ReminderTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RenewalsIndicator(RenewalsIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReplenishmentOwnerDescription(ReplenishmentOwnerDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReportType(ReportTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReportTypeCode(ReportTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReportedToMedicalOfficerIndicator(ReportedToMedicalOfficerIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RepresentationType(RepresentationTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RepresentationTypeCode(RepresentationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestDate(RequestDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestForQuotationLineId(RequestForQuotationLineIdtype):
    class Meta:
        name = "RequestForQuotationLineID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestTime(RequestTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestedDeliveryDate(RequestedDeliveryDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestedDespatchDate(RequestedDespatchDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestedDespatchTime(RequestedDespatchTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestedInvoiceCurrencyCode(RequestedInvoiceCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequestedPublicationDate(RequestedPublicationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredCurriculaCode(RequiredCurriculaCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredCurriculaIndicator(RequiredCurriculaIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredCustomsId(RequiredCustomsIdtype):
    class Meta:
        name = "RequiredCustomsID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredDeliveryDate(RequiredDeliveryDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredDeliveryTime(RequiredDeliveryTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredFeeAmount(RequiredFeeAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RequiredResponseMessageLevelCode(RequiredResponseMessageLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResidenceType(ResidenceTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResidenceTypeCode(ResidenceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResidentOccupantsNumeric(ResidentOccupantsNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Resolution(ResolutionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResolutionCode(ResolutionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResolutionDate(ResolutionDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResolutionTime(ResolutionTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResourceOriginDescription(ResourceOriginDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResourceTypeCode(ResourceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Response(ResponseType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseAmount(ResponseAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseBinaryObject(ResponseBinaryObjectType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseCode(ResponseCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseDate(ResponseDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseId(ResponseIdtype):
    class Meta:
        name = "ResponseID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseIndicator(ResponseIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseMeasure(ResponseMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseNumeric(ResponseNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseQuantity(ResponseQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseTime(ResponseTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ResponseUri(ResponseUritype):
    class Meta:
        name = "ResponseURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RetailEventName(RetailEventNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RetailEventStatusCode(RetailEventStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RetainedOnBoardMeasure(RetainedOnBoardMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReturnabilityIndicator(ReturnabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReturnableMaterialIndicator(ReturnableMaterialIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ReturnableQuantity(ReturnableQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RevisedForecastLineId(RevisedForecastLineIdtype):
    class Meta:
        name = "RevisedForecastLineID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RevisionDate(RevisionDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RevisionStatusCode(RevisionStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RevisionTime(RevisionTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RoamingPartnerName(RoamingPartnerNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RoleCode(RoleCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RoleDescription(RoleDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Room(RoomType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class RoundingAmount(RoundingAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SmesuitableIndicator(SmesuitableIndicatorType):
    class Meta:
        name = "SMESuitableIndicator"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SsponBoardIndicator(SsponBoardIndicatorType):
    class Meta:
        name = "SSPOnBoardIndicator"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SspsecurityMeasuresAppliedIndicator(
    SspsecurityMeasuresAppliedIndicatorType
):
    class Meta:
        name = "SSPSecurityMeasuresAppliedIndicator"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SalesOrderId(SalesOrderIdtype):
    class Meta:
        name = "SalesOrderID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SalesOrderLineId(SalesOrderLineIdtype):
    class Meta:
        name = "SalesOrderLineID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SalinityMeasure(SalinityMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SanitaryMeasureTypeCode(SanitaryMeasureTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SanitaryMeasuresAppliedIndicator(SanitaryMeasuresAppliedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SaturdayAvailabilityIndicator(SaturdayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SchemaUri(SchemaUritype):
    class Meta:
        name = "SchemaURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SchemeUri(SchemeUritype):
    class Meta:
        name = "SchemeURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ScoreNumeric(ScoreNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ScoringSystemCode(ScoringSystemCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SeaHeightMeasure(SeaHeightMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SealIssuerTypeCode(SealIssuerTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SealStatusCode(SealStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SealingPartyType(SealingPartyTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SecurityClassificationCode(SecurityClassificationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SecurityId(SecurityIdtype):
    class Meta:
        name = "SecurityID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SecurityLevelCode(SecurityLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SegregatedBallastMeasure(SegregatedBallastMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SellerEventId(SellerEventIdtype):
    class Meta:
        name = "SellerEventID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SequenceId(SequenceIdtype):
    class Meta:
        name = "SequenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SequenceNumberId(SequenceNumberIdtype):
    class Meta:
        name = "SequenceNumberID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SequenceNumeric(SequenceNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SerialId(SerialIdtype):
    class Meta:
        name = "SerialID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SerialNumberId(SerialNumberIdtype):
    class Meta:
        name = "SerialNumberID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceInformationPreferenceCode(ServiceInformationPreferenceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceLevelCode(ServiceLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceName(ServiceNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceNumberCalled(ServiceNumberCalledType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceProviderPartyIndicator(ServiceProviderPartyIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceType(ServiceTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ServiceTypeCode(ServiceTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SettlementDiscountAmount(SettlementDiscountAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SettlementDiscountPercent(SettlementDiscountPercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SharesNumberQuantity(SharesNumberQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShipConfigurationCode(ShipConfigurationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShipmentStageType(ShipmentStageTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShipmentStageTypeCode(ShipmentStageTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShippingMarks(ShippingMarksType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShippingOrderId(ShippingOrderIdtype):
    class Meta:
        name = "ShippingOrderID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShippingPriorityLevelCode(ShippingPriorityLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShipsRequirements(ShipsRequirementsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShortQuantity(ShortQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ShortageActionCode(ShortageActionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SickAnimalDescription(SickAnimalDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SickAnimalOnBoardIndicator(SickAnimalOnBoardIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SignatureId(SignatureIdtype):
    class Meta:
        name = "SignatureID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SignatureMethod(SignatureMethodType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SizeTypeCode(SizeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SocialMediaTypeCode(SocialMediaTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SoleProprietorshipIndicator(SoleProprietorshipIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SourceCurrencyBaseRate(SourceCurrencyBaseRateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SourceCurrencyCode(SourceCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SourceForecastIssueDate(SourceForecastIssueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SourceForecastIssueTime(SourceForecastIssueTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SourceValueMeasure(SourceValueMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecialFormDescription(SpecialFormDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecialInstructions(SpecialInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecialSecurityIndicator(SpecialSecurityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecialServiceInstructions(SpecialServiceInstructionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecialTerms(SpecialTermsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecialTransportRequirements(SpecialTransportRequirementsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecificationId(SpecificationIdtype):
    class Meta:
        name = "SpecificationID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpecificationTypeCode(SpecificationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SpeedOverGroundMeasure(SpeedOverGroundMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SplitConsignmentIndicator(SplitConsignmentIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StartDate(StartDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StartTime(StartTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StatementTypeCode(StatementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Status(StatusType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StatusAvailableIndicator(StatusAvailableIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StatusCode(StatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StatusReason(StatusReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StatusReasonCode(StatusReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StillIllIndicator(StillIllIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StillOnBoardIndicator(StillOnBoardIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StowagePositionId(StowagePositionIdtype):
    class Meta:
        name = "StowagePositionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StowawayDescription(StowawayDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StowawaysFoundOnBoardIndicator(StowawaysFoundOnBoardIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class StreetName(StreetNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubTypeCode(SubTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubTypeDescription(SubTypeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubcontractingConditionsCode(SubcontractingConditionsCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Subject(SubjectType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubjectCode(SubjectCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubmissionDate(SubmissionDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubmissionDueDate(SubmissionDueDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubmissionMethodCode(SubmissionMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubscriberId(SubscriberIdtype):
    class Meta:
        name = "SubscriberID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubscriberType(SubscriberTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubscriberTypeCode(SubscriberTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SubstitutionStatusCode(SubstitutionStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SuccessiveSequenceId(SuccessiveSequenceIdtype):
    class Meta:
        name = "SuccessiveSequenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SummaryDescription(SummaryDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SundayAvailabilityIndicator(SundayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SupplierAssignedAccountId(SupplierAssignedAccountIdtype):
    class Meta:
        name = "SupplierAssignedAccountID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SupplyChainActivityTypeCode(SupplyChainActivityTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class SupplyTypeCode(SupplyTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TankId(TankIdtype):
    class Meta:
        name = "TankID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TankTypeCode(TankTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TanksExchangedQuantity(TanksExchangedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TanksInBallastQuantity(TanksInBallastQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TanksNotExchangedQuantity(TanksNotExchangedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TareWeightMeasure(TareWeightMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TargetCurrencyBaseRate(TargetCurrencyBaseRateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TargetCurrencyCode(TargetCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TargetInventoryQuantity(TargetInventoryQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TargetServicePercent(TargetServicePercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TariffClassCode(TariffClassCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TariffCode(TariffCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TariffDescription(TariffDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxAmount(TaxAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxCurrencyCode(TaxCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxEnergyAmount(TaxEnergyAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxEnergyBalanceAmount(TaxEnergyBalanceAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxEnergyOnAccountAmount(TaxEnergyOnAccountAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxEvidenceIndicator(TaxEvidenceIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxExclusiveAmount(TaxExclusiveAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxExemptionReason(TaxExemptionReasonType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxExemptionReasonCode(TaxExemptionReasonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxIncludedIndicator(TaxIncludedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxInclusiveAmount(TaxInclusiveAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxInclusiveLineExtensionAmount(TaxInclusiveLineExtensionAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxInclusivePriceAmount(TaxInclusivePriceAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxLevelCode(TaxLevelCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxPointDate(TaxPointDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxTypeCode(TaxTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TaxableAmount(TaxableAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TechnicalCommitteeDescription(TechnicalCommitteeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TechnicalName(TechnicalNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCall(TelecommunicationsServiceCallType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCallCode(TelecommunicationsServiceCallCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCategory(TelecommunicationsServiceCategoryType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsServiceCategoryCode(
    TelecommunicationsServiceCategoryCodeType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsSupplyType(TelecommunicationsSupplyTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TelecommunicationsSupplyTypeCode(TelecommunicationsSupplyTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Telefax(TelefaxType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Telephone(TelephoneType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TenderEnvelopeId(TenderEnvelopeIdtype):
    class Meta:
        name = "TenderEnvelopeID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TenderEnvelopeTypeCode(TenderEnvelopeTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TenderLanguageLocaleCode(TenderLanguageLocaleCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TenderResultCode(TenderResultCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TenderTypeCode(TenderTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TendererRequirementTypeCode(TendererRequirementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TendererRoleCode(TendererRoleCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TerminatedIndicator(TerminatedIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TestIndicator(TestIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TestMethod(TestMethodType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Text(TextType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ThirdPartyPayerIndicator(ThirdPartyPayerIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ThresholdAmount(ThresholdAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ThresholdQuantity(ThresholdQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ThresholdValueComparisonCode(ThresholdValueComparisonCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ThursdayAvailabilityIndicator(ThursdayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TierRange(TierRangeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TierRatePercent(TierRatePercentType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimeAmount(TimeAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimeBasisCode(TimeBasisCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimeDeltaDaysQuantity(TimeDeltaDaysQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimeFrequencyCode(TimeFrequencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimezoneOffset(TimezoneOffsetType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimingComplaint(TimingComplaintType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TimingComplaintCode(TimingComplaintCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Title(TitleType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ToBeDeliveredMeasure(ToBeDeliveredMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ToOrderIndicator(ToOrderIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalAmount(TotalAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalBalanceAmount(TotalBalanceAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalBallastTanksOnBoardQuantity(TotalBallastTanksOnBoardQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalBallastWaterCapacityMeasure(TotalBallastWaterCapacityMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalBallastWaterOnBoardMeasure(TotalBallastWaterOnBoardMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalConsumedQuantity(TotalConsumedQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalCreditAmount(TotalCreditAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalDeadPersonQuantity(TotalDeadPersonQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalDebitAmount(TotalDebitAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalDeliveredQuantity(TotalDeliveredQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalGoodsItemQuantity(TotalGoodsItemQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalIllPersonQuantity(TotalIllPersonQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalInvoiceAmount(TotalInvoiceAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalMeteredQuantity(TotalMeteredQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalPackageQuantity(TotalPackageQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalPackagesQuantity(TotalPackagesQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalPaymentAmount(TotalPaymentAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalTaskAmount(TotalTaskAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalTaxAmount(TotalTaxAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TotalTransportHandlingUnitQuantity(
    TotalTransportHandlingUnitQuantityType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TraceId(TraceIdtype):
    class Meta:
        name = "TraceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TrackingDeviceCode(TrackingDeviceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TrackingId(TrackingIdtype):
    class Meta:
        name = "TrackingID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TradeItemPackingLabelingTypeCode(TradeItemPackingLabelingTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TradeServiceCode(TradeServiceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TradingRestrictions(TradingRestrictionsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TrailerLicensePlateId(TrailerLicensePlateIdtype):
    class Meta:
        name = "TrailerLicensePlateID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TrainId(TrainIdtype):
    class Meta:
        name = "TrainID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransactionCurrencyTaxAmount(TransactionCurrencyTaxAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransactionDate(TransactionDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransactionId(TransactionIdtype):
    class Meta:
        name = "TransactionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransactionTime(TransactionTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransitDescription(TransitDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransitDirectionCode(TransitDirectionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TranslationTypeCode(TranslationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportAuthorizationCode(TransportAuthorizationCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportEmergencyCardCode(TransportEmergencyCardCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportEquipmentTypeCode(TransportEquipmentTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportEventTypeCode(TransportEventTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportExecutionPlanReferenceId(TransportExecutionPlanReferenceIdtype):
    class Meta:
        name = "TransportExecutionPlanReferenceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportExecutionStatusCode(TransportExecutionStatusCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportHandlingUnitTypeCode(TransportHandlingUnitTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportIndexNumeric(TransportIndexNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportMeansTypeCode(TransportMeansTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportModeCode(TransportModeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportServiceCode(TransportServiceCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportServiceProviderRemarks(TransportServiceProviderRemarksType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportServiceProviderSpecialTerms(
    TransportServiceProviderSpecialTermsType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportUserRemarks(TransportUserRemarksType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportUserSpecialTerms(TransportUserSpecialTermsType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportationServiceDescription(TransportationServiceDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportationServiceDetailsUri(TransportationServiceDetailsUritype):
    class Meta:
        name = "TransportationServiceDetailsURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TransportationStatusTypeCode(TransportationStatusTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TreatmentPathwayCode(TreatmentPathwayCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TuesdayAvailabilityIndicator(TuesdayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TunnelRestrictionCode(TunnelRestrictionCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TypeCode(TypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class TypeId(TypeIdtype):
    class Meta:
        name = "TypeID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UblversionId(UblversionIdtype):
    class Meta:
        name = "UBLVersionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Undgcode(UndgcodeType):
    class Meta:
        name = "UNDGCode"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UnpackingGroup(UnpackingGroupType):
    class Meta:
        name = "UNPackingGroup"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UnpackingGroupCode(UnpackingGroupCodeType):
    class Meta:
        name = "UNPackingGroupCode"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Uri(Uritype):
    class Meta:
        name = "URI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Uuid(Uuidtype):
    class Meta:
        name = "UUID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UnknownPriceIndicator(UnknownPriceIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UpperOrangeHazardPlacardId(UpperOrangeHazardPlacardIdtype):
    class Meta:
        name = "UpperOrangeHazardPlacardID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UrgencyCode(UrgencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class UtilityStatementTypeCode(UtilityStatementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidIsscindicator(ValidIsscindicatorType):
    class Meta:
        name = "ValidISSCIndicator"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidSanitationCertificateOnBoardIndicator(
    ValidSanitationCertificateOnBoardIndicatorType
):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidateProcess(ValidateProcessType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidateTool(ValidateToolType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidateToolVersion(ValidateToolVersionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidatedCriterionPropertyId(ValidatedCriterionPropertyIdtype):
    class Meta:
        name = "ValidatedCriterionPropertyID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidationDate(ValidationDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidationResultCode(ValidationResultCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidationTime(ValidationTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidatorId(ValidatorIdtype):
    class Meta:
        name = "ValidatorID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValidityStartDate(ValidityStartDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Value(ValueType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueAmount(ValueAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueBaseMeasure(ValueBaseMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueCurrencyCode(ValueCurrencyCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueDataTypeCode(ValueDataTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueFactorNumeric(ValueFactorNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueMeasure(ValueMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueQualifier(ValueQualifierType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueQuantity(ValueQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class ValueUnitCode(ValueUnitCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VarianceQuantity(VarianceQuantityType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VariantConstraintCode(VariantConstraintCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VariantConstraintIndicator(VariantConstraintIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VariantId(VariantIdtype):
    class Meta:
        name = "VariantID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VersionId(VersionIdtype):
    class Meta:
        name = "VersionID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VesselId(VesselIdtype):
    class Meta:
        name = "VesselID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VesselName(VesselNameType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VisitDate(VisitDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class VolumeMeasure(VolumeMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WarrantyInformation(WarrantyInformationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WasteMeasure(WasteMeasureType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WasteMovementTypeCode(WasteMovementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WasteNotificationTypeCode(WasteNotificationTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WasteTypeCode(WasteTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WasteTypeDescription(WasteTypeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WaybillTypeCode(WaybillTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WebSiteTypeCode(WebSiteTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WebsiteUri(WebsiteUritype):
    class Meta:
        name = "WebsiteURI"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WednesdayAvailabilityIndicator(WednesdayAvailabilityIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeekDayCode(WeekDayCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeighingDate(WeighingDateType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeighingDeviceId(WeighingDeviceIdtype):
    class Meta:
        name = "WeighingDeviceID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeighingDeviceType(WeighingDeviceTypeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeighingMethodCode(WeighingMethodCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeighingTime(WeighingTimeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Weight(WeightType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeightNumeric(WeightNumericType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeightScoringMethodologyNote(WeightScoringMethodologyNoteType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeightStatementTypeCode(WeightStatementTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeightingAlgorithmCode(WeightingAlgorithmCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeightingConsiderationDescription(WeightingConsiderationDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WeightingTypeCode(WeightingTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WithdrawOfferIndicator(WithdrawOfferIndicatorType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WithholdingTaxTotalAmount(WithholdingTaxTotalAmountType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WorkItemDescription(WorkItemDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WorkItemId(WorkItemIdtype):
    class Meta:
        name = "WorkItemID"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WorkPhase(WorkPhaseType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WorkPhaseCode(WorkPhaseCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WorkTypeCode(WorkTypeCodeType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class WorkTypeDescription(WorkTypeDescriptionType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"


@dataclass(frozen=True, kw_only=True)
class Xpath(XpathType):
    class Meta:
        name = "XPath"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"
