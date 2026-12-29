from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_table_column import CtTableColumn
from ooxml.models.ct_table_columns import CtTableColumns
from ooxml.models.ct_table_style_info import CtTableStyleInfo
from ooxml.models.table import Table


obj = Table(
    auto_filter=CtAutoFilter(
        ref='A30:B34'
    ),
    table_columns=CtTableColumns(
        table_column=[
            CtTableColumn(
                id=1,
                name='Column1'
            ),
            CtTableColumn(
                id=2,
                name='Column2'
            ),
        ],
        count=2
    ),
    table_style_info=CtTableStyleInfo(
        name='TableStyleMedium9',
        show_first_column=False,
        show_last_column=False,
        show_row_stripes=True,
        show_column_stripes=False
    ),
    id=2,
    name='Table2',
    display_name='Table2',
    ref='A30:B34',
    totals_row_shown=False
)
