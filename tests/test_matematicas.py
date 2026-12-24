
from src.finanzas.matematicas import valor_futuro, valor_presente, valor_presente_flujos, tasa_periodica, efectiva_anual, nominal_a_efectiva, efectiva_a_periodica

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
    
def test_tasa_periodica():
    ## 0.24, 12 y debe dar 0.02
    resultado = tasa_periodica(0.24, 12)
    assert abs(resultado - 0.02) < 0.0001
    
    
def test_efectiva_anual():
    ## 0.02, 12 y debe dar 0.268242
    resultado = efectiva_anual(0.02, 12)
    assert abs(resultado - 0.268242) < 0.0001
    
    
def test_efectiva_a_periodica():
    ## 0.18, 12 y debe dar 0.013888
    resultado = efectiva_a_periodica(0.18, 12)
    assert abs(resultado - 0.013888) < 0.0001
    
    
def test_nominal_a_efectiva():
    ## 0.24, 12 y debe dar 0.268242
    resultado = nominal_a_efectiva(0.24, 12)
    assert abs(resultado - 0.268242) < 0.0001
    
    
def test_nominal_a_efectiva():
    ## 0.22, 12 y debe dar 0.243597
    resultado = nominal_a_efectiva(0.22, 12)
    assert abs(resultado - 0.243597) < 0.0001
    
    
def test_nominal_a_efectiva():
    ## 0.096, 4 y debe dar 0.099512
    resultado1 = nominal_a_efectiva(0.096, 4)
    assert abs(resultado1 - 0.099512) < 0.0001
    
    resultado2 = nominal_a_efectiva(0.22, 12)
    assert abs(resultado2 - 0.243597) < 0.0001
    
    resultado3 = nominal_a_efectiva(0.24, 12)
    assert abs(resultado3 - 0.268242) < 0.0001


if __name__=="__main__":
    test_valor_presente()
    test_valor_futuro()
    test_valor_presente_flujos()
    test_tasa_periodica()
    test_efectiva_a_periodica()
    test_efectiva_anual()
    test_nominal_a_efectiva()
    print("Todas las pruebas pasaron")
    
    
    








