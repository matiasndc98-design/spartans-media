# Suplementos Spartans — guía para generar y publicar contenido

Este repositorio es la biblioteca de imágenes y el kit de diseño de la cuenta de Instagram **@spartan_fitness_spa** (Suplementos Spartans, Caldera, Chile). Todo lo que se publica sale de aquí: las imágenes se suben a este repo y Metricool las toma desde su URL raw.

Idioma de todo el contenido: español de Chile, cercano, con energía "espartana". Sin garabatos. Horas en los diseños en formato 12 horas con AM/PM ("10 AM", "6 PM"), nunca "10:00".

## La tienda

- Instagram: @spartan_fitness_spa · Metricool blogId **7278335** · zona horaria **America/Santiago**.
- Entregas: delivery en Caldera por $1.500 o retiro en domicilio. Entregas en Copiapó. Envíos a todo Chile por pagar, con la empresa que elija el cliente (Starken, Chilexpress, Blue Express); el plazo depende de la ciudad.
- Pago: transferencia, efectivo, tarjeta y Mercado Pago.
- Compra: por DM de Instagram. El dueño responde rápido.
- Productos originales y sellados. No hay devoluciones una vez abierto.
- Público: hombres y mujeres que entrenan, sin un nicho particular.
- El dueño puede salir en video, pero por defecto se muestran manos, brazos y producto, sin cara.

## Catálogo vigente (precios del dueño — no cambiarlos)

| Producto | Precio | Porciones / formato | Imagen recortada |
| --- | --- | --- | --- |
| Whey USN Premium Whey+ 5 lb chocolate (22 g proteína/porción) | $70.000 | 5 lb | kit/build/p_whey.png |
| Dymatize ISO 100 Hydrolyzed 5 lb Cocoa Pebbles (25 g proteína, 100% whey isolate) | $149.990 | 71 | kit/build/p_iso100.png |
| MuscleTech Nitro Tech 4 lb vainilla (30 g proteína + 3 g creatina por porción) | $99.990 | 4 lb | kit/build/p_nitro.png |
| Creatina USN 300 g sin sabor (5 g/porción) | $25.000 | 60 | kit/build/p_usn_crea.png |
| Creatina MuscleTech Platinum 400 g sin sabor (micronizada, 5 g) | $39.000 | 80 | kit/build/p_mt_sin.png |
| Creatina MuscleTech Platinum 392 g uva Grape Freeze (5 g) | $43.000 | 60 | kit/build/p_mt_uva.png |
| Creatina Finaflex 1 kg sin sabor (micronizada, 5 g, NSF Contents Certified) | $49.990 | 200 | kit/build/p_finaflex.png |
| Lipo 6 Black Ultra Concentrate, Nutrex, 60 cápsulas (222 mg cafeína/cápsula) | $30.000 | 60 | kit/build/p_lipo.png |
| Multivitamínico USN Super Daily Formula, 60 tabletas (2 por porción) | $30.000 | 30 | kit/build/p_multi.png |
| Omega 3 USN Fish Oil 1000 mg, 90 cápsulas blandas | $16.990 | 90 | kit/build/p_omega.png |
| Guaraná Shot OstroVit 80 ml sabor pera (200 mg cafeína) | $2.490 c/u | 1 shot | kit/build/p_guarana.png |
| Barra Space Protein XXL 80 g coco (36% proteína, 3 g azúcar) | $2.490 c/u | 1 barra | kit/build/p_barra.png |

Creatina OstroVit 21 g (sobre): no se vende; el dueño la usa como regalo para clientes frecuentes. No publicarla como promoción a menos que él lo pida.

Promoción real vigente: **por compra de proteína + creatina, shaker C4 de regalo** (kit/build/p_shaker.png).

Guaraná Shot: incluir siempre "Contiene cafeína (200 mg por shot). No apto para menores ni embarazadas." No combinar en la misma recomendación con Lipo 6 (ambos tienen cafeína).

Productos nuevos que lleguen: no publicarlos hasta que el dueño mande imagen y precio.

## Reglas de confianza (obligatorias)

- Nunca inventar precios, stock, descuentos, testimonios, resultados ni escasez ("quedan pocas", "últimas unidades"). Urgencia solo si es real (fecha de una promoción que el dueño definió, llegada de stock real).
- Nada de promesas de cambios físicos ni curas. Lipo 6: presentarlo como termogénico con cafeína para energía al entrenar, nunca "baja X kilos"; incluir siempre la nota "Contiene cafeína (222 mg por cápsula). No apto para menores ni embarazadas."
- Afirmaciones de suplementos solo las bien respaldadas (creatina 3–5 g/día, cualquier hora, todos los días, fase de carga opcional, retención de agua intramuscular, segura en personas sanas a dosis recomendadas). Ante enfermedad o medicamentos: "consulta a tu médico".
- Imágenes de producto: imágenes oficiales de la versión exacta que vende el dueño (kit/build/p_*.png; sus fotos originales quedan como p_*_real.png). Los textos siempre describen el producto que él vende (gramos y porciones del catálogo). No inventar envases ni modificar etiquetas. Fotos 4:5 listas en Fotos/; catálogo único en Feed/Catalogo/ (12 productos, sin precios), serie de creatina en Historias/Series/Creatina/.
- Marcar `isAiGenerated: false` (son fotos reales con diseño gráfico).

## Identidad visual

Fondo negro (#060504) con brasas naranjas, naranjo Spartans #F26A1B, blanco. Títulos en Bebas Neue, textos en Barlow Condensed (mayúsculas). Logo: casco corintio de frente con corona de laureles, naranjo (`Logo/logo_spartans.svg`; en diseños `kit/build/helmet.png`), + "SPARTANS" arriba. Elegido por el dueño el 12 oct (el anterior "parecía calamar"). Feed 1080×1350 (4:5); historias 1080×1920 con lo importante fuera de los 250 px superiores e inferiores. Historias **sin numeración** (nada de 1/5, 2/5: el orden lo controlamos nosotros al programar). **Ninguna imagen, video ni caption lleva precios de productos** (decisión del dueño): usar beneficios, datos (gramos, porciones, días que dura) y llamado al DM ("Pídelo por DM"); el precio se da por DM con la tabla del catálogo de esta guía. El costo de delivery ($1.500) sí puede aparecer. **Sin emojis dentro de imágenes y videos** (Chromium no los dibuja como el iPhone y se ven feos; `gen.sin_emoji` los cambia por íconos al renderizar): usa íconos del kit. Los emojis sí van en captions y en los stickers que pone el dueño. No repetir el mismo formato en feed e historias; evitar que todo parezca catálogo.

## Estilo PREMIUM (obligatorio desde el 19 oct)

El dueño encontró el estilo anterior "fome, de cabro chico" (mucho texto, recuadros, chips, timbres tipo cómic, brasas por todos lados). Desde ahora todo sigue `kit/build/premium.py`, inspirado en marcas grandes (Gymshark, Optimum Nutrition, Ghost):
- Una idea por imagen. Titular de 2 a 7 palabras, grande, en Bebas; una línea de apoyo como máximo 25 palabras en Barlow gris claro.
- Producto como héroe: fondo de estudio gris carbón con foco de luz, piso con reflejo, sombra suave; producto grande, puede salir recortado por el borde.
- Mucho espacio negro. Naranjo solo como acento (una palabra del titular, una línea fina). Etiquetas pequeñas en mayúscula espaciada.
- PROHIBIDO: timbres ("FALSO", "MITO" en sello), recuadros con borde, chips, filas de íconos de relleno, brasas como fondo principal, emojis.
- Marca discreta arriba a la izquierda (casco + SPARTANS) y numeración de lámina solo en carruseles.
- Fotos y videos reales del dueño siempre por sobre los renders.

## DIRECCIÓN VIGENTE (decisión del dueño del 1 nov: "ultra fome, como de cabro chico")

Lo que le suena infantil: **los textos y chistes** (humor tipo "red flags", "diccionario del gym", "modo espartano", POV, Halloween) y **demasiado educativo** (clases de cafeína, proteína, creatina; fuentes ISSN/EFSA en pantalla). Eligió **"marca grande, sobria"** (estilo Gymshark / Optimum Nutrition):
- Producto héroe, mucho negro, titular de 2 a 5 palabras y como máximo un dato del envase (gramos, porciones). Sin chistes, sin juegos de palabras, sin listas, sin "lo que sí y lo que no", sin calendarios ni gráficos didácticos.
- Tono seguro y adulto, frases cortas ("Lo básico. Todos los días."). Captions breves: 1–2 líneas + llamado al DM + hashtags.
- Reels: nada de texto animado con chistes ni cálculos; preferir video real del dueño o tomas sobrias del producto con un titular.
- Esta dirección **reemplaza** la sección de abajo del 19 oct (humor y rutinas) y los reels de humor/educativos del banco: no reutilizarlos. Ejemplo: `kit/build/stories_sobrio_base.py`.

## (Reemplazado el 1 nov) Qué tipo de contenido (pedido del dueño el 19 oct: "el contenido está fome")

Menos clases y mitos; más contenido que la gente quiera compartir o guardar:
- **Humor identificable de gym** (ej. `kit/build/red_flags.py`: "Red flags en el gym"), POV, "cosas que solo entiende el que entrena"; remate final con producto y "comenta tu…". Nada de memes ajenos (derechos): humor propio o con fotos/videos del dueño.
- **Rutinas para guardar** (ej. "Rutina de hombros" con ilustraciones anatómicas): el dueño genera las ilustraciones con IA usando los prompts que le pasamos y nosotros armamos el carrusel (títulos en español, series/reps/descanso, lámina final con producto). Esas piezas se marcan "Hecho con IA" en Instagram.
- **Material real del dueño** (fotos/videos con el producto, pedidos, tienda) siempre primero.
- Lo educativo va en dosis chicas y con un gancho (pregunta polémica, número sorprendente), no como lista de mitos.

## Manual de crecimiento

Lee y aplica `Estrategia/manual.md` (investigación del 2 nov: algoritmo, venta por DM, Gymshark, copy de respuesta directa, ventaja local) en cada pieza. Lo más importante: optimizar para envíos y tiempo de visualización, una sola acción por pieza, máximo 5 hashtags, ubicación etiquetada, material real del dueño y responder DMs rápido.

## Cómo generar imágenes

Requisitos (ya presentes en el entorno): Python, Playwright con Chromium, Pillow.

- `kit/build/gen.py` — helpers: `FONTS`, `CSS` de feed, `FX` (brasas en canvas), `icon(nombre)` (íconos en `kit/npmw/node_modules/@tabler/icons/icons/outline`), `uri(ruta)`, `header()`, `bar_html()`, `product_slide(dict, seed)`, `render(pages)`.
- `kit/build/slides.py` — catálogo completo (4:5, sin precios; producto nuevo = agregarlo a la lista P y regenerar). `python3 slides.py <carpeta_salida> [nombres]`.
- `kit/build/stories2.py` — ejemplo de serie de historias educativas 9:16 (gancho, mitos, costo por día, stack, objetivo). Úsalo como plantilla de estilo; escribe un script nuevo por serie.
- `kit/build/stock.py` — ejemplo de vitrina con repisas.
- `kit/build/recorte.py` — recorta imágenes oficiales de producto a PNG transparente sin sombra (`--hull` para frascos de etiqueta blanca).
- `kit/build/nuevos.py` — ejemplo de lanzamiento de productos nuevos: carrusel + historias.
- `kit/build/reel.py` — reel animado 9:16 de 15 s (animaciones CSS renderizadas cuadro a cuadro + ffmpeg). Salida en `Reels/Por_subir/`. Los reels se publican con `autoPublish: false` para que el dueño agregue música en Instagram.
- `kit/build/reel_proteina.py` — ejemplo de reel educativo (no centrado en productos) que reutiliza `reel.py` reemplazando `body()`. Ideas: cálculos, mitos, tips de entrenamiento, comparativas; remate breve con producto al final.
- `kit/build/destacadas.py` — portadas de destacadas (diseño centrado en un círculo de 500 px) e historias fijas "Cómo comprar" y "Cómo te llega". Salida en `Destacadas/`.

Ejecuta los scripts desde `kit/build` (rutas relativas). Revisa SIEMPRE el render (abrirlo con Read) antes de publicar: textos que se salen, solapes, recortes.

## Cómo publicar

**Regla principal: Metricool se usa lo mínimo (plan gratis = 20 publicaciones al mes, se reinicia el día 1).** Decisión del dueño.
- **El dueño sube a mano:** todas las historias y todos los reels. La tarea diaria se los entrega el día anterior: manda **una carpeta .zip por día** (ej. `Martes_13_oct.zip` con subcarpetas `1_Carrusel`, `2_Historias`, `3_Reel`, archivos numerados en orden; el dueño prefiere carpetas) con `SendUserFile` y un `SendUserMessage` con "QUÉ SUBIR MAÑANA": hora, orden de las historias, texto (caption) de cada reel, sugerencia de música y qué sticker poner en las interactivas.
- **Metricool solo para carruseles del feed** (lunes y viernes 10 AM, autoPublish true), porque ahí sirve que salgan solos a la hora óptima. Máximo ~10 al mes. Antes de programar, cuenta con `getScheduledPosts` (desde el día 1 del mes) las publicaciones ya publicadas o pendientes no borrador; si llegan a 18, el carrusel también se entrega al dueño a mano.
- Octubre 2026 ya gastó su cupo (20): hasta el 1 de noviembre todo se entrega a mano.
- Banco de reels listos con su texto: `Reels/banco.md`. Úsalo antes de crear un reel nuevo y mueve a "Publicados" lo entregado.

Si se programa en Metricool:

1. Guarda los JPG (calidad 90) en `Historias/AAAA-MM-DD/` o `Feed/AAAA-MM-DD/`, haz commit y push a `main`.
2. URL para Metricool: `https://raw.githubusercontent.com/matiasndc98-design/spartans-media/main/<ruta>`.
3. `createScheduledPost` con `blogId 7278335`, `providers [{"network":"instagram"}]`, `publicationDate {dateTime, timezone:"America/Santiago"}`.
   - Historia: `instagramData {"type":"STORY","isAiGenerated":false}`, sin `text`. Una historia por post, espaciadas **2 minutos** en orden. Si hay que corregir una historia de una secuencia ya programada, no edites solo esa: pasa toda la secuencia a borrador y créala completa de nuevo (editar cambia el orden de publicación en Metricool).
   - Carrusel: `instagramData {"type":"POST","isAiGenerated":false}`, varias URLs en `media`, con `text` (caption).
4. Antes de crear, revisa con `getScheduledPosts` lo programado y con `getAnalyticsDataByMetrics` (IGST02, IGST05, IGST07; últimos 2 días) las historias ya publicadas, incluidas las que sube el dueño a mano, para no repetir tema ni producto. Metricool sincroniza las historias publicadas con algo de retraso.
5. Historias interactivas: la pregunta de un quiz no puede tener la respuesta a la vista en la misma imagen (ej. una etiqueta que dice "200 servings"). Historias interactivas (encuesta, quiz, "esto o esto", preguntas): prográmalas con `autoPublish: false`. Metricool le manda un aviso a la app del dueño y él la publica a mano desde Instagram, agregando el sticker (encuesta, quiz o pregunta) y hashtags escondidos. Diseña esas pantallas dejando un espacio libre de unos 300 px de alto para el sticker. El resto de las historias va con `autoPublish: true`. En el resumen final, avisa qué historias quedaron en modo aviso y qué sticker poner.

## Robot propio (alternativa gratis a Metricool)

`Robot/` publica en Instagram desde GitHub Actions cada 15 minutos lo que esté en `Robot/cola.json` (ver `Robot/LEEME.md`). Cuando los secretos `IG_TOKEN` e `IG_USER_ID` estén configurados (el dueño avisa), programa ahí en vez de Metricool: agrega elementos `{"id","cuando" (ISO con -03:00),"tipo" HISTORIA|POST|CARRUSEL|REEL,"archivos":[rutas del repo],"texto","estado":"pendiente"}` y haz push. Revisa en la cola los elementos con `estado: error` y corrígelos. Piezas con stickers o música van igual a Metricool en modo aviso o se le mandan al dueño.

## Calendario (horarios óptimos según Metricool)

| Día | Feed | Historias | Hora |
| --- | --- | --- | --- |
| Lunes | Carrusel educativo | Encuesta / tema de la semana | 10:00 |
| Martes | Reel animado educativo | Pregunta frecuente: serie "Pregunta espartana" (responde una duda que llegó en la caja de preguntas del martes anterior; cierra con caja de preguntas) | 18:00 |
| Miércoles | Foto de producto (1 imagen, por Metricool autoPublish, desde el 9 nov) | Producto de la semana (sin precio) | 10:00 |
| Jueves | Reel animado (producto o comparativa) | Detrás de la tienda | 18:00 |
| Viernes | Carrusel de producto o comparativa | Combo / promoción real | 10:00 |
| Sábado | Foto o carrusel corto por Metricool autoPublish 10 AM (desde el 21 nov) + reel a mano si hay | Quiz o "esto o esto" | 10:00 |
| Domingo | — | Resumen y llamado al DM | 10:00 |

Temas: semana 11–17 oct creatina (incluye Finaflex 1 kg); 18–24 oct proteína (Whey USN, ISO 100, Nitro Tech, barra Space Protein); 25–31 oct energía para entrenar (Lipo 6, Guaraná Shot); 1–7 nov base y constancia (multivitamínico, Omega 3, stacks). El 11 oct se publicó el lanzamiento de los productos nuevos. Plan detallado: https://claude.ai/code/artifact/1d8386c5-c08a-4f94-b6d2-ec741c11f133

Ajustes del informe semanal (vigentes desde el 12 oct; ver `informes.md`):
- Todos los días la última historia lleva un sticker (encuesta, slider o pregunta), con el espacio libre de ~300 px; no solo lunes y sábado. Indica en "QUÉ SUBIR MAÑANA" qué sticker poner.
- Cada caption de carrusel y reel cierra con un llamado de palabra clave ("Comenta CREATINA y te mando por DM cuánto te dura") y pide guardarlo.
- En "QUÉ SUBIR MAÑANA" recuérdale al dueño compartir cada carrusel y reel en sus historias el mismo día (sticker de publicación nueva).

Ajustes del informe del 19 oct (vigentes desde el 19 oct):
- Confirmar lo publicado: Metricool no registró ningún carrusel ni reel del 12 al 18 oct (último: reel del 11). Antes de preparar el día, revisa con `getAnalyticsDataByMetrics` (IGPO02/IGPO07 posts e IGRE02 reels, últimos 3 días) si aparecen el carrusel y el reel entregados. Si falta alguno, no hagas uno nuevo encima: vuelve a ponerlo primero en el zip del día siguiente y avísale al dueño en "QUÉ SUBIR MAÑANA" ("el reel del sábado no aparece publicado"). Cierra cada "QUÉ SUBIR MAÑANA" pidiéndole que responda "subido" cuando lo publique.
- Reels con gancho en el cuadro 0: el reel del 11 oct tuvo 3,8 s de visualización promedio sobre 21 s. El texto gancho (pregunta o dato) debe leerse completo desde el primer cuadro, sin animación de entrada, y el reel dura 12–15 s (en reels de producto, máximo 4 productos a 2,5 s cada uno).
- Más material real: el mejor día de la semana (mié 14, 157 personas) fue el de la foto real del dueño con el Finaflex. Cada semana al menos 2 piezas con foto o video real del dueño (manos, pedidos, tienda). En el "QUÉ SUBIR MAÑANA" del domingo pídele 2–3 fotos o clips cortos para la semana.

Ajustes del informe del 26 oct (vigentes desde el 26 oct):
- Metricool no registra ningún carrusel ni reel desde el 11 oct, nunca ha registrado historias, y el alcance cayó a 11 personas del 19 al 25 oct (0 del 22 al 24). Hasta que el dueño confirme qué subió, cada "QUÉ SUBIR MAÑANA" le pide una captura de Estadísticas de Instagram (últimos 7 días) y, si sí publicó, que reconecte Instagram en Metricool.
- Paquete diario liviano mientras no se confirme lo publicado: 1 pieza principal (carrusel o reel) + máximo 3 historias (la última con sticker). Que subirlo tome menos de 5 minutos.
- **1 nov: el dueño confirmó que no ha subido nada de lo entregado desde el 11 oct** (por eso Metricool no registraba nada). Ya no pedir captura de estadísticas por eso. Lo entregado del 12 al 31 oct quedó sin publicar, pero NO se reutiliza (el dueño lo encontró infantil, ver DIRECCIÓN VIGENTE). Mantener el paquete diario liviano.
- Lunes 2 nov: el carrusel va sí o sí por Metricool con autoPublish true (cupo nuevo de noviembre) como prueba de que publica y mide. Esa semana, al menos una pieza con foto real del dueño (el mejor día sigue siendo el 14 oct, foto real con el Finaflex).

Ajustes del informe del 2 nov (vigentes desde el 2 nov):
- Verificar la prueba de Metricool: el martes 3, antes de preparar el día, confirma con `getAnalyticsDataByMetrics` (IGPO02/IGPO14) y `getScheduledPosts` que el carrusel "La base" del lun 2 nov 10 AM salió. Si no aparece o quedó en error, avísale al dueño en "QUÉ SUBIR MAÑANA" que reconecte Instagram en Metricool y no programes el carrusel del viernes hasta que publique bien.
- Paquete aún más corto: 1 sola pieza por día, la más importante primero (carrusel o reel, o 2 historias en días sin pieza principal). La última historia del día igual lleva sticker cuando haya historias.
- Propuesta pendiente de respuesta del dueño: publicar también los reels por Metricool con autoPublish true y sonido original (sin su música), para que salgan aunque él no alcance a subirlos (unos 8 reels + 8 carruseles = 16, bajo el tope de 18). Pregúntaselo en el "QUÉ SUBIR MAÑANA" del martes 3; hasta que diga que sí, los reels siguen a mano.

Ajustes del informe del 9 nov (vigentes desde el 9 nov):
- Lo único que Metricool registra son los carruseles que salen solos (lun 2 y vie 6). Los reels del jue 5 y sáb 7 y todas las historias entregadas a mano no aparecen (0 reels, 0 historias), y los días sin publicación automática el alcance cae a 3–5 personas. Por eso: **miércoles 10 AM, una foto de feed por Metricool con autoPublish true** (1 imagen 4:5, estilo sobrio, producto de la semana; prioridad foto real del dueño, si no `Fotos/` o un póster nuevo). Cupo: con lun + mié + vie quedan ~12 de 20 en noviembre, bajo el tope de 18.
- Comentarios, guardados y compartidos siguen en 0 pese al "Comenta PALABRA". Probar un llamado de menor esfuerzo: la última lámina y el caption terminan en una pregunta de respuesta de una palabra o un número ("¿Cuál es la tuya? 1, 2, 3 o 4") en vez de "comenta X y te mando por DM". Mantener "guárdalo".
- La propuesta de publicar los reels por Metricool (pendiente desde el 3 nov) sigue sin respuesta. Volver a preguntarla en cada "QUÉ SUBIR MAÑANA" como pregunta de sí/no, al principio del mensaje; hasta que diga que sí, siguen a mano.

Ajustes del informe del 16 nov (vigentes desde el 16 nov):
- Sigue igual: Metricool solo registra lo automático (3 piezas del 9 al 15 nov); 0 reels y 0 historias. Los días sin publicación automática (jue 12, sáb 14) la cuenta llegó a 5–6 personas. Por eso **sábado 10 AM también una pieza de feed por Metricool con autoPublish true** (foto 4:5 o carrusel corto, estilo sobrio, rotando producto; puede salir de `Fotos/` o `Feed/Banco/` si no hay tiempo). Cupo nov con lun + mié + vie + sáb: ~14 de 20, bajo el tope de 18 (cuenta igual con `getScheduledPosts` antes de programar).
- El carrusel panorámico continuo "Cuatro creatinas" (lun 9) fue el mejor del mes: 91 personas (2,5× los demás) y el primer guardado. Repetir **un carrusel panorámico continuo por semana** (el próximo: viernes 20 nov, proteína) con un dato útil para guardar en la portada (cuánto dura, porciones, días).
- Llamados: ninguno logró comentarios. El de códigos ("1D") tuvo 0 interacciones: no usar códigos ni respuestas compuestas. Usar una sola pregunta de una palabra con 2 opciones (A o B) y mantener "guárdalo".

Ajustes del informe del 23 nov (vigentes desde el 23 nov):
- El sábado automático funcionó: sáb 21 llegó a 32 personas (vs 6 el sáb 14). Se mantiene lun + mié + vie + sáb. Martes y jueves siguen en 4–5 personas, pero el cupo no da para más (diciembre con 4 días = 17 de 20). Por eso, en cada "QUÉ SUBIR MAÑANA", junto a la pregunta de los reels, pídele al dueño activar el robot gratis (secretos `IG_TOKEN` e `IG_USER_ID`, ver `Robot/LEEME.md`) para publicar solo martes y jueves.
- El panorámico del vie 20 ("Un scoop + 5 g", combo) no repitió: 28 personas vs 91 de "Cuatro creatinas". La diferencia: la portada de creatinas tenía un número comparativo para guardar (de 60 a 200 días). **Panorámico del viernes 27 nov**: portada con una comparación numérica entre productos (días o entrenamientos que dura cada envase según su porción del catálogo), no un eslogan.
- Las preguntas de una palabra tampoco dieron comentarios (0 en las 4 piezas). Probar una acción orientada a envíos: caption y última lámina terminan en "Mándaselo a quien entrena contigo." + "Guárdalo." (sin pregunta). Una sola acción, nada más.

Ajustes del informe del 7 dic (vigentes desde el 7 dic):
- **Instagram está desconectado de Metricool** (la marca figura "sin redes conectadas"; sáb 28 y lun 30 nov en ERROR; Metricool ya no entrega ninguna métrica, ni las de noviembre). Mientras siga así: cada "QUÉ SUBIR MAÑANA" **abre** con el pedido de reconectar (https://app.metricool.com/brands/connections?blogId=7278335, 2 minutos) antes que cualquier otra cosa, y todo se entrega a mano. Antes de preparar el día, prueba `getBrandSettings`: si ya responde con Instagram, vuelve a programar lun/mié/vie/sáb 10 AM por Metricool ese mismo día.
- Sin Metricool no hay forma de medir: en el "QUÉ SUBIR MAÑANA" del domingo pídele una captura de Estadísticas de Instagram (últimos 7 días) y, cada día, que responda "subido" con lo que publicó. Si no confirma nada en 3 días, el paquete del día siguiente vuelve a poner primero la pieza principal no confirmada en vez de una nueva.
- Primera pieza automática al reconectar: un panorámico con comparación numérica en la portada (el formato con más alcance: "Cuatro creatinas", 91 personas). Mientras tanto se mantiene el llamado "Mándaselo a quien entrena contigo. Guárdalo."

Ajustes del informe del 14 dic (vigentes desde el 14 dic):
- Segunda semana sin datos: Instagram sigue desconectado de Metricool (getBrandSettings: "sin redes conectadas"; 0 en todas las métricas) y el dueño no ha respondido "subido" ni mandado captura desde el 28 nov. El robot gratis corre en GitHub Actions pero con la cola vacía (sin secretos confirmados).
- **Pausa de piezas nuevas:** hasta que el dueño responda algo (reconexión, "subido", captura o secretos del robot), no se diseñan piezas nuevas. Cada día se reenvía la pieza principal pendiente más reciente (primero el panorámico "Proteína por scoop" del lun 14, luego el reel "¿Cuál te dura más?", la foto uva, el carrusel "Creatina. Lo justo.") con sus 2 historias ya hechas. El "QUÉ SUBIR MAÑANA" queda en 3 líneas: 1) reconectar Metricool (enlace) **o** activar el robot (IG_TOKEN e IG_USER_ID, `Robot/LEEME.md`); 2) la pieza del día; 3) responder "subido".
- Primera pieza automática al reconectar (o al activar el robot): el panorámico "Proteína por scoop" (Feed/2026-12-14/, portada 22 · 25 · 30), a las 10 AM del siguiente lunes, miércoles, viernes o sábado. Se retoman las piezas nuevas al día siguiente de esa confirmación.

Ajustes del informe del 28 dic (vigentes desde el 28 dic):
- Tercera semana sin datos (21–27 dic): Instagram sigue desconectado de Metricool (getBrandSettings: "sin redes conectadas"; todas las métricas en 0; planificador vacío) y la cola del robot sigue vacía. El dueño no responde desde el 28 nov (un mes). Sigue la pausa de piezas nuevas y la rotación de reenvíos.
- **Menos mensajes:** mientras no responda, la tarea diaria entrega paquete solo para **lunes, miércoles y viernes** (los días que eran automáticos); martes, jueves, sábado y domingo no se manda nada. Así el pedido no se pierde entre mensajes diarios sin respuesta.
- **Pedido de una sola palabra:** cada "QUÉ SUBIR MAÑANA" abre con "Responde SÍ si sigues usando estos paquetes (o NO para pausarlos)." y luego el enlace para reconectar Metricool (enero trae cupo nuevo: 0 de 20). Cualquier respuesta del dueño levanta la pausa; con "NO", se dejan de enviar paquetes hasta que escriba.
- Al reconectar se mantiene lo del 14 dic: primero el panorámico "Proteína por scoop" a las 10 AM del siguiente lun/mié/vie/sáb y luego se retoman las piezas nuevas y los 4 días automáticos.

Reels: animados con `kit/build/reel.py` (base). **Variar el tipo** (pedido del dueño), sin repetir el mismo tipo dos veces seguidas: educativo con cálculo (`reel_proteina.py`, el que más le gustó: gancho con pregunta → dato con fuente → ejemplo → cómo aplicarlo → remate con producto), comparativa con barras (`reel_creatinas.py`), lista de errores para guardar (`reel_errores_creatina.py`), POV con batería (`reel_pov_energia.py`), lanzamiento de productos (`reel.py`). Otras ideas: mito o verdad rápido, antes de entrenar vs después, "esto o esto", checklist del bolso del gym, cuenta regresiva. 12–15 s con gancho legible desde el cuadro 0 (ajuste del 19 oct), con sonido original (`kit/build/sonido.py`, se agrega solo al renderizar: solo efectos sincronizados con cada animación, SIN música ni base: la música la pone el dueño en Instagram), se entregan al dueño para que los suba a mano. Próximo paso para innovar: editar clips reales del dueño (manos, scoop, shaker, pedidos; ASMR). En reels de producto, cada producto en pantalla 2,5 s (decisión del dueño). Cada reel nuevo debe mejorar algo respecto del anterior (ritmo, gancho, transición o dato). Si el dueño manda video real, se edita y se prioriza. Las historias interactivas van en modo aviso (`autoPublish: false`, ver Cómo publicar) para que el dueño agregue el sticker.

## Hashtags

Máximo 5 hashtags por caption (Instagram limita a 5 y no dan alcance): 1 grande, 2 de nicho y 2 locales. Etiqueta la ubicación (Caldera o Copiapó). Grandes: #gym #fitness #suplementos. Nicho: #suplementosdeportivos #suplementoschile #proteina #creatina #wheyprotein #hipertrofia. Locales: #caldera #copiapo #atacama #suplementoscaldera #gymcaldera #spartans. Agrega la marca del producto cuando corresponda (#dymatize #muscletech #usn #nutrex).

## Estructura del repositorio

- `Feed/` — publicaciones del feed: `Feed/AAAA-MM-DD/` por fecha (solo piezas nuevas, nunca copias de láminas del catálogo) `Feed/Banco/` (piezas sueltas aprobadas por el dueño, sin fecha: pósters de producto `poster.py`, sin frases estoicas: esas van a `Estoico/`) y `Feed/Catalogo/` (portada + una lámina por producto + cómo comprar, generado con `kit/build/slides.py`). No repetir imágenes en dos carpetas: si una pieza usa láminas del catálogo, se referencian desde `Feed/Catalogo/`.
- `Historias/` — historias: `Historias/AAAA-MM-DD/` por fecha, `Historias/Series/` reutilizables y `Fijas/stock_disponible.jpg`.
- `Estoico/` — piezas para una futura cuenta aparte de contenido estoico del dueño (NO para @spartan_fitness_spa). Estilo `kit/build/aesthetic.py` (papel beige, tipografía negra, acento naranjo), que le encantó ("Molon labe").
- `Destacadas/` — portadas e historias fijas de las destacadas.
- `Logo/` — logo oficial: `logo_spartans.svg` (vector), `logo_spartans_transparente.png`, `logo_spartans_perfil.png` (foto de perfil).
- `Fotos/` — fotos de producto 4:5 sobre negro.
- `Reels/` — reels: `Reels/Por_subir/` (listos, nombre `AAAA-MM-DD_tema.mp4` con la fecha en que tocan), `Reels/Publicados/` (se mueven ahí al entregarlos) y `Reels/banco.md` (texto de cada uno).
- `Robot/` — robot de publicación gratis (cola.json, scripts) y `.github/workflows/`.
- `kit/` — scripts, fuentes, íconos e imágenes recortadas (`kit/build/p_*.png`).
- `CLAUDE.md` (guía), `registro.md` (lo publicado), `informes.md` (informe semanal de los lunes), `README.md` (mapa para el dueño) son los únicos archivos en la raíz.
Mantén este orden: nada suelto en la raíz, nombres de carpeta con mayúscula inicial, y borra versiones descartadas.

## Innovar siempre

Antes de diseñar una serie nueva, busca en internet (WebSearch) tendencias recientes de contenido de marcas de suplementos y fitness en Instagram (formatos de historias, ganchos, reels que funcionan) y aplica al menos una idea nueva, respetando las reglas de confianza. Si una imagen oficial de producto de mejor calidad está disponible, pídesela al dueño (el entorno no puede descargar imágenes de sitios externos).

## Registro de lo publicado

Agrega una línea por pieza en `registro.md` (fecha · formato · tema · archivos) para no repetir ideas.
