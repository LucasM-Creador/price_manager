

import abc
from datetime import date

class EntidadBase(abc.ABC):
  def __init__(self, id: int = 0) -> None:
    if id < 0:
      raise ValueError("El ID debe ser un entero no negativo.")
    self._id = id

  @property
  def id(self) -> int:
    return self._id

  @id.setter
  def id(self, valor: int) -> None:
    if self._id != 0:
      raise ValueError("El ID ya ha sido asignado y no puede cambiarse.")
    if valor <= 0:
      raise ValueError("El nuevo ID debe ser un entero positivo.")
    self._id = valor

class Categoria(EntidadBase): # Inherit from EntidadBase
  """Define el rubro de los productos. Ej: Periféricos, Hardware."""

  def __init__(self, nombre: str, id: int = 0) -> None:
    super().__init__(id) # Call parent constructor
    self.nombre = nombre

  @property
  def nombre(self) -> str:
    """Retorna el nombre de la categoría."""
    return self.__nombre

  @nombre.setter
  def nombre(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("El nombre de la categoría no puede estar vacío.")
    self.__nombre = valor.strip()

  def __repr__(self) -> str:
    return f"Categoria(id={self.id}, nombre='{self.__nombre}')" # Use self.id now


class Proveedor(EntidadBase): # Inherit from EntidadBase
  """Entidad que provee la mercadería. Registra nombre y contacto."""

  def __init__(self, nombre: str, contacto: str, id: int = 0) -> None:
    super().__init__(id)
    self.nombre = nombre
    self.contacto = contacto

  @property
  def nombre(self) -> str:
    """Retorna el nombre del proveedor."""
    return self.__nombre

  @nombre.setter
  def nombre(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("El nombre del proveedor no puede estar vacío.")
    self.__nombre = valor.strip()

  @property
  def contacto(self) -> str:
    """Retorna la vía de contacto del proveedor."""
    return self.__contacto

  @contacto.setter
  def contacto(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("El contacto no puede estar vacío.")
    self.__contacto = valor.strip()

  def __repr__(self) -> str:
    return (
      f"Proveedor(id={self.id}, nombre='{self.__nombre}', "
      f"contacto='{self.__contacto}')"
    )


class Moneda(EntidadBase): # Inherit from EntidadBase
  """Representa una moneda del sistema. Ej: Peso Argentino, Dólar."""

  def __init__(self, nombre: str, id: int = 0) -> None:
    super().__init__(id)
    self.nombre = nombre

  @property
  def nombre(self) -> str:
    """Retorna el nombre de la moneda."""
    return self.__nombre

  @nombre.setter
  def nombre(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("El nombre de la moneda no puede estar vacío.")
    self.__nombre = valor.strip()

  def __repr__(self) -> str:
    return f"Moneda(id={self.id}, nombre='{self.__nombre}')"


class TipoCotizacion(EntidadBase): # Inherit from EntidadBase
  """Representa un tipo de cotización. Ej: Dólar Blue, Dólar Oficial."""

  def __init__(self, nombre: str, id: int = 0) -> None:
    super().__init__(id)
    self.nombre = nombre

  @property
  def nombre(self) -> str:
    """Retorna el nombre del tipo de cotización."""
    return self.__nombre

  @nombre.setter
  def nombre(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError(
        "El nombre del tipo de cotización no puede estar vacío."
      )
    self.__nombre = valor.strip()

  def __repr__(self) -> str:
    return f"TipoCotizacion(id={self.id}, nombre='{self.__nombre}')"


class Precio:
  """Precio de un producto: valor, moneda y fecha de actualización."""

  def __init__(self, valor: float, moneda: Moneda, fecha: date) -> None:
    """
    Args:
        valor (float): Valor monetario, no puede ser negativo.
        moneda (Moneda): Instancia de Moneda asociada.
        fecha (date): Fecha de última actualización.

    Raises:
        ValueError: Si el valor es negativo.
        TypeError: Si moneda no es una instancia de Moneda.
    """
    self.valor = valor
    self.moneda = moneda
    self.fecha = fecha

  @property
  def valor(self) -> float:
    """Retorna el valor monetario."""
    return self.__valor

  @valor.setter
  def valor(self, valor: float) -> None:
    if valor < 0:
      raise ValueError("El valor del precio no puede ser negativo.")
    self.__valor = float(valor)

  @property
  def moneda(self) -> Moneda:
    """Retorna la moneda asociada."""
    return self.__moneda

  @moneda.setter
  def moneda(self, valor: Moneda) -> None:
    if not isinstance(valor, Moneda):
      raise TypeError("moneda debe ser una instancia de Moneda.")
    self.__moneda = valor

  @property
  def fecha(self) -> date:
    """Retorna la fecha de última actualización."""
    return self.__fecha

  @fecha.setter
  def fecha(self, valor: date) -> None:
    if not isinstance(valor, date):
      raise TypeError("fecha debe ser un objeto date.")
    self.__fecha = valor

  def __repr__(self) -> str:
    return (
      f"Precio(valor={self.__valor}, moneda={self.__moneda}, "
      f"fecha={self.__fecha})"
    )


class CotizacionDolar:
  """Cotización diaria del dólar para un tipo específico."""

  def __init__(
    self,
    valor: float,
    fecha: date,
    tipo: TipoCotizacion
  ) -> None:
    """
    Args:
        valor (float): Cotización del dólar, siempre positivo.
        fecha (date): Fecha de la cotización.
        tipo (TipoCotizacion): Instancia de TipoCotizacion asociada.

    Raises:
        ValueError: Si el valor no es positivo.
        TypeError: Si tipo no es una instancia de TipoCotizacion.
    """
    self.valor = valor
    self.fecha = fecha
    self.tipo = tipo

  @property
  def valor(self) -> float:
    """Retorna el valor de la cotización."""
    return self.__valor

  @valor.setter
  def valor(self, valor: float) -> None:
    if valor <= 0:
      raise ValueError("El valor de la cotización debe ser positivo.")
    self.__valor = float(valor)

  @property
  def fecha(self) -> date:
    """Retorna la fecha de la cotización."""
    return self.__fecha

  @fecha.setter
  def fecha(self, valor: date) -> None:
    if not isinstance(valor, date):
      raise TypeError("fecha debe ser un objeto date.")
    self.__fecha = valor

  @property
  def tipo(self) -> TipoCotizacion:
    """Retorna el tipo de cotización."""
    return self.__tipo

  @tipo.setter
  def tipo(self, valor: TipoCotizacion) -> None:
    if not isinstance(valor, TipoCotizacion):
      raise TypeError("tipo debe ser una instancia de TipoCotizacion.")
    self.__tipo = valor

  def __repr__(self) -> str:
    return (
      f"CotizacionDolar(valor={self.__valor}, "
      f"fecha={self.__fecha}, tipo={self.__tipo})"
    )


class Producto(EntidadBase): # Inherit from EntidadBase
  """Centro del sistema. Asocia precio, categoría y proveedor."""

  def __init__(
    self,
    nombre: str,
    descripcion: str,
    precio: Precio,
    categoria: Categoria,
    proveedor: Proveedor,
    id: int = 0
  ) -> None:
    super().__init__(id)
    self.nombre = nombre
    self.descripcion = descripcion
    self.precio = precio
    self.categoria = categoria
    self.proveedor = proveedor

  @property
  def nombre(self) -> str:
    """Retorna el nombre del producto."""
    return self.__nombre

  @nombre.setter
  def nombre(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("El nombre del producto no puede estar vacío.")
    self.__nombre = valor.strip()

  @property
  def descripcion(self) -> str:
    """Retorna la descripción del producto."""
    return self.__descripcion

  @descripcion.setter
  def descripcion(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("La descripción no puede estar vacía.")
    self.__descripcion = valor.strip()

  @property
  def precio(self) -> Precio:
    """Retorna la instancia de Precio asociada."""
    return self.__precio

  @precio.setter
  def precio(self, valor: Precio) -> None:
    if not isinstance(valor, Precio):
      raise TypeError("precio debe ser una instancia de Precio.")
    self.__precio = valor

  @property
  def categoria(self) -> Categoria:
    """Retorna la instancia de Categoria asociada."""
    return self.__categoria

  @categoria.setter
  def categoria(self, valor: Categoria) -> None:
    if not isinstance(valor, Categoria):
      raise TypeError("categoria debe ser una instancia de Categoria.")
    self.__categoria = valor

  @property
  def proveedor(self) -> Proveedor:
    """Retorna la instancia de Proveedor asociada."""
    return self.__proveedor

  @proveedor.setter
  def proveedor(self, valor: Proveedor) -> None:
    if not isinstance(valor, Proveedor):
      raise TypeError("proveedor debe ser una instancia de Proveedor.")
    self.__proveedor = valor

  def __repr__(self) -> str:
    return (
      f"Producto(id={self.id}, nombre='{self.__nombre}', "
      f"precio={self.__precio}, categoria={self.__categoria}, "
      f"proveedor={self.__proveedor})")


class Stock(EntidadBase): # Inherit from EntidadBase
  """Vincula un Producto con un almacén e indica la cantidad disponible."""

  def __init__(
    self,
    producto: Producto,
    almacen: str,
    cantidad: int,
    id: int = 0
  ) -> None:
    super().__init__(id)
    self.producto = producto
    self.almacen = almacen
    self.cantidad = cantidad

  @property
  def producto(self) -> Producto:
    """Retorna el producto asociado al stock."""
    return self.__producto

  @producto.setter
  def producto(self, valor: Producto) -> None:
    if not isinstance(valor, Producto):
      raise TypeError("producto debe ser una instancia de Producto.")
    self.__producto = valor

  @property
  def almacen(self) -> str:
    """Retorna el nombre del almacén."""
    return self.__almacen

  @almacen.setter
  def almacen(self, valor: str) -> None:
    if not valor or not valor.strip():
      raise ValueError("El nombre del almacén no puede estar vacío.")
    self.__almacen = valor.strip()

  @property
  def cantidad(self) -> int:
    """Retorna la cantidad disponible en stock."""
    return self.__cantidad

  @cantidad.setter
  def cantidad(self, valor: int) -> None:
    if valor < 0:
      raise ValueError("La cantidad en stock no puede ser negativa.")
    self.__cantidad = int(valor)

  def __repr__(self) -> str:
    return (
      f"Stock(id={self.id}, producto='{self.__producto.nombre}', "
      f"almacen='{self.__almacen}', cantidad={self.__cantidad})")
