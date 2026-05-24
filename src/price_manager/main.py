
import sys
import os

# Importar funciones de preload_data para generación y carga de CSVs
from price_manager.preload_data.preload_data import GenerarArchivosCSV, load_data_from_csv

from price_manager.repositories.repositories import (
  RepositorioCategoria, RepositorioProveedor, RepositorioMoneda,
  RepositorioTipoCotizacion, RepositorioProducto, RepositorioStock,
  RepositorioCotizacionDolar
)
from price_manager.services.services import (
  ServicioCategoria, ServicioProveedor, ServicioMoneda,
  ServicioTipoCotizacion, ServicioProducto, ServicioStock,
  ServicioCotizacionDolar
)
from price_manager.ui.console import ConsoleUI

def main(import_default_data: bool = False): # Añadimos el parámetro para controlar la carga

  # 1. Inicialización de Repositorios
  repo_cat = RepositorioCategoria()
  repo_prov = RepositorioProveedor()
  repo_mon = RepositorioMoneda()
  repo_tipo_cot = RepositorioTipoCotizacion()
  repo_prod = RepositorioProducto()
  repo_stock = RepositorioStock()
  repo_cot = RepositorioCotizacionDolar()

  # 2. Inicialización de Servicios
  srv_cat = ServicioCategoria(repo_cat)
  srv_prov = ServicioProveedor(repo_prov)
  srv_mon = ServicioMoneda(repo_mon)
  srv_tipo_cot = ServicioTipoCotizacion(repo_tipo_cot)
  srv_prod = ServicioProducto(repo_prod, srv_cat, srv_prov)
  srv_stock = ServicioStock(repo_stock, srv_prod)
  srv_cot = ServicioCotizacionDolar(repo_cot, srv_tipo_cot)

  # 3. Lógica de precarga (Ejercicio 05)
  if import_default_data:
    load_data_from_csv(srv_cat, srv_prov, srv_mon, srv_tipo_cot, srv_prod, srv_stock, srv_cot)

  # 4. Lanzamiento de la Interfaz de Usuario
  ui = ConsoleUI(srv_prod, srv_cat, srv_stock, srv_cot,srv_prov,srv_mon)

  try:
    ui.menu_principal()
  except KeyboardInterrupt:
    print("\n[Sistema] Programa finalizado por el usuario.")
  except Exception as e:
    print(f"\n[Error Crítico] Ocurrió un problema inesperado: {e}")

if __name__ == "__main__":
  # Por defecto cargamos los datos de los CSV generados
  main(import_default_data=True)
