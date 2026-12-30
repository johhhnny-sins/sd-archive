# SD Archive: copia de seguridad verificada de tarjetas SD para fotógrafos y videógrafos

![Una mano sostiene una tarjeta SD delante del título SD Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

SD Archive es un programa gratuito para Windows pensado para fotógrafos y equipos de vídeo. Copia tus tarjetas SD en dos discos a la vez, comprueba con MD5 cada foto, vídeo y archivo de sonido, y te dice qué tarjeta puedes formatear sin riesgo. Funciona en tu propio PC, no sube nada a internet y **nunca borra nada de la tarjeta**.

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Descargar_para_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Descargar para Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Deja_una_propina-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Deja una propina" height="46"></a>
</p>

**Por qué esta**

- **Siempre verifica**: vuelve a leer las dos copias del disco y las compara con MD5
- **Gratis, también para trabajos pagados**: dos copias a la vez, sin comprar licencia
- **Pensada para eventos**: puede copiar solo el día del evento, hasta las 06:00, y avisa si el reloj de una cámara parece mal

> [!NOTE]
> **Versión inicial (0.1).** En los primeros eventos, revisa tú también las copias antes de formatear una tarjeta.

✅ **Descarga tus tarjetas**, todas a la vez o una por una<br>
✅ **Hace una segunda copia** en otro disco al mismo tiempo<br>
✅ **Comprueba las dos copias** con MD5, leyéndolas de nuevo desde el disco<br>
✅ **Ordena las carpetas** por evento y cámara: fotos, vídeo, sonido, dron<br>
✅ **Da un resultado claro** para cada tarjeta: verde, amarillo o rojo<br>
✅ **Ventana o línea de comandos (CLI)**: el mismo motor, con `--json` para scripts

![La ventana después de tres tarjetas](images/window.png)

La ventana y los mensajes del programa están en inglés y rumano.

![Demostración: SD Archive](images/demo.gif)

## Qué se ha probado

| Qué | Estado |
|---|---|
| Copiar, comprobar, detener, continuar | Pruebas automáticas, además de 120 archivos NEF reales y 3 vídeos de una Nikon Z6 II y una D750, comparados con otra herramienta MD5 |
| Tarjetas reales en un lector | Probado por el autor |
| Canon, Sony, Fujifilm, DJI | **Aún sin probar.** La cámara no se reconoce a partir de archivos CR3 ni en tarjetas que solo tienen vídeo: elige tú la carpeta |
| Mac y Linux | **Sin probar** |

## Requisitos y dependencias

| Qué | ¿Obligatorio? | Detalles |
|---|---|---|
| Windows 10 u 11 de 64 bits | Sí | Probado en Windows 11 |
| Lector de tarjetas | Sí | Windows debe mostrar la tarjeta como unidad o como una carpeta que puedas añadir |
| Dos discos distintos con espacio suficiente | Recomendado | Con una sola copia, el resultado se queda en amarillo |
| Conexión a internet | Solo para descargarlo | No se sube nada |
| [Python](https://www.python.org/downloads/) 3.11 o posterior | Solo para ejecutar el código | El ZIP no lo necesita. No hay que instalar ningún paquete de Python. |
| PyInstaller | Solo para generar el `.exe` | Lo instala `build.ps1` |

## Inicio rápido

![Cuatro pasos: insertar las tarjetas, elegir dos discos, copiar y formatear cuando esté en verde](images/steps.png)

1. Extrae todo el ZIP y abre `SDArchive.exe`. No está firmado, así que Windows puede mostrar un aviso.
2. Inserta las tarjetas. Escribe el nombre y la fecha del evento, y elige dos carpetas en **discos distintos**.
3. Revisa la carpeta asignada a cada tarjeta: `CAM1`, `CAM2`, `RECORDER` o `DRONE`. El programa recuerda tus cámaras por el número de serie.
4. Pulsa **Copy and verify**.

| Resultado | Qué significa |
|---|---|
| **Verde** | Todas las fotos, los vídeos y los sonidos están comprobados en los dos sitios. Puedes formatear la tarjeta. |
| **Amarillo** | Las copias están bien, pero quedó algo en la tarjeta o falta la segunda copia en otro disco. Te dice qué. |
| **Rojo** | Algo ha fallado. No formatees. |

Si se interrumpe a la mitad, vuelve a iniciarlo: sigue donde se quedó.

## Carpetas

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

Con `--lang ro`, o con RO en la ventana, las carpetas llevan nombres en rumano.

## Qué protege tus fotos

- Nunca escribe en la tarjeta, ni borra nada de ella, ni la formatea.
- Nunca sobrescribe un archivo. Si ya existe otro con el mismo nombre, el nuevo va a su propia carpeta o la tarjeta pasa a rojo.
- Después de escribir, vuelve a leer las dos copias **desde el disco**, no desde la memoria de Windows, y compara su MD5 con el de la tarjeta. Si un disco no lo permite, te avisa.
- Te avisa cuando el reloj de una cámara parece ir mal por horas o días. No puede detectar una diferencia de pocos minutos.
- Los archivos pequeños que la cámara crea para sí misma (`.DAT`, `.THM`, `.LRV`, `.BIM` y similares) se cuentan, pero no se copian.

## Línea de comandos

Con [Python](https://www.python.org/downloads/) 3.11 o posterior no hay que instalar nada más. El ZIP para Windows también incluye `ingest.exe`, que acepta los mismos comandos sin Python: `.\ingest.exe list`.

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # abre la ventana
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

- `--dry-run` muestra el plan y no escribe nada. `--yes` no pregunta. `--json` es para scripts.
- `--date` copia ese día hasta las 06:00 de la mañana siguiente. Sin esta opción se copia toda la tarjeta.
- `verify` vuelve a comprobar un evento, incluso meses después, a partir de la lista `_checksums.md5`.
- Códigos de salida: `0` verde, `1` rojo, `2` amarillo, `3` no se hizo nada.

## Úsalo con Claude Code, Codex u otra IA de terminal

[`AGENTS.md`](AGENTS.md) (en inglés) le explica al agente cómo copiar las tarjetas sin riesgos. Codex lo lee automáticamente y Claude Code lo carga a través de `CLAUDE.md`. Con cualquier otra herramienta, pídele primero que lea `AGENTS.md`.

Abre tu herramienta en la carpeta `sd-archive` y pega esto:

> Lee AGENTS.md. Mis tarjetas están en el lector. Enséñame qué contienen, haz una simulación para el evento «Ana & Mihai» en D: y E:, y pregúntame antes de copiar.

## Parte de un flujo de trabajo

| Paso | Herramienta |
|---|---|
| **1. Descargar, hacer copia y ordenar** | **SD Archive** (esta) |
| **2. Editar unas 50 fotos** | Tú, en Lightroom Classic |
| **3. Exposición y balance de blancos en el resto** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), también gratis |

Al terminar la copia, SD Archive te da los comandos del paso 3 con la carpeta correcta ya puesta.

## Comparación con otras herramientas

| Herramienta | Precio | Descarga para Windows |
|---|---|---|
| **SD Archive** | **Gratis** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | Gratis | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

Comprobado el 30 de diciembre de 2026. SD Archive e Ingesto siempre vuelven a leer las copias y las comparan. OffShoot compara por defecto el tamaño de los archivos; la verificación completa es un ajuste. Ingesto y OffShoot están pensadas para equipos de vídeo y también generan informes MHL.

## Alternativas

[Ingesto](https://github.com/noar-justedit/ingesto) y [Stow](https://www.lumirastudio.com/stow/) son gratuitos y están hechos para equipos de vídeo. Elígelos si necesitas listas MHL o informes en PDF. SD Archive está pensado para fotógrafos y equipos pequeños que quieren una ventana sencilla y las carpetas ya preparadas.

## Preguntas frecuentes

**¿Borra o formatea mis tarjetas?** No. Solo las lee. La tarjeta la formateas tú, en la cámara, cuando veas el resultado en verde.

**¿Sube mis fotos a algún sitio?** No. Todo se queda en tu PC y en tus discos.

**¿Puedo usarlo con un solo disco?** Sí, pero el resultado se queda en amarillo, porque una sola copia no es una copia de seguridad.

**No reconoce mi cámara. ¿Qué hago?** Selecciona la tarjeta y elige su carpeta, por ejemplo `CAM1`. La copia y la comprobación funcionan igual.

**Mi tarjeta no aparece en la lista.** Comprueba que Windows la muestre como unidad, o pulsa **Add folder...** y elígela.

**Windows dice que protegió mi PC.** El programa no está firmado. Puedes leer antes el código aquí y luego elegir **Más información → Ejecutar de todas formas**, o ejecutar `py ingest.py`.

## Más herramientas gratuitas

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.es.md): Exposición y balance de blancos por lotes en Lightroom Classic, aprendidos de tus propias ediciones
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.es.md): Encuentra las fotos RAW que nunca exportaste y las aparta
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.es.md): Reduce las fotos JPG entregadas a cerca de un tercio, con opción de deshacer
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.es.md): Copia fotos de un móvil Android al PC por USB, con verificación
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.es.md): Desactiva el bloatware de Android por ADB, sin root y reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.es.md): Libera memoria en un televisor LG webOS con root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.es.md): Convierte la radio extranjera en texto en tu PC, con un servidor MCP para Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.es.md): Guarda en Git el historial de tus páginas y entradas de WordPress

## Contribuir

Abre un [issue](../../issues) con el modelo de tu cámara, los tipos de archivo de la tarjeta, tu versión de Windows y el resultado que obtuviste. No publiques fotos de clientes ni `settings.json`, que contiene los números de serie de tus cámaras.

¿Tienes una pregunta o una idea? Escríbela en [Discussions](../../discussions).

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis, también para tus propios trabajos de foto y vídeo pagados. Si quieres venderlo, ofrecerlo como servicio o incluirlo en un producto comercial, pregunta antes en un [issue](../../issues). Proyecto independiente, sin relación con las marcas de cámaras o programas mencionadas aquí.

El banner usa dos fotos de Pixabay ([foto principal](https://pixabay.com/photos/map-memory-card-technology-1189403/), [pulgar hacia arriba](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), que siguen sujetas a la [licencia de contenido de Pixabay](https://pixabay.com/service/license-summary/).
