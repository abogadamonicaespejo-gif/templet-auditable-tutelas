# Templet auditable para analizar tutelas contra providencias con inteligencia artificial generativa

## Registro abierto de la calibración del templet v1


Autora: Mónica María Espejo Pérez. Monografía de la Especialización en Inteligencia Artificial, Corporación Universitaria Minuto de Dios (UNIMINUTO).

Publicado el 5 de diciembre de 2026 para consulta y verificación de los resultados. Si usa este material, cite la fuente.


Qué no contiene: datos del piloto con estudiantes ni datos personales distintos de los que figuran en las sentencias públicas de la Corte Constitucional. Las sentencias completas se consultan en la Relatoría (corteconstitucional.gov.co/relatoria): SU-201 de 2021, T-373 de 2021, SU-041 de 2022, T-217 de 2023, SU-451 de 2024 y T-515 de 2024.


Registro de la segunda iteración de calibración (templet v1)

Fecha de ejecución: 5 de diciembre de 2026, hora de Colombia.

Prototipo: artefacto «Templet auditable para abogados» (versión del prototipo que contiene el templet v1), con Claude Sonnet 5.5 (claude-sonnet-5-5) fijado. Cada corrida conserva la constancia que genera el prototipo.

Entrada: texto pegado. En las corridas con sentencia completa, el texto se copió de la página de la Relatoría de la Corte Constitucional (cuerpo y notas al pie, sin el menú del sitio). En las corridas sin parte resolutiva, el texto es el recorte de la carpeta entradas_sin_resolutiva.



## Contenido

- respuestas/: respuesta íntegra del modelo en cada corrida (botón «Copiar la respuesta completa»).
- paginas_con_constancia/: copia del contenido de la página del prototipo tras cada corrida, con la ficha, los conteos y la constancia.
- fichas/ y fichas_sin_resolutiva/: fichas en formato tabular, obtenidas al procesar cada respuesta con las mismas funciones del prototipo (codigo/harness.js).
- entradas_sin_resolutiva/: textos sin la parte resolutiva y sin el bloque de síntesis de la decisión.
- codigo/: programas usados para procesar y calcular.

Corridas: 18 con sentencia completa (seis sentencias, tres corridas cada una) y 6 sin parte resolutiva (una por sentencia). Total válido: 24.



## Corridas descartadas, que se conservan para transparencia

- T-217-23_descartada: el texto de la Relatoría no trae la línea «Sentencia T-217/23» y el prototipo identificó la providencia como «Sentencia T-375 de 2014». Se repitió con esa línea de identificación añadida al inicio del texto. La misma línea se añadió a la entrada sin parte resolutiva de esa sentencia.
- T-515-24_sinresolutiva_descartada: el recorte del 2 de diciembre de 2026 para T-515-24 terminaba en el fundamento 37 y dejaba por fuera el análisis del caso. Se rehízo con codigo/recorte515.py (retira el bloque «Síntesis de la decisión» y todo lo que sigue a «III. DECISIÓN», y conserva las notas al pie citadas en lo conservado) y se repitió la corrida.


## Limitaciones de las entradas sin parte resolutiva

En las consideraciones permanecen frases de la Corte que anticipan lo que decidirá. No se retiraron para no alterar el razonamiento.



## Ejecución preliminar

El 1 de diciembre de 2026 se hizo una ejecución preliminar del templet v1 fuera del prototipo y sin constancia del modelo. No se usa en los resultados ni se incluye en este registro.



## Otros archivos

- prototipo/templet_auditable_prototipo_v1.html: código del prototipo que contiene el templet v1, usado en la segunda iteración. El prototipo de la versión inicial (v0) está publicado en https://monicaespejolegal.com/templet-tutelas.
- instrumento/templet_v1.txt: texto de las instrucciones (templet v1) que recibe el modelo.
- referencia/codificacion_referencia.xlsx: codificación de referencia de los quince criterios en las seis sentencias, hecha por la autora el 1 de diciembre de 2026. La hizo una sola persona y no se presenta como codificación ciega.
- indicadores_iteracion2_prototipo.xlsx: indicadores por ejecución y por criterio, y hojas «Verificacion» y «Verificacion_c2_c3» con la revisión de las fichas de las tres ejecuciones.


## Indicadores de la segunda iteración

- Exactitud frente a la referencia: 83, 82 y 87 de 90 criterios en las tres ejecuciones.
- Determinación idéntica en las tres ejecuciones: 83 de 90.
- Citas localizadas de forma literal: 362 de 365.
- Afirmaciones respaldadas por el pasaje, tres ejecuciones: 80 de 84, 74 de 76 y 57 de 63 (211 de 223). Nivel de inferencia correcto: 84 de 84, 75 de 76 y 63 de 63 (222 de 223). Para esta revisión un asistente de IA propuso la valoración de cada ficha y la autora la revisó y decidió.
- Sin parte resolutiva: exactitud 83 de 90; citas localizadas 114 de 114.
- Rol del modelo y alertas (verificación de forma en las 18 respuestas): ninguna respuesta con expresiones de recomendación, lista «Reservado a la persona» en 18 de 18 y 112 alertas emitidas.
- Matriz de confusión por clase de determinación (270 unidades): hoja «MatrizConfusion» del archivo de indicadores.


## Operación del prototipo

En esta iteración la interfaz del prototipo fue operada por un asistente de IA (Claude) bajo instrucción de la autora.

