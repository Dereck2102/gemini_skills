# Lista de Control de Calidad, Rendimiento y Pruebas por Capa

## 1. Controles críticos por capa técnica

| Capa | Qué verificar antes de dar por cerrado el código | Antipatrón que debes bloquear |
|---|---|---|
| **Frontera API / Controladores** | Validación estricta de esquema/tipos/límites de tamaño, códigos HTTP semánticos, mensajes de error sin stacktraces internos. | Confiar en tipos TypeScript en tiempo de compilación sin validación en runtime, o aceptar campos extra (*mass assignment*). |
| **Autorización y Multi-tenant** | Filtro explícito por `userId` / `tenantId` en la propia consulta o política del servidor para lectura, actualización y borrado. | Comprobar solo que el usuario esté autenticado y buscar el recurso únicamente por `id` primario (BOLA/IDOR). |
| **Persistencia y Consultas** | Consultas parametrizadas, transacciones con alcance corto (sin llamadas HTTP lentas dentro del lock de BD), paginación acotada. | Llamar a una API externa mientras se retiene un `SELECT ... FOR UPDATE`, o añadir índices sin revisar el impacto en escrituras. |
| **Manejo de Errores y Asincronía** | Timeouts explícitos en todo cliente de red, propagación de `AbortSignal`/`CancellationToken`, registro estructurado con contexto sin secretos. | Bloques `catch (e) { console.log(e); return null; }` que ocultan fallos y corrompen estado aguas abajo. |
| **Frontend y Accesibilidad (WCAG 2.2 AA)** | Elementos nativos (`<button>`, `<label>`, `<dialog>`), orden lógico de tabulación, anillo `:focus-visible`, contraste >= 4.5:1 (texto normal) y 3:1 (UI/texto grande), estados `loading / empty / error / success`. | `<div onClick>` sin rol ni soporte de teclado (`Enter`/`Space`), modales sin trampa/retorno de foco o formularios que borran lo escrito al fallar. |
| **Ecosistema .NET / Visual Studio** | Inspeccionar `.sln`, `<TargetFramework>`, `Directory.Build.props`, paquetes NuGet reales y proyecto de tests correspondiente antes de elegir sintaxis C# o comandos `dotnet test`. | Asumir una única versión de .NET en toda la solución o usar APIs no disponibles en el TFM del proyecto destino. |

## 2. Reglas para pruebas de alta señal (evitar *cobertura vacía*)
1. **Prueba comportamiento observable, no cableado interno**: mockea únicamente fronteras externas (reloj, red de terceros, sistema de pagos), no los métodos privados de la misma clase.
2. **Tríada mínima en lógica con estado**:
   - **Caso nominal**: entrada representativa → estado persistido y salida esperada.
   - **Caso borde / inválido**: colección vacía, límite numérico/longitud, permiso de otro tenant → rechazo limpio sin efecto secundario.
   - **Regresión específica**: el escenario exacto que disparaba el bug falla sin el parche y pasa con el parche.
3. **Rendimiento basado en evidencia**: nunca declares mejoras de latencia o memoria («3x más rápido») sin haber medido antes y después bajo las mismas condiciones, o descríbelo honestamente como reducción algorítmica teórica (por ejemplo, de $O(n^2)$ consultas a 1 consulta por lote).

