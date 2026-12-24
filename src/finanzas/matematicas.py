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


def tasa_periodica(nominal, periodos_por_anio):
    """Convierte tasa nominal anual en tasa periodica
    nominal: tasa nominal anual en decimal (24% = 0.24)
    """
    return nominal / periodos_por_anio


def efectiva_anual(i_periodica, periodos_por_anio):
    """recibe una tasa periodica proveniente de una tasa nominal y devuelve la tasa efectiva anual EA
    """
    return (1+i_periodica)**(periodos_por_anio)-1


def efectiva_a_periodica(ea, periodos_por_anio):
    """recibe una tasa efectiva anual y un numero de periodos y devuelve la tasa efectiva de cada periodo"""
    return (1+ea)**(1/periodos_por_anio)-1


def nominal_a_efectiva(nominal, periodos_por_anio):
    """Recibe una tasa nominal y un numero de periodos y devuelve la tasa efectiva anual EA"""
    i = tasa_periodica(nominal, periodos_por_anio)
    return efectiva_anual(i, periodos_por_anio)



