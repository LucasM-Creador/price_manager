

import abc
import datetime
from typing import TypeVar, Generic, Optional, List, Dict, Tuple

from price_manager.entities.entities import (
  EntidadBase, Categoria, Proveedor, Moneda,
  TipoCotizacion, Precio, Producto, CotizacionDolar, Stock
)
T = TypeVar('T', bound=EntidadBase)


class IRepositorio(abc.ABC, Generic[T]):
  """Interfaz para repositorios que manejan entidades con operaciones CRUD básicas."""

  @abc.abstractmethod
  def crear(self, entidad: T) -> T:
    """Crea una nueva entidad en el repositorio.

    Args:
        entidad (T): La entidad a crear.

    Returns:
        T: La entidad creada.

    Raises:
        ValueError: Si ya existe una entidad con el mismo ID.
    """
    pass

  @abc.abstractmethod
  def leer_por_id(self, id: int) -> Optional[T]:
    """Lee una entidad del repositorio por su ID.

    Args:
        id (int): El ID de la entidad a leer.

    Returns:
        Optional[T]: La entidad si se encuentra, None en caso contrario.
    """
    pass

  @abc.abstractmethod
  def leer_todos(self) -> List[T]:
    """Lee todas las entidades del repositorio.

    Returns:
        List[T]: Una lista de todas las entidades.
    """
    pass

  @abc.abstractmethod
  def actualizar(self, entidad: T) -> T:
    """Actualiza una entidad existente en el repositorio.

    Args:
        entidad (T): La entidad a actualizar (debe tener un ID existente).

    Returns:
        T: La entidad actualizada.

    Raises:
        ValueError: Si no se encuentra la entidad para actualizar.
    """
    pass

  @abc.abstractmethod
  def eliminar(self, id: int) -> bool:
    """Elimina una entidad del repositorio por su ID.

    Args:
        id (int): El ID de la entidad a eliminar.

    Returns:
        bool: True si la entidad fue eliminada, False si no se encontró.
    """
    pass


class IRepositorioStock(abc.ABC):
  """Interfaz para repositorios del tipo Stock."""

  @abc.abstractmethod
  def crear(self, stock: Stock) -> Stock:
    """Crea un nuevo registro de stock.

    Args:
        stock (Stock): El objeto Stock a crear.

    Returns:
        Stock: El objeto Stock creado.

    Raises:
        ValueError: Si ya existe un registro de stock para el mismo producto.
    """
    pass

  @abc.abstractmethod
  def leer_por_producto(self, producto_id: int) -> Optional['Stock']:
    """Lee un registro de stock por ID de producto.

    Args:
        producto_id (int): El ID del producto asociado al stock.

    Returns:
        Optional[Stock]: El objeto Stock si se encuentra, None en caso contrario.
    """
    pass

  @abc.abstractmethod
  def actualizar(self, stock: 'Stock') -> 'Stock':
    """Actualiza un registro de stock existente.

    Args:
        stock (Stock): El objeto Stock a actualizar (debe tener un producto_id existente).

    Returns:
        Stock: El objeto Stock actualizado.

    Raises:
        ValueError: Si no se encuentra el stock para actualizar.
    """
    pass

  @abc.abstractmethod
  def eliminar(self, producto_id: int) -> bool:
    """Elimina un registro de stock por ID de producto.

    Args:
        producto_id (int): El ID del producto asociado al stock a eliminar.

    Returns:
        bool: True si el stock fue eliminado, False si no se encontró.
    """
    pass


class IRepositorioCotizacionDolar(abc.ABC):
  """Interfaz para repositorios del tipo RepositorioCotizacionDolar."""

  @abc.abstractmethod
  def crear(self, cotizacion: 'CotizacionDolar') -> 'CotizacionDolar':
    """Crea una nueva cotización de dólar.

    Args:
        cotizacion (CotizacionDolar): El objeto CotizacionDolar a crear.

    Returns:
        CotizacionDolar: El objeto CotizacionDolar creado.

    Raises:
        ValueError: Si ya existe una cotización para el mismo tipo y fecha.
    """
    pass

  @abc.abstractmethod
  def leer_por_tipo_y_fecha(self, tipo_id: int, fecha: datetime.date) -> Optional['CotizacionDolar']:
    """Lee una cotización de dólar por tipo y fecha.

    Args:
        tipo_id (int): El ID del tipo de cotización (e.g., 'Oficial', 'Blue').
        fecha (datetime.date): La fecha de la cotización.

    Returns:
        Optional[CotizacionDolar]: La cotización si se encuentra, None en caso contrario.
    """
    pass

  @abc.abstractmethod
  def leer_historico_por_tipo(self, tipo_id: int) -> List['CotizacionDolar']:
    """Lee el histórico de cotizaciones para un tipo específico.

    Args:
        tipo_id (int): El ID del tipo de cotización.

    Returns:
        List[CotizacionDolar]: Una lista de cotizaciones históricas para el tipo dado.
    """
    pass

  @abc.abstractmethod
  def actualizar(self, cotizacion: 'CotizacionDolar') -> 'CotizacionDolar':
    """Actualiza una cotización de dólar existente.

    Args:
        cotizacion (CotizacionDolar): El objeto CotizacionDolar a actualizar.

    Returns:
        CotizacionDolar: El objeto CotizacionDolar actualizado.

    Raises:
        ValueError: Si no se encuentra la cotización para actualizar.
    """
    pass

  @abc.abstractmethod
  def eliminar(self, tipo_id: int, fecha: datetime.date) -> bool:
    """Elimina una cotización de dólar por tipo y fecha.

    Args:
        tipo_id (int): El ID del tipo de cotización.
        fecha (datetime.date): La fecha de la cotización a eliminar.

    Returns:
        bool: True si la cotización fue eliminada, False si no se encontró.
    """
    pass

class RepositorioBase(IRepositorio[T]):
  """Implementación de un repositorio genérico para entidades con ID."""
  def __init__(self):
    self._entidades: Dict[int, T] = {}
    self._proximo_id = 1

  def crear(self, entidad: T) -> T:
    if entidad.id == 0:
      entidad.id = self._proximo_id
      self._proximo_id += 1
    elif entidad.id >= self._proximo_id:
      self._proximo_id = entidad.id + 1

    if entidad.id in self._entidades:
      raise ValueError(f"Ya existe una entidad con ID {entidad.id}")
    self._entidades[entidad.id] = entidad
    return entidad

  def leer_por_id(self, id: int) -> Optional[T]:
    return self._entidades.get(id)

  def leer_todos(self) -> List[T]:
    return list(self._entidades.values())

  def actualizar(self, entidad: T) -> T:
    if entidad.id not in self._entidades:
      raise ValueError(f"No se encontró la entidad con ID {entidad.id} para actualizar.")
    self._entidades[entidad.id] = entidad
    return entidad

  def eliminar(self, id: int) -> bool:
    if id in self._entidades:
      del self._entidades[id]
      return True
    return False

class RepositorioCategoria(RepositorioBase[Categoria]): pass
class RepositorioProveedor(RepositorioBase[Proveedor]): pass
class RepositorioMoneda(RepositorioBase[Moneda]): pass
class RepositorioTipoCotizacion(RepositorioBase[TipoCotizacion]): pass
class RepositorioProducto(RepositorioBase[Producto]): pass

class RepositorioStock(IRepositorioStock):
  """Implementación de un repositorio específico para la clase Stock."""
  def __init__(self):
    self._stock_por_producto: Dict[int, Stock] = {}

  def crear(self, stock: Stock) -> Stock:
    if stock.producto.id in self._stock_por_producto:
      raise ValueError(f"Ya existe stock para el producto con ID {stock.producto.id}")
    self._stock_por_producto[stock.producto.id] = stock
    return stock

  def leer_por_producto(self, producto_id: int) -> Optional[Stock]:
    return self._stock_por_producto.get(producto_id)

  def actualizar(self, stock: Stock) -> Stock:
    if stock.producto.id not in self._stock_por_producto:
      raise ValueError(f"No se encontró stock para el producto con ID {stock.producto.id} para actualizar.")
    self._stock_por_producto[stock.producto.id] = stock
    return stock

  def eliminar(self, producto_id: int) -> bool:
    if producto_id in self._stock_por_producto:
      del self._stock_por_producto[producto_id]
      return True
    return False

  def leer_todos(self) -> List[Stock]:
    """Devuelve todos los registros de stock."""
    return list(self._stock_por_producto.values())


class RepositorioCotizacionDolar(IRepositorioCotizacionDolar):
  """Implementación de un repositorio específico para la clase CotizacionDolar."""
  def __init__(self):
    # Key: (tipo_id, fecha)
    self._cotizaciones: Dict[Tuple[int, datetime.date], CotizacionDolar] = {}

  def crear(self, cotizacion: CotizacionDolar) -> CotizacionDolar:
    key = (cotizacion.tipo.id, cotizacion.fecha)
    if key in self._cotizaciones:
      raise ValueError(
        f"Ya existe una cotización para el tipo {cotizacion.tipo.nombre} "
        f"en la fecha {cotizacion.fecha}"
      )
    self._cotizaciones[key] = cotizacion
    return cotizacion

  def leer_por_tipo_y_fecha(self, tipo_id: int, fecha: datetime.date) -> Optional[CotizacionDolar]:
    return self._cotizaciones.get((tipo_id, fecha))

  def leer_historico_por_tipo(self, tipo_id: int) -> List[CotizacionDolar]:
    historico = [
      cot for (t_id, _), cot in self._cotizaciones.items()
      if t_id == tipo_id
    ]
    return sorted(historico, key=lambda c: c.fecha) # Sort by date

  def actualizar(self, cotizacion: CotizacionDolar) -> CotizacionDolar:
    key = (cotizacion.tipo.id, cotizacion.fecha)
    if key not in self._cotizaciones:
      raise ValueError(
        f"No se encontró la cotización para el tipo {cotizacion.tipo.nombre} "
        f"en la fecha {cotizacion.fecha} para actualizar."
      )
    self._cotizaciones[key] = cotizacion
    return cotizacion

  def eliminar(self, tipo_id: int, fecha: datetime.date) -> bool:
    key = (tipo_id, fecha)
    if key in self._cotizaciones:
      del self._cotizaciones[key]
      return True
    return False
