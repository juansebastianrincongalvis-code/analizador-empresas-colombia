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


def valor_presente_flujos(flujos, tasa):
    """Calcula el valor presente de varios flujos
    Flujos: lista con el flujo de cada periodo, empezando en el periodo 1
    tasa: tasa por periodo en decimal (12% = 0.12)
    """
    total = 0
    for periodo, flujo in enumerate(flujos, start=1):
        total = total + valor_presente(flujo, tasa, periodo)
    return total


