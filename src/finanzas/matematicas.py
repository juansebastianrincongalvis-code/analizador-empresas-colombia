"""Funciones de matematicas financieras."""

def valor_futuro(vp, tasa, periodos):
    """calcula el valor futuro con interes compuesto

    vp: valor presente(lo que inviertes hoy)
    tasa: tasa por periodo, en decimal (1% = 0.01)
    periodos: numero de periodos
    """
    return vp * (1 + tasa) ** periodos

def valor_presente(vf, tasa, periodos):
    """calcula valor presente
    vf: lo que recibiras en el futuro
    tasa: tasa de interes en decimal
    periodos: numero de periodos
    """
    return vf / (1 + tasa) ** periodos



