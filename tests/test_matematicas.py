
from src.finanzas.matematicas import valor_futuro, valor_presente, valor_presente_flujos

def test_valor_futuro():
    # Ejercicio1: $5.000.000 al 1% mensual por 24 meses
    resultado = valor_futuro(5000000,0.01, 24)
    assert abs (resultado - 6_348_673.24) < 0.01


    # Ejercicio 3: $10.000.000 asl 13% anual por 1 año
    resultado = valor_futuro(10000000, 0.13, 1)
    assert abs (resultado - 11_300_000) < 0.01


def test_valor_presente():
    #Ejercicio 2: $20.000.000 al 12% en 3 años
    resultado = valor_presente(20_000_000, 0.12, 3)
    assert abs(resultado - 14_235_604.96) < 0.01


    #Ejercicio 3: $11.500.000 en 1 año al 13%
    resultado = valor_presente(11_500_000, 0.13, 1)
    assert abs(resultado - 10_176_991.15) < 0.01


def test_valor_presente_flujos():
    # Flujos = [3000000, 4000000, 5000000] con tasa de 12% -> 9.426.248,18
    flujos = [3_000_000, 4_000_000, 5_000_000]
    resultado = valor_presente_flujos(flujos, 0.12)
    assert abs(resultado - 9_426_248.18) < 0.01

if __name__=="__main__":
    test_valor_presente()
    test_valor_futuro()
    test_valor_presente_flujos()
    print("Todas las pruebas pasaron")







