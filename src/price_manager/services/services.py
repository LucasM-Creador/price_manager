
from typing import List, Optional
import datetime

from price_manager.entities.entities import (
  Categoria, Proveedor, Moneda, TipoCotizacion,
  Precio, Producto, CotizacionDolar, Stock
)
from price_manager.repositories.repositories import (
  RepositorioBase, RepositorioCategoria, RepositorioProveedor,
  RepositorioMoneda, RepositorioTipoCotizacion,
  RepositorioProducto, RepositorioStock, RepositorioCotizacionDolar
)

class ServicioBase:
    """Clase base para servicios genéricos para ABM."""
    def __init__(self, repositorio: RepositorioBase):
        self._repositorio = repositorio

    def crear(self, entidad) -> object:
        return self._repositorio.crear(entidad)

    def obtener(self, id: int) -> object:
        entidad = self._repositorio.leer_por_id(id)
        if not entidad:
            raise ValueError(f"La entidad con ID {id} no fue encontrada.")
        return entidad

    def listar_todos(self) -> List[object]:
        return self._repositorio.leer_todos()

    def actualizar(self, entidad: object) -> object:
        return self._repositorio.actualizar(entidad)

    def eliminar(self, id: int) -> bool:
        if not self._repositorio.eliminar(id):
            raise ValueError(f"La entidad con ID {id} no existe y no pudo ser eliminada.")
        return True

class ServicioCategoria(ServicioBase): pass
class ServicioProveedor(ServicioBase): pass
class ServicioMoneda(ServicioBase): pass
class ServicioTipoCotizacion(ServicioBase): pass

class ServicioProducto(ServicioBase):
    def __init__(self, repositorio: RepositorioBase, # Changed IRepositorio[Producto] to RepositorioBase
                 servicio_categoria: ServicioCategoria,
                 servicio_proveedor: ServicioProveedor):
        super().__init__(repositorio)
        self._servicio_categoria = servicio_categoria
        self._servicio_proveedor = servicio_proveedor

    def crear(self, producto: Producto) -> Producto:
        # Validar que la categoría y el proveedor existan
        self._servicio_categoria.obtener(producto.categoria.id)
        self._servicio_proveedor.obtener(producto.proveedor.id)
        return super().crear(producto)

    def obtener(self, id: int) -> Producto:
        return super().obtener(id)

    def listar_todos(self) -> List[Producto]:
        return super().listar_todos()

    def actualizar(self, producto: Producto) -> Producto:
        # Validar que la categoría y el proveedor existan antes de actualizar
        self._servicio_categoria.obtener(producto.categoria.id)
        self._servicio_proveedor.obtener(producto.proveedor.id)
        return super().actualizar(producto)

    def eliminar(self, id: int) -> bool:
        return super().eliminar(id)


class ServicioStock:
    def __init__(self, repositorio: RepositorioStock, servicio_producto: ServicioProducto):
        self._repositorio = repositorio
        self._servicio_producto = servicio_producto

    def registrar_movimiento(self, producto_id: int, cantidad_movimiento: int) -> Stock:
        # Verificar que el producto exista
        producto = self._servicio_producto.obtener(producto_id)

        stock_existente = self._repositorio.leer_por_producto(producto_id)

        if stock_existente:
            nueva_cantidad = stock_existente.cantidad + cantidad_movimiento
            if nueva_cantidad < 0:
                raise ValueError("No hay suficiente stock para realizar este movimiento.")
            stock_existente.cantidad = nueva_cantidad
            return self._repositorio.actualizar(stock_existente)
        else:
            if cantidad_movimiento < 0:
                raise ValueError("No se puede decrementar stock de un producto sin registro inicial.")
            # Using product_id as stock ID for simplicity based on `leer_por_producto`
            new_stock_id = producto_id
            # Default almacen name if not specified for initial creation
            nuevo_stock = Stock(id=new_stock_id, producto=producto, almacen="Almacen Principal", cantidad=cantidad_movimiento)
            return self._repositorio.crear(nuevo_stock)


    def obtener_stock(self, producto_id: int) -> int:
        stock = self._repositorio.leer_por_producto(producto_id)
        if not stock:
            return 0 # Return 0 if no stock entry is found for the product
        return stock.cantidad

    def eliminar_stock(self, producto_id: int) -> bool:
        if not self._repositorio.eliminar(producto_id):
            raise ValueError(f"No se encontró stock para el producto con ID {producto_id} para eliminar.")
        return True

    def listar_stock(self) -> List[Stock]:
        """Retorna todos los registros de stock."""
        return self._repositorio.leer_todos()

    def obtener_por_producto(self, producto_id: int) -> Optional[Stock]:
        """Retorna el registro de stock de un producto, o None si no existe."""
        return self._repositorio.leer_por_producto(producto_id)


class ServicioCotizacionDolar:
    def __init__(self, repositorio: RepositorioCotizacionDolar, servicio_tipo_cotizacion: ServicioTipoCotizacion):
        self._repositorio = repositorio
        self._servicio_tipo_cotizacion = servicio_tipo_cotizacion

    def registrar_cotizacion(self, cotizacion: CotizacionDolar) -> CotizacionDolar:
        # Validar que el tipo de cotización exista
        self._servicio_tipo_cotizacion.obtener(cotizacion.tipo.id)
        # Check if cotizacion already exists for this type and date. If so, update it.
        existing_cotizacion = self._repositorio.leer_por_tipo_y_fecha(cotizacion.tipo.id, cotizacion.fecha)
        if existing_cotizacion:
            # If it exists, update its value (the cotizacion object already has the new value)
            return self._repositorio.actualizar(cotizacion)
        else:
            return self._repositorio.crear(cotizacion)

    def obtener_cotizacion_actual(self, tipo_id: int) -> Optional[CotizacionDolar]:
        self._servicio_tipo_cotizacion.obtener(tipo_id) # Check if type exists
        historico = self._repositorio.leer_historico_por_tipo(tipo_id)
        if not historico:
            return None
        return max(historico, key=lambda c: c.fecha)

    def obtener_historico(self, tipo_id: int) -> List[CotizacionDolar]:
        self._servicio_tipo_cotizacion.obtener(tipo_id) # Check if type exists
        return self._repositorio.leer_historico_por_tipo(tipo_id)

    def actualizar_cotizacion(self, cotizacion: CotizacionDolar) -> CotizacionDolar:
        self._servicio_tipo_cotizacion.obtener(cotizacion.tipo.id)
        return self._repositorio.actualizar(cotizacion)

    def eliminar_cotizacion(self, tipo_id: int, fecha: datetime.date) -> bool:
        if not self._repositorio.eliminar(tipo_id, fecha):
            raise ValueError(f"No se encontró la cotización para el tipo {tipo_id} en la fecha {fecha} para eliminar.")
        return True
    def obtener_tipos_disponibles(self) -> List[TipoCotizacion]:
        return self._servicio_tipo_cotizacion.listar_todos()
