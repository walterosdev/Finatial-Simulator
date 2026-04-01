class SimuladorFinanciero:
    def __init__(self, cache):
        self.cache = cache

    def calcular(self, simulacion):
        key = (
            simulacion.ingresos,
            simulacion.gastos,
            simulacion.tasa,
            simulacion.años
        )

        resultado_cache = self.cache.get(key)
        if resultado_cache:
            return resultado_cache, True

        resultado = simulacion.ingresos

        for _ in range(simulacion.años):
            resultado = resultado * (1 + simulacion.tasa) - simulacion.gastos

        self.cache.set(key, resultado)
        return resultado, False