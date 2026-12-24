from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class CollisionTypeEnum1(StrEnum):
    COLLISION_WITH_ANIMAL = "collisionWithAnimal"
    COLLISION_WITH_OBSTACLE = "collisionWithObstacle"
    COLLISION_WITH_PERSON = "collisionWithPerson"
    HEAD_ON_COLLISION = "headOnCollision"
    HEAD_ON_OR_SIDE_COLLISION = "headOnOrSideCollision"
    MULTIPLE_VEHICLE_COLLISION = "multipleVehicleCollision"
    REAR_COLLISION = "rearCollision"
    SIDE_COLLISION = "sideCollision"
    EXTENDED = "_extended"
