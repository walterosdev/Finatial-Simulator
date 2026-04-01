from services.simulador import SimuladorFinanciero
from utils.cache import Cache
from ui.app_ui import AppUI

def main():
    cache = Cache()
    simulador = SimuladorFinanciero(cache)
    app = AppUI(simulador)
    app.run()

if __name__ == "__main__":
    main()