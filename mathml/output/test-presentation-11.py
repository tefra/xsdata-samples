from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import MoAttributesMaxsize
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow


obj = Math(
    choice=[
        Mrow(
            choice=[
                Mo(
                    maxsize='1em',
                    content=[
                        '(',
                    ]
                ),
                Mi(
                    mathsize='5pt',
                    content=[
                        'x',
                    ]
                ),
                Mo(
                    maxsize=MoAttributesMaxsize.INFINITY,
                    content=[
                        ')',
                    ]
                ),
            ]
        ),
    ]
)
