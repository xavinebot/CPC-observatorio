# DECISIONES.md — qué proponía el concepto, qué se eligió y por qué

Cada punto dice: **lo que proponía la idea inicial**, **qué alternativas se miraron** y **qué se hizo**. En lenguaje
normal, sin jerga. Fecha: 11 y 12 de septiembre de 2026.

---

## 1. ¿Dónde vive el proyecto?

**El concepto decía:** recolectores en Python, datos en el propio repositorio, un plugin ligero de WordPress.

**Alternativas:** meterlo todo en el monorepo de plugins que ya existe; o al revés, hacer una web aparte.

**Decisión:** se parte en dos.

- Los recolectores y los datos van en un repositorio nuevo, `CPC-observatorio`, fuera de Google Drive (git y Drive
  se pelean y ya hubo problemas antes).
- El plugin de WordPress va **dentro** del monorepo `CPC-plugins`, en `plugins/cpc-observatorio`, porque así se
  despliega a staging con el circuito que ya funciona (empujar los cambios y el despliegue a staging es automático,
  producción solo con botón).

**Por qué:** los datos cambian cada día y el código del plugin casi nunca. Mezclarlos haría que cada dato nuevo
disparase un despliegue a la web. Separados, la web solo lee un fichero y el plugin se toca cuando hay que cambiar
el diseño.

## 2. ¿Base de datos o ficheros?

**El concepto decía:** CSV/JSON en el repositorio, sin base de datos. **Se mantiene.**

Una serie es un fichero de texto con dos columnas, fecha y valor. Con 96 series y datos desde 1960, todo junto pesa
unos pocos megas. Ventajas concretas: cada cambio queda en el historial de git (se ve qué dato cambió y cuándo, y se
puede volver atrás), no hay nada que administrar ni que pueda corromperse, y el usuario puede abrir cualquier fichero
con el Bloc de notas o Excel. Una base de datos sería una pieza más que mantener sin ganar nada.

## 3. ¿Cómo lee la web los datos?

**El concepto decía:** un plugin que lee los datos, los cachea y muestra gráficos y tablas.

**Alternativas:** (a) que el plugin lea los ficheros del repositorio por internet; (b) subir los datos al servidor
por el mismo despliegue; (c) meter los datos en la base de datos de WordPress.

**Decisión:** (a). El repositorio de datos es **público**, y el plugin descarga un fichero JSON por país y lo guarda
en caché seis horas. Si GitHub no responde, el plugin sigue mostrando la última copia buena que guardó.

**Por qué:** la web no necesita permisos ni claves para leer un repositorio público, el servidor no tiene que
guardar nada y la página no depende de que un despliegue haya ido bien. Además hace el proyecto transparente, que es
la mitad del valor de un observatorio.

## 4. Comparar combustibles: la decisión más importante del contenido

**El concepto decía:** combustibles comparables en la misma unidad, €/kWh.

**Problema:** €/kWh a secas no es comparable. Un kilo de pellet tiene 4,8 kWh, pero una estufa de pellets aprovecha
el 88 %; una chimenea abierta de leña aprovecha el 15 %. Y un kWh de electricidad en un radiador rinde el 100 %,
pero con una bomba de calor rinde el 300 %.

**Decisión:** se compara en **euros por kWh de calor útil**: el precio dividido por los kWh que de verdad llegan a la
habitación con un aparato típico. La tabla de rendimientos y poderes caloríficos está publicada en la página de
metodología, con su fuente, y se puede cambiar en un sitio único. La electricidad aparece dos veces: con radiador y
con bomba de calor, porque la diferencia es enorme y omitirla sería engañoso.

**Por qué:** es el número que responde a la pregunta que se hace el lector ("¿con qué me sale más barato calentar la
casa?") y a la vez es honesto, porque se ve de dónde sale cada factor.

## 5. El precio de la luz: dos series, no una

**El concepto decía:** electricidad vía la API de ESIOS de Red Eléctrica, que necesita token.

**Alternativas miradas:** ESIOS (token por correo), la API abierta REData de Red Eléctrica (sin token), OMIE, la
CNMC y Eurostat.

**Decisión:** ninguna sola sirve, así que se publican dos cosas distintas y bien etiquetadas:

- **Lo que paga de verdad un hogar**, con impuestos y peajes: Eurostat, semestral, desde 2007, para los seis países.
  Es la serie que entra en la comparativa de combustibles.
- **El dato vivo diario**: la tarifa regulada PVPC y el mercado mayorista, de la API abierta de Red Eléctrica, con la
  advertencia de que es solo el término de energía.

**Por qué no ESIOS:** habría que pedir un token por correo y esperar días, y no aporta nada que la API abierta no dé.
Se documenta por si algún día se necesita el precio de Canarias o Baleares.

**Por qué no mostrar solo el precio mayorista:** es menos de la mitad de lo que se paga. Publicarlo como "el precio
de la luz" sería el error típico de los medios y restaría credibilidad.

## 6. Pellet: recogido pero no publicado

**El concepto decía:** índice trimestral de AVEBIOM, publicado en PDF; y en la conversación previa se propuso
rasparlo, incluso con ayuda de la API de Claude si cambiaba el diseño del PDF.

**Lo que se encontró:** el PDF se lee bien y trae el histórico completo (pellet desde 2012, hueso y astilla desde
2014), pero **el aviso legal de AVEBIOM exige autorización escrita previa** para reproducir sus contenidos.

**Alternativas:** publicar igualmente citando la fuente (lo hacen varios medios); usar otra fuente; no publicarlo.

**Decisión:** se construye el recolector y se carga el histórico, pero la serie queda **marcada como no publicable**:
en la web aparece como "pendiente" y no se ofrece descarga. Hay que escribir a AVEBIOM pidiendo permiso. Con un sí
por escrito, se activa cambiando una palabra en la configuración.

**Por qué:** que otros lo hagan no es una autorización, y el proyecto va a pedir enlaces y credibilidad a gente del
sector. Empezar incumpliendo el aviso legal de la asociación de la biomasa española sería un mal negocio.

**Desenlace (14 de septiembre de 2026): AVEBIOM dijo que sí.** Contestaron al correo aceptando las tres condiciones
que se les proponían, y las diez series ya están publicadas. Piden que el enlace vaya a su portal de índices y no al
PDF, y no se ofrece CSV de sus datos. Detalle en FUENTES.md. La apuesta de pedir permiso en vez de copiar salió
bien y además deja una relación abierta con la asociación del sector, que era la mitad del motivo.

El mismo criterio se aplica al pellet alemán de C.A.R.M.E.N. (piden "consulta previa" para uso comercial). El índice
austriaco de proPellets sí se publica, porque su aviso permite el uso citando la fuente, pero sin CSV descargable.

## 7. Leña: sí al índice propio, pero con límites estrictos

**El concepto decía:** índice propio raspando tiendas y normalizando a €/kg con transporte incluido, usando la API
de Claude. Y pedía evaluar viabilidad técnica y legal antes de construirlo.

**Lo que se comprobó, tienda por tienda:** de una veintena de tiendas españolas, cinco publican precio, kilos y
condiciones de envío de forma utilizable y no prohíben la extracción. Las grandes superficies quedan fuera: Amazon y
Leroy Merlin lo prohíben expresamente en sus condiciones, y además bloquean por medios técnicos.

**Decisión:** se construye, con estas reglas (detalle en FUENTES.md):

- Dos series separadas que no se mezclan: palet entregado y saco pequeño sin portes.
- Mediana **entre tiendas**, no entre productos.
- Solo kilos declarados por el vendedor. Nada de convertir litros o metros cúbicos: el error sería del ±15 %.
- Se publica el agregado con el número de tiendas; **nunca** una tabla de precios por tienda con nombre.
- Si una semana no hay tiendas suficientes, no se publica dato y llega un aviso. Nunca se rellena.
- Se respeta robots.txt en cada ejecución y no se sortea ningún bloqueo.

**Sobre la API de Claude:** sí se usa, pero solo para lo que hace falta, interpretar el texto de la ficha ("palet de
60 sacos de 15 kg de roble al 18 % de humedad"). Con reglas fijas esto se rompe cada vez que una tienda cambia una
palabra. El resultado se guarda en caché, así que solo se paga por producto nuevo: menos de 0,10 € al mes. Si no hay
clave configurada, el sistema sigue con reglas y lo dice.

**Lo que se descartó:** hacer el índice también en Francia, Italia, Alemania y Portugal. En Francia y Alemania ya
existen barómetros propios y en Italia y Portugal el mercado online es local. No aporta nada.

## 8. Materias primas para profesionales

**El concepto decía:** índices industriales del INE y Eurostat, y materias primas como el litio, "comprobar si hay
fuente libre; si no, descartarlo y documentarlo".

**Decisión:** siete índices del INE para España (vidrio plano, vidrio técnico, vidrio, siderurgia, estufas y
cocinas, radiadores y calderas, aislantes y refractarios), los mismos de Eurostat para Francia, Italia y Alemania
(para poder decir "las estufas alemanas se encarecen más que las españolas"), y cuatro materias primas del Banco
Mundial que van por delante: gas europeo, mineral de hierro, Brent y cobre.

**Descartados con su motivo:** el litio (sin fuente mensual gratuita y casi irrelevante para el sector), el precio
del acero europeo (de pago; cubierto por los índices oficiales de siderurgia) y los derechos de emisión de CO2
(ninguna fuente gratuita con licencia clara para publicarlos).

## 9. ¿Cuántas páginas? La decisión de SEO

**El concepto decía:** pocas páginas y mucho valor, por ejemplo una por país o idioma más una de metodología.

**Alternativas:** una página por combustible (más palabras clave, más riesgo de páginas flojas); una página por
provincia o por fecha (descartado de entrada, no hay datos y sería basura).

**Decisión:** **siete páginas en total**: una principal por idioma (cinco), una de metodología y una para
profesionales. La página principal de cada idioma lleva la comparativa, todas las series de combustibles de ese
país, las tablas y las descargas.

**Por qué:** la web ya tiene miles de páginas sin indexar; añadir cuarenta páginas de datos empeoraría eso. Y el
valor está en tener todo junto y bien presentado, que es exactamente lo que busca quien enlaza.

## 10. Gráficos: dibujados en el servidor, no con una librería

**El concepto decía:** gráficos rápidos, datos también en tabla HTML y no solo en gráficos de JavaScript.

**Alternativas:** una librería de gráficos (Chart.js, ApexCharts) o dibujar en el servidor.

**Decisión:** el servidor dibuja el gráfico como imagen vectorial (SVG) dentro del propio HTML, y un fichero de
JavaScript propio de 6 KB añade solo dos cosas: la etiqueta al pasar el ratón y los botones de rango. Sin ninguna
librería externa.

**Por qué:** Google ve el gráfico y la tabla sin ejecutar nada; la página carga sin esperar a ningún script; y no
hay una dependencia de terceros que actualizar cada año. Además el CSS y el JS solo se cargan en las páginas del
observatorio, así que el resto de la tienda no se entera. Esto último era un requisito.

## 11. Avisos: Telegram, y uno solo por ejecución

**El concepto decía:** bot de Telegram, valorando alternativas.

**Alternativas:** correo (lo más simple, pero se pierde entre el resto), Telegram (llega al móvil, gratis, y permite
botones), o las notificaciones que GitHub ya manda cuando algo falla.

**Decisión:** Telegram con botones de "aprobar" y "descartar" directamente en el mensaje, más el correo automático de
GitHub como segunda red por si el propio aviso fallara.

**Corrección aplicada durante el desarrollo:** la primera versión mandaba un mensaje por cada serie en cuarentena y
en la carga inicial llegaron decenas de golpe. Ahora se manda **un solo mensaje por ejecución** con todas las series
afectadas y sus botones.

## 12. La cuarentena y la carga del histórico

**El concepto decía:** validar antes de guardar, incluida una variación máxima respecto al dato anterior.

**Problema que apareció:** al cargar veinte años de historia, la regla de "no más de un 30 % de golpe" marcaba como
sospechosos los saltos **reales** de la crisis energética de 2022.

**Decisión:** la regla de variación máxima se aplica en las ejecuciones normales, que es cuando protege de un error
de lectura, pero **no** al cargar el histórico oficial de una fuente. El resto de comprobaciones (formato, rango
lógico, fecha no futura, volumen mínimo de registros) se aplican siempre.

**Por qué:** en la carga inicial no hay ningún "último valor bueno" que proteger y los datos vienen del fichero
oficial completo. Mantener la regla ahí solo generaba ruido y enseñaba al usuario a ignorar los avisos, que es lo
peor que le puede pasar a un sistema de alertas.

## 13. Ejecución programada: GitHub Actions

**El concepto decía:** GitHub Actions. **Se mantiene**, con dos frecuencias:

- **Cada día** a las 5:40 (hora peninsular): todo lo que puede cambiar a diario o casi.
- **Los lunes**: la pasada de tiendas de leña (la leña no cambia de precio a diario) y el resumen semanal de "todo
  va bien", que es lo que avisa de que el sistema ha dejado de ejecutarse.

**Por qué GitHub Actions y no el servidor:** el hosting es compartido y ya va justo de CPU; meterle ahí un proceso
diario que descarga ficheros de varios megas sería empeorar un problema que ya existe. En GitHub es gratis para este
volumen, funciona con el ordenador apagado y avisa por correo si falla.

**Aviso conocido:** GitHub desactiva las tareas programadas de un repositorio si pasan 60 días sin actividad. El
resumen semanal escribe en el repositorio cada lunes, así que la actividad nunca se detiene sola.

## 14. Lo que NO hace el plugin, a propósito

No toca precios, ni carrito, ni checkout, ni geolocalización, ni el configurador de medidas. No añade nada al resto
de páginas de la tienda: su CSS y su JavaScript solo se cargan donde está el shortcode. No escribe en la base de
datos más que su propia caché y sus ajustes. Y no interfiere con la caché de página: es contenido que cambia una vez
al día como mucho.

## 15. Enlaces hacia la tienda

**El concepto decía:** enlazado hacia la tienda, natural y útil; y los enlaces desde páginas existentes, propuestos
por escrito pero no aplicados.

**Decisión:** las páginas nuevas llevan un bloque al final con el enlace a la tienda, redactado como lo que es: si
tienes chimenea y el cristal está roto o ahumado, aquí se corta a medida. Los enlaces **desde** páginas existentes
están propuestos en INFORME.md y **no se han aplicado**, porque tocar las páginas que se están midiendo rompería la
medición de octubre.

## 16. Una serie de otro país dentro de una página (Austria en la alemana)

**El problema:** Alemania no tiene ninguna serie de precio del pellet que se pueda reutilizar. La de C.A.R.M.E.N.
e.V. pide consulta previa para uso comercial y sigue **recogida pero sin publicar**. Y el pellet es, después de la
leña, lo que más busca un lector alemán.

**Decisión (14 sep 2026): sí se publica una serie de otro país, pero diciéndolo.** En la página alemana aparece el
índice de proPellets Austria, con tres condiciones que no se negocian:

1. **Dicho en el propio texto** que es austriaco y que **no es un precio alemán**, con el motivo (los dos países
   compran en buena medida en el mismo mercado) y la metodología (más de 50 distribuidores, pellet ENplus A1 a
   granel, pedidos de 6 t, base enero de 2006).
2. **Sin descarga.** proPellets autoriza el uso citando la fuente, no la redistribución: la serie va con
   `redistributable=False`, así que no genera CSV ni declara descarga en el marcado de datos. Hay un test que lo
   comprueba en cada despliegue.
3. **En el marcado de datos, su país es Austria**, no Alemania. Quien lea el conjunto de datos ve lo mismo que
   quien lee la página.

**Lo que NO se hace:** dar el número austriaco como alemán, ni mezclarlo en la misma línea del gráfico con datos
alemanes, ni meterlo en la comparativa de euros por kWh útil de Alemania. Un dato de otro país sirve de referencia;
no sirve para responder "cuánto cuesta calentar mi casa aquí".

**Regla general que queda:** una serie de un país puede aparecer en la página de otro **solo** si se dice de dónde
es, por qué está ahí y qué no se puede concluir de ella.

## 17. España no aparece en la comparación europea de la leña, y se dice por qué

Eurostat no publica para España la subclase de leña y pellet del índice armonizado; el INE no la desglosa. La
tentación es no mencionar a España y que nadie se pregunte nada. **Decisión: nombrarlo.** La nota de la tabla dice
que España falta y por qué, y aprovecha para decir que para España hay algo mejor, precios en euros por kilo del
índice de AVEBIOM. Un hueco explicado da más confianza que una tabla que disimula.

## 18. Quién es "el vecino" lo decide la página, no el catálogo

La página de profesionales existía solo para España y, dentro de ella, había una familia llamada "los mismos
índices en Francia, Italia y Alemania". Esa etiqueta estaba escrita en el catálogo, serie por serie: el índice del
vidrio francés era, para siempre, una serie de comparación.

Al montar la página para los cinco países eso deja de funcionar: **el índice del vidrio francés es el dato propio
de la página francesa y la comparación en la española**. Es la misma serie y tiene que salir en dos sitios
distintos según quién la mire.

**Decisión (15 sep 2026): cada serie lleva en el catálogo su familia natural** —el vidrio con el vidrio, el acero y
las estufas con lo que compra un fabricante, la energía con la energía— y **es la página la que marca como "vecina"
todo lo que no es de su país** al cargar los datos. Las materias primas del vitrocerámico son de comercio exterior
de la Unión Europea, así que cuentan como propias en los cinco.

**El bloque de comparación pasa a ser un gráfico por rama**, no uno con cuarenta líneas: el vidrio con el vidrio de
los otros cuatro países, el acero con el acero. Mezclar ramas en un eje no compara nada. Una rama con una sola
serie no sale: una línea suelta no es una comparación. Y esos gráficos van sin tabla y con seis años en vez de
diez, porque son una docena en la misma página y los números de cada serie están en la página de su país y en su
CSV.

**Lo que NO se hace:** inventar el dato que un país no publica. Portugal solo da el vidrio, así que la página
portuguesa tiene una sección propia corta y un bloque de comparación largo. Se ve el hueco, que es la verdad.

## 19. Cuando un mes tiene dos precios, vale el que está en vigor

El precio regulado del butano se revisa cada dos meses, pero algunos meses cambia **dos veces**: el fichero de la
CNMC trae entonces dos filas con la misma fecha y distinta "Entrada en vigor". Se guardaban las dos y se quedaba
una u otra según el orden del fichero, así que unos meses llevaban el precio de principios de mes y otros el de
mediados. En septiembre de 2026 eso hizo que la web enseñara **1,4362 €/kg cuando desde el día 15 el precio era
1,5073**: un 5 % de diferencia en el dato más consultado de la página española.

**Decisión (17 sep 2026): de cada mes se guarda la última revisión que entró en vigor.** Es la que responde a la
pregunta que trae al lector, que es cuánto cuesta ahora, no cuánto costaba el día 1. Corrige también marzo de
2026, que llevaba el precio del día 17 cuando el del día 22 lo había sustituido.

**Lo que NO se hace:** quedarse con el primero por comodidad, ni promediar los dos. Un promedio no es un precio
que nadie haya pagado nunca, y el histórico dejaría de ser comparable con el de la CNMC.

## 20. Un aviso falso repetido enseña a ignorar los avisos

El contraste entre el IPC del INE y el índice armonizado de Eurostat comparaba **el último punto de cada serie**.
El INE publica antes que Eurostat, así que se estaba comparando la variación interanual de agosto con la de julio.
En una serie movida como los combustibles líquidos, dos meses seguidos se llevan quince puntos sin que pase nada,
y el aviso saltó tres días seguidos diciendo que había una discrepancia de 14,9 puntos.

**No la había.** Comparando el mismo mes, el INE y Eurostat coinciden al decimal: 0,0 puntos de diferencia en
combustibles líquidos y en electricidad, y menos de 3,1 en gas.

**Decisión (17 sep 2026): el contraste compara siempre el último mes que está en las dos series.** El daño de un
aviso falso que se repite no es el rato que se pierde mirándolo: es que enseña a no mirar los avisos, y entonces
el día que salta uno de verdad tampoco se mira.

## 21. Dos valores para la misma fecha: ante la duda, no se publica

Después de lo del butano (§19) se auditaron **los catorce recolectores** preguntándoles los datos y mirando el
lote antes de validarlo. Apareció un segundo caso: el fichero del ministerio francés apila **tres tablas en la
misma hoja** —las lecturas semanales, debajo "MOYENNES MENSUELLES" y al final las anuales— y se leían todas, así
que la serie mezclaba lecturas semanales con medias mensuales. En las once semanas que cayeron en día 1 salían
dos valores distintos para la misma fecha. Esa serie no se publica (solo sirve para contrastar el Boletín
Petrolero), pero el contraste estaba comparando peras con manzanas.

**Decisión (17 sep 2026): la validación rechaza las fechas que llegan dos veces con valores distintos.** No se
elige una, no se promedian: **las dos van a cuarentena y salta el aviso**, y se arregla el recolector para que
diga cuál vale. Elegir por el orden del fichero es decidir el dato a cara o cruz.

Es la misma regla que ya regía para todo lo demás —un hueco explicado vale más que un número inventado—, solo que
ahora también cubre el caso de la fuente que dice dos cosas a la vez. Dos pruebas lo fijan, y la auditoría de los
catorce recolectores sale limpia.

## 22. Enseñar un dato no es entregarlo: la serie "solo vista"

C.A.R.M.E.N. e.V. autorizó publicar su precio del pellet alemán desde 2005 **con una condición**: que de la
gráfica no se puedan sacar los valores numéricos. Antes de aceptarla había que comprobar si era cierta, y **no lo
era**: nuestros gráficos llevan los puntos como JSON dentro de la página y enseñan la cifra exacta al pasar el
ratón. Escribirles «de una gráfica no se copian números» y publicar así habría sido faltar a la palabra dada, con
la única fuente que existe para el pellet alemán.

**Decisión (23 sep 2026): una serie puede marcarse `solo_vista`.** Cuando lo está:

- el gráfico se dibuja **sin los datos dentro** y sin la etiqueta del ratón (el JavaScript se aparta solo al no
  encontrarlos, así que tampoco salen los botones de rango);
- se dibuja **entero**, porque sin botones el lector no podría pedir «Todo» y ese sería el único recorrido que
  vería nunca;
- la tabla se queda en **el último dato y el anterior**, que es lo que publica la propia fuente;
- **no hay tabla de medias anuales**: veintiún años en filas son un CSV con otra ropa;
- no hay descarga ni gráfico incrustable, que ya venían de `redistributable=False`.

**Lo que NO se hace:** publicar los números redondeados para que «no sean exactos». Eso sería publicar un dato
alterado, que es peor que no publicarlo.

**La promesa vive en un test**, no en la memoria de nadie: comprueba las ocho cosas en cada despliegue. Una
condición que una fuente pone por escrito tiene que poder romperse solo con un test en rojo.

**Y una regla de orden, aprendida a la mala el mismo día:** los datos llegan a producción por GitHub y el plugin
por despliegue. Si los datos viajan primero, la web enseña la serie con las reglas viejas. **Primero el plugin,
después los datos.** Pasó, se revirtió en minutos y no llegó a verse, pero es la segunda vez que este orden
muerde.

## 23. El primer tropiezo de una fuente no despierta a nadie

En cinco días de septiembre de 2026 saltaron tres avisos de fallo de descarga: el ministerio francés el 24 y el 25,
y AVEBIOM el 27. **Los tres se arreglaron solos al día siguiente** y ninguno afectó a lo publicado: cuando una
fuente no responde, la web sigue enseñando el último dato bueno, que es justo como está diseñado.

Un aviso que no pide hacer nada es peor que no avisar. Enseña a no mirar los avisos, y entonces el día que salta
uno de verdad —como el del butano, que sí escondía un precio equivocado en la página— tampoco se mira.

**Decisión (28 sep 2026): se avisa al SEGUNDO fallo seguido**, no al primero. Era ya la regla de las fuentes
opcionales y pasa a valer para todas. Un fallo suelto queda apuntado y sale en el resumen de los lunes, en una
línea que dice qué fuentes fallaron un día y volvieron solas.

**Por qué no se escapa nada.** El retraso máximo de un aviso real es de un día, y durante ese día el dato
publicado no cambia. Y si una fuente fallara en días alternos sin llegar nunca a dos seguidos, lo caza el aviso de
**serie caducada**, que mira la antigüedad del dato y no el resultado de la descarga: esa es la red que importa,
porque vigila lo que ve el lector y no lo que le pasa a un servidor ajeno.

Hay un test que lo fija: un fallo no avisa, dos seguidos sí.

## 24. Lo que se degrada en silencio acaba degradado para siempre

La clave de la API de Claude del observatorio **se usa en un solo sitio**: clasificar las fichas de las cinco
tiendas del índice de la leña (si es leña o briqueta, especie, kilos, formato). Las 138 series se descargan sin
ella. Y está escrito para aguantar que falle: si no hay clave, se clasifica con las reglas de siempre y el índice
se sigue publicando.

Eso está bien. **El problema era que no se veía.** El fallo se capturaba, se escribía una línea en el log de
GitHub Actions y a otra cosa; y si la clave desaparecía del todo en vez de ser rechazada, ni esa línea. El índice
podía pasarse meses clasificando peor sin que nadie lo supiera.

**Decisión (5 oct 2026): el resumen de los lunes lo dice.** La recogida guarda **por qué** se quedó sin API —sin
clave, sin biblioteca, o la API no respondió— y el resumen semanal lo enseña con la frase entera: que se sigue
publicando, que las fichas nuevas se leen peor, y cuál es la clave que hay que cambiar.

**No es un aviso urgente y no debe serlo**: no hay nada roto y nadie tiene que levantarse a arreglarlo. Es la
tercera categoría, la que faltaba: ni incidencia ni silencio, sino **una degradación visible**. Un sistema que se
degrada con elegancia pero en secreto acaba degradado del todo, porque nadie se entera de que hay que arreglarlo.

## 25. Si una fuente renumera, no te fijes en el número

La CNMC publica sus datos abiertos con identificadores del tipo `ds_24382_1`, y **los cambia**. El del butano
murió el 16 de septiembre; su sustituto murió el 6 de octubre, tres semanas después. Los del GLP canalizado, en
cambio, conservaron el suyo. No hay patrón: el identificador sencillamente no es estable.

La primera vez se arregló cambiando el número. Eso no es un arreglo, es aplazar el siguiente 404 —y el código
guardaba además una URL fija «por si el catálogo no responde», que es exactamente la que envejece sin que nadie
la mire.

**Decisión (9 oct 2026): el conjunto se busca por su TÍTULO**, que sí es estable, con comparación exacta —en ese
catálogo conviven «Estadística GLP · Precio GLP envasado regulado» y «Precio GLP envasado regulado de Venta al
Público», que se buscan con las mismas palabras y traen columnas distintas—. Y la red de seguridad deja de ser
una URL escrita a mano: **se guarda la última dirección que funcionó** en `data/cnmc_urls.json`, y solo se usa si
el catálogo no responde. Se actualiza sola cada vez que sí responde.

Si un día no hay ni catálogo ni dirección guardada, **falla en voz alta**. Y si el título llevara al conjunto
equivocado, la lectura revienta por falta de la columna esperada en vez de publicar otro dato con la misma cara.

**La regla general, que vale para cualquier fuente:** anclarse a lo que la fuente considera un detalle de
implementación —un identificador, un UUID, el nombre de un fichero— es anclarse a lo que va a cambiar. Mejor el
nombre que la fuente usa para hablar de ese dato.

## 26. Un enlace muerto no da error en ninguna parte

El 12 de octubre de 2026 había **dos enlaces rotos** en las fichas de las fuentes: la CNMC había reorganizado su
portal y Eurostat había movido su aviso de derechos. Las descargas de datos seguían funcionando perfectamente —lo
roto era el enlace que se le enseña al lector— así que **ningún aviso saltó, ninguna recogida falló y nadie se
enteró** hasta que a alguien se le ocurrió pulsarlos.

Eso es grave para este proyecto en concreto, porque la promesa no es solo publicar el número: es publicarlo **con
su fuente y su licencia enlazadas para que cualquiera pueda comprobarnos**. Un enlace muerto convierte esa
promesa en una frase.

**Decisión (12 oct 2026): el resumen de los lunes comprueba las 22 direcciones** que la web enseña —las de fuente
y las de licencia de todas las series publicadas— y nombra las muertas, diciendo qué ficha hay que arreglar.
Veintidós peticiones una vez por semana.

**Solo se avisa de lo definitivo: 404 y 410.** Un tiempo de espera agotado, un 500 o un 403 de un cortafuegos que
no quiere robots no son un enlace muerto, son un mal día. Un comprobador de enlaces que avisa de todo es la forma
más rápida de que nadie lea el resumen de los lunes.

**La familia de problemas que esto cierra:** lo que no falla no se mira. La recogida se vigila sola desde el
principio, pero todo lo que rodea al dato —el enlace a la fuente, la licencia, la clasificación de la leña— podía
pudrirse en silencio porque nada reventaba. Son tres cosas distintas con la misma forma, y las tres se arreglan
igual: no con un aviso urgente, sino haciéndolas visibles una vez por semana.

## 27. Una lista de «los que sí» siempre se queda corta

El 15 de septiembre de 2026 se dieron de alta dos recolectores nuevos: `comext` (las seis materias primas del
vitrocerámico) y `eurostat_nrg_ind` (la electricidad y el gas industriales de cinco países). Se registraron en el
catálogo, se probaron, se publicaron… y **no se añadieron a la lista del workflow diario**, que enumeraba uno por
uno los recolectores que debía ejecutar.

Resultado: **16 series publicando el mismo dato durante cinco semanas** sin que fallara nada. No hubo error, no
hubo aviso, los tests pasaban y la web enseñaba cifras con su fecha, solo que la fecha no avanzaba. Saltó el 21
de octubre, cuando las de Comext cumplieron los 110 días del aviso de caducidad. **Las otras diez habrían tardado
año y medio**, porque son semestrales y su umbral es de 520 días.

**Decisión (21 oct 2026): la recogida diaria pasa a ser «todos salvo los que tienen su propio horario».** Una
opción nueva, `--salvo`, y el workflow dice `run --salvo lena` (la leña se lee los lunes, en su propio workflow).
Un recolector nuevo entra solo.

**Y un test lo vigila**: lee el fichero del workflow, exige que no vuelva a haber un `--only` y comprueba que la
única exclusión sea la leña. Si alguien reintroduce una lista fija, salta ahí y no cinco semanas después.

**La forma del error, que es la que importa:** había dos listas de lo mismo —el catálogo y el workflow— y nada
obligaba a que coincidieran. Es el mismo patrón que el identificador de la CNMC (§25) y que el enlace muerto
(§26): algo que hay que mantener a mano en dos sitios, que no da error cuando se desincroniza, y que por eso se
descubre tarde. La solución es siempre la misma: que no haya dos listas, o que una compruebe a la otra.

### Corolario de la §27: lo que hay que vigilar es el recolector, no el dato

Al revisar si quedaban más series congeladas apareció que **la fecha del último dato no sirve para detectarlo**.
Los índices industriales publican agosto en octubre, AVEBIOM es trimestral y la CNMC actualiza el canalizado a
mediados de mes: 51 de las 138 series llevan "dos periodos de retraso" y las 51 están perfectamente. Un umbral
que las distinguiera de una serie muerta tendría que ser tan generoso que no detectaría nada.

**Lo que no tiene ambigüedad es si el recolector ha corrido.** Si no ha corrido, algo está roto en la maquinaria,
diga lo que diga la fuente. Cada recolector declara ahora cada cuántos días debería ejecutarse (`cada_dias`, 1
por defecto y 7 para la leña) y el resumen de los lunes nombra a los que llevan más de tres veces ese periodo
parados, incluidos los que se han registrado y no se han ejecutado nunca.

Con esto, el fallo de las cinco semanas se habría visto en siete días —y el `--salvo` con su test hace además
que no pueda repetirse por esa causa concreta—.

## 28. Dos fuentes del mismo dato se comparan en la misma semana

*10 de noviembre de 2026.* Llegó el aviso «Gasoleo FR: 1.944 (2026-11-02) frente a 1.732 (2026-11-06), diferencia
10.9 %». No era un error: el ministerio francés ya había publicado el precio del viernes 6, después de la mayor bajada
del año (−21 céntimos: descuento de TotalEnergies y precio al por mayor a la baja), y el Boletín Petrolero de la UE
todavía iba por el del lunes 2, que es el **mismo número** que el ministerio dio el viernes 30 de octubre.

Comparando el último valor de cada fuente, cualquier semana movida da una falsa alarma, y la tolerancia del 6 % era a
la vez demasiado ancha para cazar un error de verdad. Ahora la regla es de tipo `pareado`: el lunes del Boletín contra
el viernes anterior del ministerio (`contrast.pareja`). En el histórico coinciden al decimal en 349 de 351 semanas, así
que la tolerancia baja al 1 %. Si el ministerio aún no ha dado el de esa semana, no se compara.

## Registro público de correcciones (21 nov 2026)

Para ser una fuente que se pueda citar hay que decir cuándo cambia un dato ya publicado. Desde hoy se apunta solo
(`observatorio/correcciones.py`, `data/correcciones.json`): cada revisión pequeña que la fuente hace de un dato ya
guardado (`revision_fuente`) y cada revisión grande aprobada a mano desde la cuarentena (`revision_aprobada`), con la
fecha, el dato de antes y el de después. Lo que no se nota con los decimales de la serie no cuenta. Se publica en
`data/published/correcciones.json`, solo con series publicadas, y la web lo enseña en la metodología. Lo anterior al
21-nov-2026 no se registraba, y así se dice («desde»).

## 29. El pellet de Francia: un punto por trimestre, aunque el fichero sea mensual

*21 de noviembre de 2026.* Se añade el precio oficial del pellet para los hogares en Francia (SDES, «Conjoncture
mensuelle de l'énergie», datos del CEEB; Licence Ouverte): `pellet_saco_fr` y `pellet_granel_fr`, en €/kg con
impuestos, desde 2007. Detalle de la fuente en FUENTES.md §4.10.

**El fichero tiene una fila por mes, pero el dato es trimestral**: los tres meses de cada trimestre llevan el mismo
valor (abril, mayo y junio de 2026: 387,68 €/t a granel y 385,23 en sacos). Se comprobó en los 78 trimestres con dato,
de 2007 a 2026, también en los primeros años: en todos, los tres meses son idénticos. Guardar tres puntos iguales
haría creer que hay un dato al mes y pintaría escalones en el gráfico; así que se guarda **un punto por trimestre,
fechado el primer día** (el 2.º de 2026 es el 2026-04-01), igual que AVEBIOM en España. No se promedia nada: el valor
es el que da la fuente.

Si algún día un trimestre trae meses distintos (porque el SDES pase a dar dato mensual, o por un error), el
recolector no elige ni promedia: manda los valores distintos con la misma fecha y la validación los lleva a cuarentena
con su aviso (regla de la §21). Ahí se decide, con el caso delante, si la serie pasa a mensual.

Otras decisiones de la misma alta:
- **A la comparativa va el saco** y el granel no, como en España con AVEBIOM (el granel pide caldera con silo). Un
  solo formato de pellet por país en la tabla.
- **Poder calorífico 4,76 kWh/kg**, el mismo que el pellet de España y Alemania y el que enseña la tabla de factores
  de la web, aunque el SDES use 4,6 en sus columnas por 100 kWh (que no se leen). Con dos valores distintos para el
  mismo combustible, la comparación entre países dejaría de ser de igual a igual.
- **Siete decimales**: la fuente da €/t con hasta cuatro decimales y así el €/kg se guarda sin redondear.
- **Caducidad a los 380 días.** El trimestre llega unos cuatro meses después de cerrarse y va fechado el primer día:
  cuando llega ya tiene unos 220 días, y justo antes de que llegue el siguiente, unos 310. Con el umbral de AVEBIOM
  (230) la serie saldría «caducada» casi siempre sin que pasara nada.
- **La última entrega no se fija a mano**: se lee de la ficha del conjunto de datos en cada ejecución.

## 30. La leña de Francia: en la unidad de la fuente, y sin poner un poder calorífico nuestro

*21 de noviembre de 2026.* Se añade `lena_buche_fr`: el precio de la leña en troncos de 33 cm, sin entrega a domicilio,
de la encuesta anual de la ADEME (data.ademe.fr, «Prix des combustibles bois pour le chauffage domestique», Licence
Ouverte), de 2005 a 2025. Detalle de la fuente en FUENTES.md §4.11.

- **Se guarda en €/MWh PCI, que es como lo publica la ADEME**, y no en €/estéreo. Pasarlo a estéreo sería
  multiplicar por el factor de la propia ADEME (2.000 kWh/estéreo), pero el dato de origen es el €/MWh; y para la
  comparativa, el €/MWh no necesita ningún poder calorífico: `kwh_per_unit = 1000` es solo cambiar de MWh a kWh. En
  España la leña va en €/kg con 4,1 kWh/kg porque así la vendemos y la medimos nosotros; en Francia el estéreo
  necesitaría una densidad y una humedad que no da nadie, y eso sería inventar. El precio por estéreo, si se quiere
  enseñar, es una cuenta de la web (×2) diciendo que el factor es de la ADEME.
- **33 cm**, porque es el tronco que cabe en una estufa o un inserto, que es lo que tiene quien compra un cristal.
- **Sin entrega**, porque la columna con entrega trae un 0 en 2010 (dato que falta), troncos con entrega más baratos
  que sin ella en 2006 y, en 2025, exactamente el mismo valor que sin entrega. La de sin entrega no tiene ningún hueco.
- **Un 0 es un dato que falta**, no un precio: el recolector lo salta y nunca lo rellena.
- **Impuestos: sin afirmar.** La ficha no dice si el precio es TTC. Casi seguro que sí (el pellet de la misma encuesta
  cuadra con el TTC del SDES), pero no se escribe «con IVA» hasta leerlo en el informe: `taxes_included=None`.
- **Va a la comparativa** de la página francesa: es el único precio de leña de Francia y el €/kWh sale sin supuestos.
- **Fecha del punto: 1 de enero del año de la encuesta**, como las demás series anuales. Caducidad a los 1.100 días:
  la encuesta de cada año sale en octubre o noviembre del siguiente.
- **El conjunto se busca por su título** en el catálogo de data.ademe.fr (regla de la §25), y en la misma consulta se
  comprueba que la licencia sigue siendo la Licence Ouverte; si cambia, falla en voz alta y no se publica nada.

## 31. Portugal: los aparatos domésticos sí; el resto de ramas, no

*21 de noviembre de 2026.* La comprobación del 15 de septiembre buscó para Portugal las mismas subclases que para los
demás países y solo encontró el vidrio. Pero Francia ya iba con la clase C27.5 (aparatos domésticos) porque no publica
la subclase C27.52, y **Portugal publica esa misma clase**, completa desde 2005: se añade `ipri_aparatos_domesticos_pt`
con el mismo nombre que la francesa. En la página de profesionales cae sola en la comparación entre países, porque la
web agrupa por el identificador sin el país (`ipri_aparatos_domesticos`).

Las demás ramas **no se añaden**, aunque Portugal publique la clase de tres cifras que las contiene (C25.2, C23.9,
C25.9, C17.2, C20.1): sería poner con el mismo nombre un índice que mide otra cosa (depósitos metálicos con los
radiadores, abrasivos con los aislantes, química básica entera con los pigmentos), y la comparación con los demás
países dejaría de ser de igual a igual. La siderurgia C24.1 es confidencial (también en el INE portugués) y la
electrónica C26 sigue plana. Si algún día Eurostat publica las subclases para Portugal, se añaden con una línea.

## 32. Austria: el precio del pellet en euros, sin reconstruir nada (21 nov 2026)

La página de Austria solo tenía el índice de proPellets, y Austria es el país del pellet. Xavier pidió el precio en
euros. Se había descartado porque el Excel del índice no lo trae y reconstruir euros desde el índice sería inventar.
Al mirar la web de proPellets con calma, el precio sí está publicado, mes a mes, en los gráficos de su página (granel
desde 1999 y saco de 15 kg desde nov-2021), con IVA, y con sus datos en un fichero público del servicio de gráficos.

- **Se publica tal cual lo da proPellets**, sin reconstruir nada: granel en c/kg ÷ 100 y saco en € ÷ 15 (por kg, como
  el resto de series; la web vuelve a enseñar «el saco de 15 kg» y «la tonelada»).
- **Granel desde enero de 2006**, el inicio de su recogida sistemática, aunque el gráfico llegue a 1999 con meses
  sueltos. Comprobado que cuadra con su índice PPI06.
- **A la comparativa va el saco** (como en España y Francia); el granel, a «frente a Europa».
- **Mismo permiso que el índice**: citando la fuente, revocable, sin CSV (`redistributable=False`).
- **Salvaguarda**: si el gráfico deja de decir «inkl. USt.», el recolector no lo lee.
- Hizo falta permitir `app.23degrees.eu` en la red del entorno de Claude (GitHub Actions no tiene esa limitación).


## 33. Italia: el pellet y la leña de AIEL, a mano y solo con IVA (24 nov 2026)
AIEL autorizó por escrito (correo a Xavier del 24-nov-2026) usar sus precios con cuatro condiciones: cita con enlace
a `energiadallegno.it/tag/prezzibiocombustibili/`, IVA respetado dato a dato, fecha de cada medición y **que no se
puedan descargar** (`redistributable=False` + `sin_descarga=True`: sin CSV, sin descarga en el marcado, sin gráfico
incrustable ni PNG y fuera de la imagen de la comparativa; tests en `tests/test_colectores.py`).
- **A mano.** Las tablas de sus artículos son imágenes y el texto da las cifras con frases distintas (y no siempre):
  no se leen de forma fiable con un programa. Van en `data/manual/aiel.csv`, una fila por medición con su artículo y
  su tabla, comprobada contra el texto cuando lo da. El recolector `aiel` solo las lee y avisa (resumen semanal) si
  AIEL ha publicado una medición más nueva; además hay recordatorios en las fechas en que publica.
- **Solo «IVA inclusa».** AIEL dice que sus precios llevan IVA, pero hasta enero de 2024 las tablas del saco y de la
  leña dicen «IVA esclusa» (y el IVA del pellet bajó del 22 al 10 % en 2023). Convertirlas sería inventar el dato:
  el saco empieza en abril de 2024. El histórico 2019-enero 2024 (sin IVA, revista Agriforenergy) queda fuera.
- **Granel desde enero de 2025**, cuando AIEL cambió su método (6 t a 50 km): nada antes, así que ninguna variación
  cruza el cambio. **Leña A1 desde enero de 2025** (la tabla de abril de 2024 es un panel de Looker Studio).
- **La fecha**: AIEL da el mes de la medición («settembre 2026»); cada punto lleva ese mes (`native_freq="M"`).

## 34. Leña en palet: el porte de una tienda iba aparte, y entra una tienda nueva (2 ene 2027)

El índice decía «transporte incluido», pero Xavier comprobó en el carrito que **S2 cobra el porte aparte**: 142,78 € a
Burgos y 113,74 € a Girona por un palet de 1.000 kg (IVA incluido). El mínimo publicado (0,26 €/kg) era leña sin porte.

- **S2 se queda con su porte medido** (media, 128,26 €) y solo con palets de 1.000 kg: de otros pesos no sabemos el
  porte. Se dice en la nota de la serie. Lo decidió Xavier en vez de quitar la tienda.
- **Entra S7**, que incluye el envío y declara los kilos. Solo en palet: sus sacos llevan el envío dentro y esa serie es
  sin portes.
- **Los palets de sacos pequeños no cuentan**: son el formato de conveniencia, mucho más caro por kilo.
- **Lo publicado hasta el 28-dic no cambia**: recalculado con el porte, el valor de todas las semanas sigue siendo 0,4622.
- **Con cuatro tiendas la mediana es la media de las dos del medio**: el primer dato nuevo baja por el cambio de método,
  no porque la leña haya bajado. Además, ya puede fallar una tienda sin perder la semana.
- **Miradas y no incluidas:** tiendas que no declaran los kilos, que cobran el porte aparte o que solo reparten en su zona.
