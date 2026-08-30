*Estudiante: Joseph Montoya Arias*


# restaurante_app - Semana 11

Proyecto de la asignatura Programación Orientada a Objetos. Evoluciona el
sistema `restaurante_app` trabajado en semanas anteriores, incorporando
colecciones para representar relaciones y operaciones reales entre
objetos: la venta de un **Producto** a un **Usuario**.

## Mejoras incorporadas en la Semana 11

- Se completó la **persistencia JSON de productos** (`productos.json`),
  guardando y recuperando correctamente el stock.
- Se agregó la **persistencia JSON de usuarios** (`usuarios.json`).
- Se creó la clase **Venta**, que representa la relación entre un
  Usuario y un Producto vendido, y se persiste en `ventas.json`.
- Se implementó `vender_producto()` en el servicio `Restaurante`,
  validando que el usuario y el producto existan, que la cantidad sea
  válida y que haya stock suficiente antes de registrar la venta.
- Se implementó una consulta que recorre y filtra la colección de
  ventas para mostrar únicamente las de un usuario específico.
- Se centralizó toda la lectura/escritura de JSON en
  `servicios/archivo_servicio.py`, evitando responsabilidades mezcladas
  entre `main.py` y `Restaurante`.
- Se corrigió la ubicación de los archivos de datos: **todos** los JSON
  viven únicamente en `restaurante_app/datos/`, sin archivos duplicados
  fuera de la estructura del proyecto.
- Se refactorizaron `Producto`, `Usuario` y `Venta` para usar
  **`@property`**: cada modelo valida sus propios datos en sus setters
  (nombre no vacío, precio no negativo, stock no negativo, etc.), en
  lugar de repetir esas validaciones en el servicio o en `main.py`.
  `codigo` (Producto), `identificacion` (Usuario) y todos los campos de
  `Venta` son de solo lectura: una vez creado el objeto, no se pueden
  reasignar.

## Estructura del proyecto

```
restaurante_app/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
 README.md
```

### Responsabilidad de cada archivo

- **modelos/producto.py**: clase `Producto`. `nombre`, `categoria`,
  `precio` y `stock` son `@property` con validación en su setter;
  `codigo` es de solo lectura. Incluye `vender()`.
- **modelos/usuario.py**: clase `Usuario`. `nombre` y `correo` son
  `@property` con validación; `identificacion` es de solo lectura.
- **modelos/venta.py**: clase `Venta`, que relaciona `usuario_id`,
  `producto_codigo` y `cantidad` (todos de solo lectura, ya que una
  venta no debe modificarse una vez registrada), con fecha de registro.
- **servicios/archivo_servicio.py**: único módulo responsable de leer y
  escribir `productos.json`, `usuarios.json` y `ventas.json`, y de
  convertir objetos <-> diccionarios.
- **servicios/restaurante.py**: contiene toda la lógica de negocio:
  registro, búsqueda, actualización, eliminación, venta y consultas.
- **main.py**: interacción por consola mediante `input()`. Nunca
  modifica directamente las colecciones internas; siempre llama a los
  métodos públicos de `Restaurante`.

## Persistencia

Cada colección se guarda inmediatamente después de la operación que la
modifica:

| Operación                          | Archivo(s) que se guardan          |
|-------------------------------------|-------------------------------------|
| Registrar/actualizar/eliminar producto | `productos.json`                 |
| Registrar/eliminar usuario          | `usuarios.json`                    |
| Realizar una venta                  | `ventas.json` y `productos.json`   |

Al iniciar el programa, las tres colecciones se reconstruyen leyendo
sus respectivos archivos JSON con `json.load()` y convirtiendo cada
diccionario nuevamente en un objeto (`Producto`, `Usuario` o `Venta`).

## Manejo de excepciones

- `FileNotFoundError`: si un archivo JSON aún no existe, la aplicación
  inicia esa colección vacía en lugar de fallar.
- `json.JSONDecodeError`: si el contenido del archivo no es JSON
  válido, se informa al usuario y se inicia la colección vacía.
- `PermissionError`: se controla tanto en lectura como en escritura,
  informando al usuario sin detener el programa.
- `ValueError`: se usa para todas las validaciones propias de
  `Producto`, `Usuario` y `Venta` (campos vacíos, precios o stock
  negativos, cantidades inválidas, stock insuficiente, etc.).
- `KeyError`: se controla al reconstruir objetos desde JSON cuando
  falta una clave esperada; el registro inválido se omite con un aviso.

## Cómo ejecutar

```bash
cd restaurante_app
python main.py
```

## Pruebas sugeridas

1. Ejecutar `main.py` y registrar un usuario.
2. Registrar un producto con stock disponible (por ejemplo, stock 10).
3. Realizar una venta con cantidad válida (por ejemplo, 2) y confirmar
   que el stock disminuye a 8.
4. Consultar `datos/ventas.json` y verificar que la venta quedó
   registrada.
5. Consultar las ventas del usuario desde el menú (opción 8).
6. Cerrar el programa (opción 0) y volver a ejecutarlo: los productos,
   usuarios y ventas deben recuperarse tal como quedaron.
7. Intentar vender una cantidad mayor al stock disponible y confirmar
   que la operación es rechazada sin alterar los datos.
