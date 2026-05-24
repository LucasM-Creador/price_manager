

import os
from datetime import date
from typing import Any
from price_manager.entities.entities import Categoria, Precio, Producto, Proveedor, Moneda, CotizacionDolar

class ConsoleUI:
  """Clase responsable de la interacción con el usuario via consola."""

  def __init__(self, srv_prod, srv_cat, srv_stock, srv_cot,srv_prov,srv_mon):
    self.srv_prod = srv_prod
    self.srv_cat = srv_cat
    self.srv_stock = srv_stock
    self.srv_cot = srv_cot
    self.srv_prov = srv_prov
    self.srv_mon = srv_mon

  def limpiar_pantalla(self):
    os.system('cls' if os.name == 'nt' else 'clear')

  def mostrar_titulo(self, titulo: str):
    print(f"\n{'='*40}")
    print(f" {titulo.upper()} ".center(40, '='))
    print(f"{'='*40}\n")

  def menu_principal(self):
    while True:
      self.mostrar_titulo("Price Manager - Menú Principal")
      print("1. Gestionar Productos")
      print("2. Gestionar Categorías")
      print("3. Gestionar Proveedores")
      print("4. Gestionar Monedas")
      print("5. Gestionar Stock")
      print("6. Gestionar Cotizaciones del Dólar")
      print("0. Salir")

      opcion = input("\nSeleccione una opción: ")

      if opcion == "1": self.menu_productos()
      elif opcion == "2": self.menu_categorias()
      elif opcion == "3": self.menu_proveedores()
      elif opcion == "4": self.menu_monedas()
      elif opcion == "5": self.menu_stock()
      elif opcion == "6": self.menu_cotizaciones()
      elif opcion == "0": break
      else: input("Opción inválida. Enter para continuar...")

  def menu_productos(self):
    while True:
      self.limpiar_pantalla()
      self.mostrar_titulo("Gestión de Productos")
      print("1. Listar Productos")
      print("2. Nuevo Producto")
      print("3. Editar Producto")
      print("4. Eliminar Producto")
      print("0. Volver")

      op = input("\nOpción: ")

      if op == "1":
        self.mostrar_titulo("Lista de Productos")
        for p in self.srv_prod.listar_todos():
          print(f"ID: {p.id} | {p.nombre} | {p.precio.valor} {p.precio.moneda.nombre}")
        input("\nEnter para continuar...")

      elif op == "2":
        try:
          self.mostrar_titulo("Nuevo Producto")
          nom = input("Nombre: ")
          desc = input("Descripción: ")
          val = float(input("Precio (valor): "))
          print("------------------------------------")
          for m in self.srv_mon.listar_todos():
            print(f"ID: {m.id} | {m.nombre}")
          id_m = int(input("Ingrese el Tipo de Moneda: "))
          fechaPrecio = date.today()
          moneda = self.srv_mon.obtener(id_m)
          prec = Precio(val,moneda,fechaPrecio)
          print("------------------------------------")
          for proveedor in self.srv_prov.listar_todos():
            print(f"ID: {proveedor.id} | {proveedor.nombre} | {proveedor.contacto}")
          id_prov = int(input("Ingrese el Proveedor: "))
          prov = self.srv_prov.obtener(id_prov)
          print("------------------------------------")
          for c in self.srv_cat.listar_todos():
            print(f"ID: {c.id} | {c.nombre}")
          id_cat = int(input("Ingrese la Categoría: "))
          cat = self.srv_cat.obtener(id_cat)

          producto = Producto(
            nombre=nom,
            descripcion=desc,
            precio=prec,
            categoria=cat,
            proveedor=prov
          )
          p_creado = self.srv_prod.crear(producto)

          print(f"\n[Sistema] Producto creado con ID: {p_creado.id}")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "3":
        try:
          self.mostrar_titulo("Actualizar Producto")
          id_p = int(input("Ingrese el ID del Producto: "))
          p = self.srv_prod.obtener(id_p)

          print("---------------------------------")
          print(f"ID: {p.id} | {p.nombre} | {p.precio.valor} {p.precio.moneda.nombre}")

          print("---------------------------------")
          nom = input("Nuevo Nombre: ")
          desc = input("Nueva Descripción: ")
          val = float(input("Nuevo Precio (valor): "))
          print("------------------------------------")
          for m in self.srv_mon.listar_todos():
            print(f"ID: {m.id} | {m.nombre}")
          id_m = int(input("Ingrese el nuevo Tipo de Moneda: "))
          fechaPrecio = date.today()
          moneda = self.srv_mon.obtener(id_m)
          prec = Precio(val,moneda,fechaPrecio)
          print("------------------------------------")
          for proveedor in self.srv_prov.listar_todos():
            print(f"ID: {proveedor.id} | {proveedor.nombre} | {proveedor.contacto}")
          id_prov = int(input("Ingrese el Proveedor: "))
          prov = self.srv_prov.obtener(id_prov)
          print("------------------------------------")
          for c in self.srv_cat.listar_todos():
            print(f"ID: {c.id} | {c.nombre}")
          id_cat = int(input("Ingrese la Categoría: "))
          cat = self.srv_cat.obtener(id_cat)
          productoAct = Producto(
            id=id_p,
            nombre=nom,
            descripcion=desc,
            precio=prec,
            categoria=cat,
            proveedor=prov
          )

          self.srv_prod.actualizar(productoAct)

          print("\n[Sistema] Producto Actualizado")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "4":
        try:
          self.mostrar_titulo("Eliminar Producto")
          id_prod = int(input("Ingrese el ID del Producto: "))

          producto = self.srv_prod.obtener(id_prod)
          print("\n---------------------------------")
          print(f"ID: {producto.id} | {producto.nombre}")
          print("---------------------------------")
          opcion = input("Esta seguro que desea eliminar el registro? 1-SI  2-NO ")
          if(opcion == "1"):
            self.srv_prod.eliminar(producto.id)
            print("\n[Sistema] Producto Eliminado")

          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "0": break
      else: input("Opción inválida. Enter para continuar...")

  def menu_categorias(self):
    while True:
      self.limpiar_pantalla()
      self.mostrar_titulo("Gestión de Categorías")
      print("1. Listar Categorías")
      print("2. Nueva Categoría")
      print("3. Editar Categoría")
      print("4. Eliminar Categoría")
      print("0. Volver")

      op = input("\nOpción: ")

      if op == "1":
        self.mostrar_titulo("Lista de Categorías")
        for c in self.srv_cat.listar_todos():
          print(f"ID: {c.id} | {c.nombre}")
        input("\nEnter para continuar...")

      elif op == "2":
        try:
          self.mostrar_titulo("Nueva Categoría")
          # validamos si el nombre es descriptivo
          while True:
            # .strip() elimina los espacios al principio y al final
            nom = input("Nombre: ").strip()

            if len(nom) < 3:
              print(">> [Error] El nombre es muy corto (mínimo 3 caracteres).")
            elif nom.isnumeric():
              print(">> [Error] El nombre no puede ser solo números.")
            else:
              break

          categoria = Categoria(nombre=nom)
          c_creada = self.srv_cat.crear(categoria)

          print(f"\n[Sistema] Categoría creada con ID: {c_creada.id}")

        except ValueError as e:
          print(f"\n>> Error: {e}")
        except Exception as e:
          print(f"\n>> [Error] Ocurrió un problema inesperado: {e}")

        input("\nEnter para continuar...")

      elif op == "3":
        try:
          self.mostrar_titulo("Actualizar Categoría")
          id_c = int(input("Ingrese el ID de la Categoría: "))

          categoria = self.srv_cat.obtener(id_c)
          print("---------------------------------")
          print(f"ID: {categoria.id} | {categoria.nombre}")
          print("---------------------------------")
          nom = input("Nuevo Nombre: ")
          categoria.nombre = nom
          self.srv_cat.actualizar(categoria)

          print("\n[Sistema] Categoría Actualizada")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "4":
        try:
          self.mostrar_titulo("Eliminar Categoría")
          id_c = int(input("Ingrese el ID de la Categoría: "))

          categoria = self.srv_cat.obtener(id_c)
          print("\n---------------------------------")
          print(f"ID: {categoria.id} | {categoria.nombre}")
          print("---------------------------------")
          opcion = input("Esta seguro que desea eliminar el registro? 1-SI  2-NO ")
          if(opcion == "1"):
            self.srv_cat.eliminar(categoria.id)
            print("\n[Sistema] Categoría Eliminada")

          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "0": break
      else: input("Opción inválida. Enter para continuar...")

  def menu_monedas(self):
    while True:
      self.limpiar_pantalla()
      self.mostrar_titulo("Gestión de Monedas")
      print("1. Listar Monedas")
      print("2. Nueva Moneda")
      print("3. Editar Moneda")
      print("4. Eliminar Moneda")
      print("0. Volver")

      op = input("\nOpción: ")

      if op == "1":
        self.mostrar_titulo("Lista de Monedas")
        for m in self.srv_mon.listar_todos():
          print(f"ID: {m.id} | {m.nombre}")
        input("\nEnter para continuar...")

      elif op == "2":
        try:
          self.mostrar_titulo("Nueva Moneda")
          nom = input("Nombre: ")

          moneda = Moneda(nombre=nom)
          m_creada = self.srv_mon.crear(moneda)

          print(f"\n[Sistema] Moneda creada con ID: {m_creada.id}")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "3":
        try:
          self.mostrar_titulo("Actualizar Moneda")
          id_m = int(input("Ingrese el ID de la Moneda: "))

          moneda = self.srv_mon.obtener(id_m)
          print("---------------------------------")
          print(f"ID: {moneda.id} | {moneda.nombre}")
          print("---------------------------------")
          nom = input("Nuevo Nombre: ")
          moneda.nombre = nom
          self.srv_mon.actualizar(moneda)

          print("\n[Sistema] Moneda Actualizada")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "4":
        try:
          self.mostrar_titulo("Eliminar Moneda")
          id_m = int(input("Ingrese el ID de la Moneda: "))

          moneda = self.srv_mon.obtener(id_m)
          print("\n---------------------------------")
          print(f"ID: {moneda.id} | {moneda.nombre}")
          print("---------------------------------")
          opcion = input("Esta seguro que desea eliminar el registro? 1-SI  2-NO ")
          if(opcion == "1"):
            self.srv_mon.eliminar(categoria.id)
            print("\n[Sistema] Moneda Eliminada")

          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "0": break
      else: input("Opción inválida. Enter para continuar...")

  def menu_proveedores(self):
    while True:
      self.limpiar_pantalla()
      self.mostrar_titulo("Gestión de Proveedores")
      print("1. Listar Proveedores")
      print("2. Nuevo Proveedor")
      print("3. Editar Proveedor")
      print("4. Eliminar Proveedor")
      print("0. Volver")

      op = input("\nOpción: ")

      if op == "1":
        self.mostrar_titulo("Lista de Proveedores")
        for p in self.srv_prov.listar_todos():
          print(f"ID: {p.id} | {p.nombre} | {p.contacto}")
        input("\nEnter para continuar...")

      elif op == "2":
        try:
          self.mostrar_titulo("Nuevo Proveedor")
          nom = input("Nombre: ")
          contact = input("Contacto: ")

          proveedor = Proveedor(nombre=nom, contacto=contact)
          p_creado = self.srv_prov.crear(proveedor)

          print(f"\n[Sistema] Proveedor creado con ID: {p_creado.id}")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "3":
        try:
          self.mostrar_titulo("Actualizar Proveedor")
          id_prov = int(input("Ingrese el ID del Proveedor: "))

          proveedor = self.srv_prov.obtener(id_prov)
          print("\n---------------------------------")
          print(f"ID: {proveedor.id} | {proveedor.nombre} | {proveedor.contacto}")
          print("---------------------------------")
          nom = input("Nuevo Nombre: ")
          contact = input("Nuevo Contacto: ")
          proveedor.nombre = nom
          proveedor.contacto = contact
          self.srv_prov.actualizar(proveedor)

          print("\n[Sistema] Proveedor Actualizado")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "4":
        try:
          self.mostrar_titulo("Eliminar Proveedor")
          id_c = int(input("Ingrese el ID del Proveedor: "))

          proveedor = self.srv_prov.obtener(id_prov)
          print("---------------------------------")
          print(f"ID: {proveedor.id} | {proveedor.nombre} | {proveedor.contacto}")
          print("---------------------------------")
          opcion = input("Esta seguro que desea eliminar el registro? 1-SI  2-NO ")
          if(opcion == "1"):
            self.srv_prov.eliminar(proveedor.id)
            print("\n[Sistema] Proveedor Eliminado")

          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()
      elif op == "0": break
      else: input("Opción inválida. Enter para continuar...")


  def menu_stock(self):
    while True:
      self.limpiar_pantalla()
      self.mostrar_titulo("Gestión de Stock")
      print("1. Listar Stock")
      print("2. Alta de Stock")
      print("3. Modificar cantidad")
      print("4. Baja de Stock")
      print("0. Volver")

      op = input("\nOpción: ")

      if op == "1":
        self.mostrar_titulo("Lista de Stock")
        registros = self.srv_stock.listar_stock()
        if not registros:
          print("No hay registros de stock.")
        else:
          for s in registros:
            print(
              f"ID: {s.id} | Producto: {s.producto.nombre} "
              f"| Almacén: {s.almacen} | Cantidad: {s.cantidad}"
            )
        input("\nEnter para continuar...")

      elif op == "2":
        try:
          self.mostrar_titulo("Alta de Stock")
          print("Productos disponibles:")
          for p in self.srv_prod.listar_todos():
            print(f"  ID: {p.id} | {p.nombre}")
          id_p = int(input("\nID del producto: "))
          cantidad = int(input("Cantidad inicial: "))
          self.srv_stock.registrar_movimiento(id_p, cantidad)
          print("\n[Sistema] Stock registrado correctamente.")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()

      elif op == "3":
        try:
          self.mostrar_titulo("Modificar Stock")
          id_p = int(input("ID del producto: "))
          actual = self.srv_stock.obtener_stock(id_p)
          print(f"\nCantidad actual: {actual}")
          movimiento = int(input(
            "Ajuste de cantidad (positivo=entrada, negativo=salida): "
          ))
          self.srv_stock.registrar_movimiento(id_p, movimiento)
          nuevo = self.srv_stock.obtener_stock(id_p)
          print(f"\n[Sistema] Stock actualizado. Nueva cantidad: {nuevo}")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()

      elif op == "4":
        try:
          self.mostrar_titulo("Baja de Stock")
          id_p = int(input("ID del producto: "))
          stock_obj = self.srv_stock.obtener_por_producto(id_p)
          if not stock_obj:
            print("No existe registro de stock para ese producto.")
            input()
          else:
            print(f"Producto: {stock_obj.producto.nombre} | Cantidad: {stock_obj.cantidad}")
            confirmar = input("¿Confirma eliminar el registro? 1-SI  2-NO: ")
            if confirmar == "1":
              self.srv_stock.eliminar_stock(id_p)
              print("\n[Sistema] Registro de stock eliminado.")
          input("\nEnter para continuar...")
        except ValueError as e:
          print(f"Error: {e}")
          input()

      elif op == "0": break
      else: input("Opción inválida. Enter para continuar...")


  def menu_cotizaciones(self):
    while True:
      self.limpiar_pantalla()
      self.mostrar_titulo("Gestión de Cotizaciones del Dólar")
      print("1. Ver cotización actual")
      print("2. Registrar nueva cotización")
      print("3. Ver historial de cotizaciones")
      print("0. Volver")

      op = input("\nOpción: ")

      # Ver cotización actual
      if op == "1":
        self.limpiar_pantalla()
        tipos = self.srv_cot.obtener_tipos_disponibles()

        print("\n--- Cotizaciones al día ---")
        for tipo in tipos:
          cot_actual = self.srv_cot.obtener_cotizacion_actual(tipo.id)
          if cot_actual:
            print(f"• {tipo.nombre:<15}: $ {cot_actual.valor:.2f} ({cot_actual.fecha})")
          else:
            print(f"• {tipo.nombre:<15}: Sin registrar")

        input("\nEnter para volver al menu de cotizaciones...")

      # Registrar nueva cotización
      elif op == "2":
        self.limpiar_pantalla()
        tipos = self.srv_cot.obtener_tipos_disponibles()

        print("\nSeleccione el tipo de cotización a actualizar:")
        for i, tipo in enumerate(tipos, 1):
          print(f"{i}. {tipo.nombre}")

        try:
          idx = int(input("\nOpción: ")) - 1
          if 0 <= idx < len(tipos):
            tipo_seleccionado = tipos[idx]
            valor = float(input(f"Ingrese el nuevo valor para {tipo_seleccionado.nombre}: "))

            if valor <= 0: #validacion de positivo
              print("\n>> [Error] La cotización debe ser un número mayor a cero.")
            else:
              nueva_cot = CotizacionDolar(valor=valor, fecha=date.today(), tipo=tipo_seleccionado)
              self.srv_cot.registrar_cotizacion(nueva_cot)

              print(f"\n>> [Sistema] Cotización de $ {valor:.2f} para {tipo_seleccionado.nombre} registrada exitosamente.")
          else:
            print("\n>> [Error] Opción de tipo de cotización inválida.")

        except ValueError:
          print("\n>> [Error] Entrada inválida. Por favor ingrese un número.")
        except Exception as e:
          print(f"\n>> [Error] No se pudo registrar: {e}")

        input("\nEnter para volver al menu de cotizaciones...")

      # Ver historial de cotizaciones
      elif op == "3":
        self.limpiar_pantalla()
        tipos = self.srv_cot.obtener_tipos_disponibles()

        print("\nSeleccione el tipo de cotización:")
        for i, tipo in enumerate(tipos, 1):
          print(f"{i}. {tipo.nombre}")

        idx = int(input("\nOpción: ")) - 1

        if 0 <= idx < len(tipos):
          tipo_seleccionado = tipos[idx]
          historico = self.srv_cot.obtener_historico(tipo_seleccionado.id)

          if not historico:
              print("\n>> No hay registros históricos.")
          else:
              print(f"\n--- Historial Dólar {tipo_seleccionado.nombre} ---")
              for c in historico:
                  print(f"- {c.fecha}: $ {c.valor}")

        else:
          print("\n>> [Error] Opción de tipo de cotización inválida.")

        input("\nEnter para volver al menu de cotizaciones...")

      elif op == "0": break
      else: input("Opción inválida. Enter para continuar...")
