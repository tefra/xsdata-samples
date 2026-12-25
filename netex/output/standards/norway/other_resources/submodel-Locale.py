from decimal import Decimal
from netex.models.language_usage_structure import LanguageUsageStructure
from netex.models.language_use_enumeration import LanguageUseEnumeration
from netex.models.locale import Locale
from netex.models.locale_structure import LocaleStructure


obj = Locale(
    time_zone_offset=Decimal(2),
    time_zone='Moscow',
    summer_time_zone_offset=Decimal(2),
    summer_time_zone='Moscow',
    default_language='ru-RU',
    languages=LocaleStructure.Languages(
        language_usage=[
            LanguageUsageStructure(
                language='he-IL',
                language_use=[
                    LanguageUseEnumeration.READ,
                ]
            ),
            LanguageUsageStructure(
                language='en-AU',
                language_use=[
                    LanguageUseEnumeration.UNDERSTOOD,
                ]
            ),
        ]
    )
)
