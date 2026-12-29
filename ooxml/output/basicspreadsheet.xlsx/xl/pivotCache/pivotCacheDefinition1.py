from ooxml.models.ct_cache_field import CtCacheField
from ooxml.models.ct_cache_fields import CtCacheFields
from ooxml.models.ct_cache_source import CtCacheSource
from ooxml.models.ct_number import CtNumber
from ooxml.models.ct_shared_items import CtSharedItems
from ooxml.models.ct_worksheet_source import CtWorksheetSource
from ooxml.models.pivot_cache_definition import PivotCacheDefinition
from ooxml.models.st_source_type_2 import StSourceType2


obj = PivotCacheDefinition(
    cache_source=CtCacheSource(
        worksheet_source_or_consolidation_or_ext_lst=CtWorksheetSource(
            ref='A1:C4',
            sheet='Sheet2'
        ),
        type_value=StSourceType2.WORKSHEET
    ),
    cache_fields=CtCacheFields(
        cache_field=[
            CtCacheField(
                shared_items=CtSharedItems(
                    contains_semi_mixed_types=False,
                    contains_string=False,
                    contains_number=True,
                    contains_integer=True,
                    min_value=1.0,
                    max_value=8.0
                ),
                name='a',
                num_fmt_id=0
            ),
            CtCacheField(
                shared_items=CtSharedItems(
                    choice=[
                        CtNumber(
                            v=2.0
                        ),
                        CtNumber(
                            v=4.0
                        ),
                        CtNumber(
                            v=7.0
                        ),
                    ],
                    contains_semi_mixed_types=False,
                    contains_string=False,
                    contains_number=True,
                    contains_integer=True,
                    min_value=2.0,
                    max_value=7.0,
                    count=3
                ),
                name='b',
                num_fmt_id=0
            ),
            CtCacheField(
                shared_items=CtSharedItems(
                    contains_semi_mixed_types=False,
                    contains_string=False,
                    contains_number=True,
                    contains_integer=True,
                    min_value=3.0,
                    max_value=6.0
                ),
                name='c',
                num_fmt_id=0
            ),
        ],
        count=3
    ),
    id='rId1',
    refreshed_by='Shiguang Dong',
    refreshed_date=39794.67324467593,
    created_version=3,
    refreshed_version=3,
    min_refreshable_version=3,
    record_count=3
)
