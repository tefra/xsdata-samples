from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_table_column import CtTableColumn
from ooxml.models.ct_table_columns import CtTableColumns
from ooxml.models.ct_table_style_info import CtTableStyleInfo
from ooxml.models.table import Table


obj = Table(
    auto_filter=CtAutoFilter(
        ref='A17:C19'
    ),
    table_columns=CtTableColumns(
        table_column=[
            CtTableColumn(
                id=1,
                name='a'
            ),
            CtTableColumn(
                id=2,
                name='b'
            ),
            CtTableColumn(
                id=3,
                name='c'
            ),
        ],
        count=3
    ),
    table_style_info=CtTableStyleInfo(
        name='TableStyleMedium2',
        show_first_column=False,
        show_last_column=False,
        show_row_stripes=True,
        show_column_stripes=False
    ),
    id=1,
    name='Table1',
    display_name='Table1',
    ref='A17:C19',
    totals_row_shown=False
)
