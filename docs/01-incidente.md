# Cuando Telegram falló, ¿por qué cayó la ingesta?

**Caso de diagnóstico · 24 de diciembre de 2026 · TARS 1.7 a 1.7.3**

## Impacto

El panel marcó 7 de 21 controles en rojo. El motor terminaba con código 1 y tres controles dependientes informaban «Sin datos vigentes». Había cuatro avisos en la cola de correlación y uno en la de seguridad. Además, Suricata había registrado tres P1 que requerían análisis independiente.

## Investigación

1. Consulté systemd y el journal. El último ciclo informaba un error de Telegram. SQLite pasó la comprobación y el evento más reciente tenía 21 segundos de antigüedad.
2. Revisé la secuencia de ejecución. El motor confirmaba los cambios de SQLite antes del envío, pero añadía Telegram a la lista de errores que determinaba la salida del ciclo. El monitor exigía una terminación correcta para validar la ingesta.
3. Probé la entrega como usuario local. Funcionó. La prueba bajo las restricciones de systemd produjo `PermissionError: [Errno 1]` durante la creación del subproceso con cambio de identidad, antes de leer las credenciales. El ensayo no aisló una directiva concreta del sistema operativo.
4. En la V1.7.2 separé el resultado de la entrega del resultado de las fuentes. Añadí reintentos con espera progresiva. La ingesta recuperó 3/3 lecturas, pero las colas seguían pendientes. Esto permitió verificar por separado cada cambio.
5. En la V1.7.3 configuré un socket Unix local de modo 0600. systemd inicia el emisor con un usuario sin privilegios de root. El emisor lee las credenciales y devuelve el resultado. El recolector retira el lote únicamente cuando recibe confirmación positiva.

## Validación y límites

| Control | Inicial | V1.7.2 | V1.7.3 |
|---|---|---|---|
| Motor | Salida 1 | UP | UP |
| Ingesta validada | Sin datos vigentes | 3/3 | 3/3 |
| Avisos en las dos colas | 4 + 1 | 4 + 1 | 0 + 0 |
| Alertas P1 en 24 h | 3 | 3 | 3 |

El panel todavía mostraba estados anteriores de Kuma cuando las colas locales ya estaban vacías. Para cerrar el incidente comprobaría la hora del último reporte de cada monitor y la recepción en el cliente. Un lote puede contener varios avisos. Si se pierde la confirmación después de la entrega, un reintento puede duplicar el envío.

**Siguiente mejora propuesta:** identificar cada lote y registrar la antigüedad del aviso pendiente más antiguo.

[Extractos de evidencia](../evidencia/registro.md) · [Inicio](../README.md)
