from ooxml.models.calc_chain import CalcChain
from ooxml.models.ct_calc_cell import CtCalcCell


obj = CalcChain(
    c=[
        CtCalcCell(
            r='B10',
            i=2,
            l=True
        ),
        CtCalcCell(
            r='C9',
            i=1
        ),
    ]
)
