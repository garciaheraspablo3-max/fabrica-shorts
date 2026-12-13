# PROGRESO

Última actualización: Etapa 2 (código hecho; falta ejecutar con Drive real).

## Estado por etapas
| Etapa | Estado |
|---|---|
| 1 Base (Drive + inspección + workflow de prueba) | Código listo. **Pendiente de probar con Drive real** (los workflows solo se pueden lanzar desde `main`). |
| 2 PvZ de punta a punta | Código listo y probado en local con material sintético (9 tests OK). **Falta el Short real desde Drive en un Release.** |
| 3 GTA paso A | Workflow `gta.yml` creado (mismo pipeline que PvZ, canal `gta-comparaciones`). Falta analizar los Shorts de referencia (workflow `analizar-referencias.yml` + `pipeline/analisis_referencias.py`, ya escritos y probados en local) y ajustar la edición a su estilo. |
| 4 GTA paso B | Sin empezar |
| 5 Pulido | Sin empezar |

## Decisiones técnicas
- Drive se lee con `google-auth` + peticiones REST, permiso `drive.readonly`. No se escribe nunca en Drive.
- `GOOGLE_DRIVE_FOLDER_ID` se interpreta como la carpeta `FabricaShorts`; si apuntase a su padre, se desciende sola.
- Descargas en `.cache/drive` (se reutilizan si el archivo no cambió); el trabajo se hace en `trabajo/`.
- Si un guion es un Documento de Google en vez de `.txt`, se exporta como texto.

## Nombres de Drive que no cumplen la convención
(Se rellena con el informe `arbol-drive.md` del workflow "Prueba de Drive". No se renombra nada.)

- Voz: edge-tts `es-ES-AlvaroNeural` (con reintentos); si falla, piper (no probado: necesita modelo). El motor `prueba` (pitidos) solo existe para los tests, porque aquí no hay internet.
- La voz manda: si dura más que la escena, se alarga el corte del clip (nunca se toca la voz). Por eso el total puede pasarse de DURACION: calidad.py lo marca como fallo si se desvía más de 1 s.
- Recursos que faltan: se anotan como error, se usa un fallback (sin meme / sin recorte) y el Short sale como **REVISAR** (se sube como pre-release). Los sonidos automáticos (transiciones, pop, zoom) que falten son solo aviso.
- Fallo de calidad = no se sube, el workflow termina en rojo y el informe queda en PROGRESO.md.
- Zoom: se aplica a escenas cuyo nombre empieza por GANCHO o ZOOM (configurable) y lleva `funny-whoosh-sfx.mp3`.
- Música de fondo: opcional; se usa el primer archivo de `sonidos/` que empiece por `musica`, a volumen bajo y con ducking bajo la voz.
- Reencuadre: recorte central 9:16 (`encuadre_x` por canal para desplazarlo), sin barras negras.
- Subtítulos: ASS quemados, 3 palabras como máximo, palabra activa en amarillo, sincronizados con los tiempos de edge-tts (si no los da, se reparten por longitud de palabra).
- Los scripts se pueden ejecutar por separado; `pipeline/fabrica.py` los encadena y reanuda por etapas (`estado.json`).

## Qué hago yo a mano
- Fusionar la Pull Request en `main` (una vez) para poder lanzar los workflows.

## Informes automáticos
<!-- INFORMES -->
