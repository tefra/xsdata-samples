from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mstyle


obj = Math(
    choice=[
        Mstyle(
            choice=[
                Mi(
                    content=[
                        'x',
                    ]
                ),
                Mo(
                    content=[
                        '=',
                    ]
                ),
                Mn(
                    content=[
                        '2',
                    ]
                ),
            ],
            veryverythinmathspace='2pt',
            thickmathspace='1em'
        ),
    ]
)
