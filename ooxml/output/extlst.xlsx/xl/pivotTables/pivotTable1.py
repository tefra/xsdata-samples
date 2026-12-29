from ooxml.models.ct_extension_3 import CtExtension3
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_location import CtLocation
from ooxml.models.ct_pivot_field import CtPivotField
from ooxml.models.ct_pivot_fields import CtPivotFields
from ooxml.models.ct_pivot_table_style import CtPivotTableStyle
from ooxml.models.pivot_table_definition import PivotTableDefinition
from xsdata.formats.dataclass.models.generics import AnyElement


obj = PivotTableDefinition(
    location=CtLocation(
        ref='A1:C18',
        first_header_row=1,
        first_data_row=1,
        first_data_col=0
    ),
    pivot_fields=CtPivotFields(
        pivot_field=[
            CtPivotField(
                show_all=False
            ),
            CtPivotField(
                show_all=False
            ),
        ],
        count=2
    ),
    pivot_table_style_info=CtPivotTableStyle(
        name='PivotStyleLight16',
        show_row_headers=True,
        show_col_headers=True,
        show_row_stripes=False,
        show_col_stripes=False,
        show_last_column=True
    ),
    ext_lst=CtExtensionList3(
        ext=[
            CtExtension3(
                any_element=AnyElement(
                    qname='{http://schemas.microsoft.com/office/spreadsheetml/2009/9/main}pivotTableDefinition',
                    text='',
                    attributes={
                        'hideValuesRow': '1',
                    }
                ),
                uri='{962EF5D1-5CA2-4c93-8EF4-DBF5C05439D2}'
            ),
        ]
    ),
    name='PivotTable1',
    cache_id=2,
    apply_number_formats=False,
    apply_border_formats=False,
    apply_font_formats=False,
    apply_pattern_formats=False,
    apply_alignment_formats=False,
    apply_width_height_formats=True,
    data_caption='Values',
    updated_version=4,
    min_refreshable_version=3,
    use_auto_formatting=True,
    item_print_titles=True,
    created_version=4,
    indent=0,
    outline=True,
    outline_data=True,
    multiple_field_filters=False
)
