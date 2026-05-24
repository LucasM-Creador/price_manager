# CHANGELOG

## Sprint 1

### Ejercicio 01: Infraestructura y Estructura de Paquetes
- Inicialización del repositorio Git en la rama `Sprint_1`.
- Definición de la jerarquía de directorios profesional para modularización (`entities`, `repositories`, `services`, `ui`).
- Configuración de archivos de documentación base: `README.md`, `CHANGELOG.md` y `requirements.txt`.

### Ejercicio 02: Modelo de Dominio y Encapsulamiento
- Implementación de `EntidadBase` para estandarizar el manejo de identificadores.
- Creación de clases entidad (`Producto`, `Stock`, `Precio`, etc.) con atributos privados y decoradores `@property`/@setter.
- Aplicación de lógica de validación en constructores para asegurar integridad de datos (IDs positivos, nombres no vacíos).

### Ejercicio 03: Capa de Persistencia (Repositories)
- Implementación del patrón Repository mediante `IRepositorio` y `RepositorioBase`.
- Gestión de datos en memoria mediante diccionarios, optimizando la lectura por ID con el método `.get()`.
- Especialización de repositorios para `Stock` y `CotizacionDolar` para manejar claves compuestas y series de tiempo.

### Ejercicio 04: Capa de Lógica de Negocio (Services)
- Implementación de la capa de servicios con Inyección de Dependencias para desacoplar la UI de la persistencia.
- Definición de lógica de validación cruzada entre entidades (ej. validación de existencia de categorías al crear productos).
- Aplicación de patrón Fail-Fast mediante el lanzamiento de excepciones `ValueError` descriptivas.

### Ejercicio 05: Migración de Datos y Precarga
- Generación automatizada de archivos CSV en `migrations/csv/` con un mínimo de 10 registros por entidad.
- Desarrollo del módulo `load_data_from_csv` para la hidratación masiva del sistema al inicio de la ejecución.

### Ejercicio 06: Interfaz de Usuario y Validaciones de Entrada
- Creación de una interfaz CLI jerárquica mediante la clase `ConsoleUI`.
- Implementación de flujos CRUD interactivos para la gestión de productos, categorías y stock.
- Desarrollo de validaciones robustas en consola: comprobación de unicidad de IDs y bucles para asegurar nombres descriptivos.

### Ejercicio 07: Punto de Entrada e Integración
- Desarrollo de `main.py` como punto de entrada único (*Composition Root*) del sistema.
- Configuración de la instanciación y conexión de todas las capas de la arquitectura.
- Manejo de excepciones globales para cierres controlados del programa.
