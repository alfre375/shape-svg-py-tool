import math as maths
class distance:
    value: float = None

    def setMetres(metres: float):
        value = metres

    def setMillimetres(millimetres: float):
        value = millimetres / 1000

    def setCentimetres(cm: float):
        value = cm / 100

    def setDecimetres(dm: float):
        value = dm / 10

    def setDecametres(Dm: float):
        value = Dm * 10

    def setHectometres(hm: float):
        value = hm * 100

    def setKilometres(km: float):
        value = km * 1000

class angle:
    value: float = None

    def setRadians(rad: float):
        value = rad

    def setGradians(grad: float):
        value = grad * maths.pi / 200

    def setTurns(turn: float):
        value = turn * maths.pi * 2

    def setDegrees(deg: float):
        value = deg * maths.pi / 180