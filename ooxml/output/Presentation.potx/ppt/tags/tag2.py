from ooxml.models.ct_string_tag import CtStringTag
from ooxml.models.tag_lst import TagLst


obj = TagLst(
    tag=[
        CtStringTag(
            name='STYLE',
            val='VCT_Marker'
        ),
        CtStringTag(
            name='DATE',
            val='17.09.2014 15:43:11'
        ),
        CtStringTag(
            name='VCT-TEMPLATE',
            val='Presentation.potx'
        ),
        CtStringTag(
            name='VCTMASTER',
            val='Office Theme'
        ),
        CtStringTag(
            name='VCTORDER',
            val='1'
        ),
    ]
)
