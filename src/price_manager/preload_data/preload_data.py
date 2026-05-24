
import os
import datetime
import csv

from price_manager.services.services import (
  ServicioCategoria, ServicioProveedor, ServicioMoneda,
  ServicioTipoCotizacion, ServicioProducto, ServicioStock,
  ServicioCotizacionDolar
)
from price_manager.entities.entities import (
  Categoria, Proveedor, Moneda, TipoCotizacion,
  Precio, Producto, CotizacionDolar, Stock
)

# Path donde se van a crear los archivos csv
MIGRATIONS_CSV_PATH = "price_manager/migrations/csv"

def GenerarArchivoCategorias():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "categorias.csv")
    with open(file_path, "w") as f:
        f.write("id,nombre\n1,Procesadores\n2,Placas de Video\n3,Almacenamiento\n4,Memorias RAM\n5,Monitores\n6,Perifericos\n7,Fuentes de Poder\n8,Gabinetes\n9,Refrigeracion\n10,Conectividad")
    print(f"Archivo generado: {file_path}")

def GenerarArchivoProveedores():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "proveedores.csv")
    with open(file_path, "w") as f:
        f.write("id,nombre,contacto\n1,TechDistri,ventas@techdistri.com\n2,GlobalHard,info@globalhard.ar\n3,MayoristaIT,contacto@mayoristait.com\n4,ImportadoraA,ventas@importadora.ar\n5,DigitalLogics,soporte@digitallogics.com\n6,MegaSystem,ventas@megasystem.ar\n7,LogisticsPC,info@logisticspc.com\n8,SouthTech,ventas@southtech.ar\n9,NordicHardware,contacto@nordic.com\n10,AlphaComponents,info@alphacomp.ar")
    print(f"Archivo generado: {file_path}")

def GenerarArchivoMonedas():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "monedas.csv")
    with open(file_path, "w") as f:
        f.write("id,nombre\n1,ARS\n2,USD\n3,EUR\n4,BRL\n5,CLP\n6,UYU\n7,PYG\n8,MXN\n9,GBP\n10,CNY")
    print(f"Archivo generado: {file_path}")

def GenerarArchivoTipoCotizaciones():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "tipo_cotizaciones.csv")
    content = "id,nombre\n"
    with open(file_path, "w") as f:
        f.write("id,nombre\n1,Oficial\n2,Blue\n3,Bolsa\n4,CCL\n5,Cripto\n6,Tarjeta\n7,Mayorista\n8,Solidario\n9,MEP\n10,Turista")
    print(f"Archivo generado: {file_path}")

def GenerarArchivoProductos():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "productos.csv")
    content = "id,nombre,descripcion,precio_valor,precio_moneda_id,precio_fecha,categoria_id,proveedor_id\n"
    today = datetime.date.today().isoformat()
    for i in range(1, 11):
        product_name = f"Producto {i}"
        description = f"Descripción del producto {i}"
        price_value = 100.0 * i
        moneda_id = (i % 3) + 1  # Cycle through 3 currencies (assuming 3 are defined)
        categoria_id = (i % 5) + 1 # Cycle through 5 categories (assuming 5 are defined)
        proveedor_id = (i % 4) + 1 # Cycle through 4 providers (assuming 4 are defined)
        content += f"{i},{product_name},{description},{price_value},{moneda_id},{today},{categoria_id},{proveedor_id}\n"
    with open(file_path, "w") as f:
        f.write("id,nombre,descripcion,precio_valor,precio_fecha,moneda_id,categoria_id,proveedor_id\n101,Monitor 24 IPS,Full HD 75Hz,195000.0,2026-04-20,1,5,1\n102,Teclado Mecanico,Switch Blue RGB,48000.0,2026-04-20,1,6,2\n103,Mouse Gaming,12000 DPI,28000.0,2026-04-20,1,6,3\n104,SSD 1TB NVMe,Lectura 3500MB/s,98.0,2026-04-20,2,3,4\n105,RAM 16GB DDR4,3200MHz CL16,55.0,2026-04-20,2,4,5\n106,Core i5 12400F,6 Nucleos 4.4GHz,180.0,2026-04-20,2,1,6\n107,RTX 4060 Ti,8GB GDDR6,450.0,2026-04-20,2,2,7\n108,Fuente 650W,80 Plus Bronze,95000.0,2026-04-20,1,7,8\n109,Gabinete ATX,Vidrio Templado,75000.0,2026-04-20,1,8,9\n110,Motherboard B550,Socket AM4,155000.0,2026-04-20,1,1,10")
    print(f"Archivo generado: {file_path}")

def GenerarArchivoCotizacionDolar():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "cotizaciones_dolar.csv")
    content = "valor,fecha,tipo_cotizacion_id\n"
    start_date = datetime.date(2023, 1, 1)
    for i in range(1, 11):
        cot_date = start_date + datetime.timedelta(days=i * 5) # Spread out dates
        value = round(100.0 + (i * 5.2), 2) # Vary value
        tipo_id = (i % 4) + 1 # Cycle through 4 types of cotization
        content += f"{value},{cot_date.isoformat()},{tipo_id}\n"
    with open(file_path, "w") as f:
        f.write("valor,fecha,tipo_id\n1150.0,2026-04-20,1\n1450.0,2026-04-20,2\n1420.0,2026-04-20,9\n1155.0,2026-04-21,1\n1465.0,2026-04-21,2\n1435.0,2026-04-21,9\n1160.0,2026-04-22,1\n1480.0,2026-04-22,2\n1440.0,2026-04-22,9\n1495.0,2026-04-22,5")
    print(f"Archivo generado: {file_path}")

def GenerarArchivoStock():
    file_path = os.path.join(MIGRATIONS_CSV_PATH, "stock.csv")
    content = "id,producto_id,almacen,cantidad\n"
    for i in range(1, 11):
        content += f"{i},{i},Almacen {(i % 3) + 1},{(i * 10) % 100 + 5}\n" # Quantity between 5 and 95
    with open(file_path, "w") as f:
        f.write("id,producto_id,almacen,cantidad\n1,101,Deposito Avellaneda,10\n2,102,Local Central,25\n3,103,Local Central,40\n4,104,Deposito Norte,15\n5,105,Deposito Avellaneda,50\n6,106,Local Central,8\n7,107,Local Central,5\n8,108,Deposito Norte,20\n9,109,Deposito Avellaneda,30\n10,110,Local Central,12")
    print(f"Archivo generado: {file_path}")

def GenerarArchivosCSV():
    os.makedirs(MIGRATIONS_CSV_PATH, exist_ok=True)
    GenerarArchivoCategorias()
    GenerarArchivoProveedores()
    GenerarArchivoMonedas()
    GenerarArchivoTipoCotizaciones()
    GenerarArchivoProductos()
    GenerarArchivoCotizacionDolar()
    GenerarArchivoStock()



def load_data_from_csv(
    srv_cat: ServicioCategoria,
    srv_prov: ServicioProveedor,
    srv_mon: ServicioMoneda,
    srv_tipo_cot: ServicioTipoCotizacion,
    srv_prod: ServicioProducto,
    srv_stock: ServicioStock,
    srv_cot: ServicioCotizacionDolar
) -> None:

    # 1. Cargar Monedas
    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "monedas.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                moneda = Moneda(id=int(row['id']), nombre=row['nombre'])
                srv_mon.crear(moneda)
    except Exception as e:
        print(f"\tError al cargar Monedas: {e}")

    # 2. Cargar Categorias
    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "categorias.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                categoria = Categoria(id=int(row['id']), nombre=row['nombre'])
                srv_cat.crear(categoria)
    except Exception as e:
        print(f"\t Error al cargar Categorías: {e}")

    # 3. Cargar Proveedores
    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "proveedores.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                proveedor = Proveedor(id=int(row['id']), nombre=row['nombre'], contacto=row['contacto'])
                srv_prov.crear(proveedor)
    except Exception as e:
        print(f"\t Error al cargar Proveedores: {e}")

    # 4. Cargar Tipos de Cotización
    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "tipo_cotizaciones.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                tipo_cotizacion = TipoCotizacion(id=int(row['id']), nombre=row['nombre'])
                srv_tipo_cot.crear(tipo_cotizacion)
    except Exception as e:
        print(f"\t Error al cargar Tipos de Cotización: {e}")

    # 5. Cargar Productos (depende de Categorias, Proveedores, Monedas)
    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "productos.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                categoria = srv_cat.obtener(int(row['categoria_id']))
                proveedor = srv_prov.obtener(int(row['proveedor_id']))
                moneda = srv_mon.obtener(int(row['moneda_id']))
                precio_fecha = datetime.date.fromisoformat(row['precio_fecha'])
                precio = Precio(
                    valor=float(row['precio_valor']),
                    moneda=moneda,
                    fecha=precio_fecha
                )
                producto = Producto(
                    id=int(row['id']),
                    nombre=row['nombre'],
                    descripcion=row['descripcion'] if row['descripcion'] else "",
                    precio=precio,
                    categoria=categoria,
                    proveedor=proveedor
                )
                srv_prod.crear(producto)
    except Exception as e:
        print(f"\t Error al cargar Productos: {e}")

    # 6. Cargar Cotizaciones Dólar (depende de TipoCotizacion)
    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "cotizaciones_dolar.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                tipo_cotizacion = srv_tipo_cot.obtener(int(row['tipo_id']))
                cot_fecha = datetime.date.fromisoformat(row['fecha'])
                cotizacion_dolar = CotizacionDolar(
                    valor=float(row['valor']),
                    fecha=cot_fecha,
                    tipo=tipo_cotizacion
                )
                srv_cot.registrar_cotizacion(cotizacion_dolar)
    except Exception as e:
        print(f"\t Error al cargar Cotizaciones Dólar: {e}")

    try:
        with open(os.path.join(MIGRATIONS_CSV_PATH, "stock.csv"), mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                product_id = int(row['producto_id'])
                cantidad = int(row['cantidad'])
                almacen_csv = row['almacen']

                producto_obj = srv_prod.obtener(product_id)

                existing_stock = srv_stock._repositorio.leer_por_producto(product_id)
                if existing_stock:
                    existing_stock.cantidad = cantidad # Sobreescribir cantidad en carga inicial
                    existing_stock.almacen = almacen_csv
                    srv_stock._repositorio.actualizar(existing_stock)
                else:
                    stock = Stock(id=int(row['id']), producto=producto_obj, almacen=almacen_csv, cantidad=cantidad)
                    srv_stock._repositorio.crear(stock)
    except Exception as e:
        print(f"\t Error al cargar Stock: {e}")
