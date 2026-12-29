from ooxml.models.ct_cache_field import CtCacheField
from ooxml.models.ct_cache_fields import CtCacheFields
from ooxml.models.ct_cache_source import CtCacheSource
from ooxml.models.ct_extension_3 import CtExtension3
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_shared_items import CtSharedItems
from ooxml.models.ct_worksheet_source import CtWorksheetSource
from ooxml.models.pivot_cache_definition import PivotCacheDefinition
from ooxml.models.st_source_type_2 import StSourceType2
from xsdata.formats.dataclass.models.generics import AnyElement


obj = PivotCacheDefinition(
    cache_source=CtCacheSource(
        worksheet_source_or_consolidation_or_ext_lst=CtWorksheetSource(
            ref='D5:E8',
            sheet='Sheet1'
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
                    min_value=7.0,
                    max_value=777.0
                ),
                name='67',
                num_fmt_id=0
            ),
            CtCacheField(
                shared_items=CtSharedItems(
                    contains_semi_mixed_types=False,
                    contains_string=False,
                    contains_number=True,
                    contains_integer=True,
                    min_value=7.0,
                    max_value=756.0
                ),
                name='7',
                num_fmt_id=0
            ),
        ],
        count=2
    ),
    ext_lst=CtExtensionList3(
        ext=[
            CtExtension3(
                any_element=AnyElement(
                    qname='{http://schemas.microsoft.com/office/spreadsheetml/2009/9/main}pivotCacheDefinition',
                    text=''
                ),
                uri='{725AE2AE-9491-48be-B2B4-4EB974FC3084}'
            ),
        ]
    ),
    id='rId1',
    refreshed_by='Lio Li',
    refreshed_date=40074.497685069444,
    created_version=4,
    refreshed_version=4,
    min_refreshable_version=3,
    record_count=3
)
