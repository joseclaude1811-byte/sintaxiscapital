# Calculadoras de la sección "Herramientas".
# El formulario de cada una lo genera build.py (función calc_widget) y el cálculo
# lo hace docs/calculadoras.js (escrito a mano, el generador no lo toca).
# Para incrustar una calculadora en un artículo, pon en su body:
#   <!--calc:interes-compuesto-->   calculadora completa
#   <!--calc-link:fire-->           recuadro con enlace a la calculadora

TOOLS = [
{
"slug": "interes-compuesto",
"page": "calculadora-interes-compuesto",
"cat": "Calculadora",
"title": "Calculadora de interés compuesto con tres escenarios",
"short": "Interés compuesto",
"dek": "Mira cuánto podría crecer tu dinero con aportaciones mensuales en un escenario prudente, uno intermedio y uno optimista, y cuánto vale eso en euros de hoy.",
"cta": "¿Cuánto podría crecer tu dinero con lo que ahorras cada mes?",
"seed": 211,
"body": """
<h2>Cómo usar esta calculadora</h2>
<p>Introduce el dinero con el que empiezas, lo que puedes aportar cada mes y durante cuántos años piensas mantener la inversión. Después elige tres rentabilidades anuales: una prudente, una intermedia y una optimista. La calculadora te muestra el resultado de cada escenario, cuánto has puesto de tu bolsillo y qué parte procede de los rendimientos.</p>
<p>Si marcas la opción de <strong>euros de hoy</strong>, los resultados se descuentan con la inflación que indiques. Es la forma más honesta de leer una simulación a largo plazo: 100.000 euros dentro de 30 años no compran lo mismo que 100.000 euros hoy.</p>
<h2>Por qué tres escenarios y no uno</h2>
<p>Cualquier simulador con una única rentabilidad da una falsa sensación de precisión. Nadie sabe qué rentabilidad tendrá un fondo, una cartera o un mercado en las próximas décadas, y los rendimientos reales nunca son constantes: hay años muy buenos, años mediocres y años con pérdidas.</p>
<p>Ver tres escenarios a la vez te obliga a pensar en rangos. Si tu plan solo funciona en el escenario optimista, quizá conviene revisarlo: aportar algo más, alargar el plazo o rebajar tus expectativas. Si funciona razonablemente incluso en el prudente, tienes más margen para los imprevistos.</p>
<h2>Qué calcula exactamente</h2>
<ul>
<li>Los rendimientos se reinvierten cada mes. Usamos el tipo mensual equivalente a la rentabilidad anual que indicas, de modo que un 5% anual es exactamente un 5% al cabo de doce meses.</li>
<li>Las aportaciones se hacen al final de cada mes y no cambian con los años.</li>
<li>No se descuentan comisiones ni impuestos. Para ver el efecto de los costes, usa la <a href="calculadora-comisiones.html">calculadora de ahorro en comisiones</a>.</li>
<li>La rentabilidad que pongas debería ser neta de los costes del producto si quieres un resultado más realista.</li>
</ul>
<h2>Lo que suele sorprender al usarla</h2>
<p>Prueba a mover solo el número de años. Lo habitual es que el resultado cambie mucho más que cuando subes un punto la rentabilidad o añades unos pocos euros a la aportación. Es el efecto del interés compuesto: los rendimientos generan a su vez rendimientos, y ese efecto se nota sobre todo al final del periodo. En el gráfico lo verás como una curva que empieza casi plana y se empina con el tiempo.</p>
<p>Prueba también a comparar un escenario del 2% con la inflación activada. Con una inflación parecida, el crecimiento en euros de hoy es casi nulo: el dinero no pierde valor, pero tampoco gana poder de compra. Esa es la razón por la que dejar los ahorros a largo plazo en productos que rinden por debajo de la inflación tiene un coste, aunque no se vea en el extracto.</p>
<p>Si quieres entender la teoría con ejemplos, lee nuestro artículo sobre <a href="../articulos/interes-compuesto-explicado.html">el interés compuesto</a>, y si te preocupa el efecto de la subida de precios, el de <a href="../articulos/inflacion-dinero-parado.html">la inflación y el dinero parado</a>.</p>
<h2>Límites de cualquier simulación</h2>
<p>Esta herramienta es educativa. No predice lo que va a pasar con tu dinero ni es una recomendación para invertir en nada concreto. Las rentabilidades pasadas no garantizan rentabilidades futuras, y una inversión con potencial de mayor rentabilidad suele tener también más riesgo de pérdidas, a veces durante varios años seguidos. Antes de invertir, asegúrate de tener un colchón para emergencias y de no tener deudas caras pendientes.</p>
""",
"faq": [
 ("¿Qué rentabilidad debería poner?", "No hay una cifra correcta. Lo sensato es usar varias, de ahí los tres escenarios, y que sean netas de comisiones. Desconfía de cualquier producto que te asegure una rentabilidad alta: la rentabilidad garantizada y elevada es una de las señales clásicas de fraude."),
 ("¿Por qué el resultado en euros de hoy es más bajo?", "Porque descuenta la subida de precios. Te dice cuánto podrías comprar con ese dinero si los precios actuales se mantuvieran, que es lo que de verdad importa para tus planes."),
 ("¿Incluye impuestos?", "No. En España las ganancias de la inversión tributan en el IRPF cuando las materializas, y el importe depende de tu caso. Para tu situación concreta, consulta la normativa vigente o a un profesional."),
],
},
{
"slug": "fire",
"page": "calculadora-fire-aportaciones",
"cat": "Calculadora",
"seo": "Calculadora FIRE España: cuánto necesitas y a qué edad llegas",
"title": "Calculadora FIRE: cuánto necesitas y a qué edad llegarías",
"short": "Calculadora FIRE",
"dek": "Calcula cuánto dinero necesitas para vivir de tus inversiones, a qué edad llegarías con lo que ahorras y cuánto cambia la cuenta con los impuestos españoles.",
"cta": "¿A qué edad podrías vivir de tus inversiones?",
"seed": 223,
"act": "2026-12-26",
"fuentes": [
  ("William P. Bengen: «Determining Withdrawal Rates Using Historical Data» (1994, en inglés)", "https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf"),
  ("Scott, Sharpe y Watson: «The 4% Rule. At What Price?», con el resumen del estudio Trinity (en inglés)", "https://web.stanford.edu/~wfsharpe/retecon/4percent.pdf"),
  ("Agencia Tributaria: escala de la base del ahorro", "https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-ayuda-presentacion/irpf-2025/8-cumplimentacion-irpf/8_4-cuota-integra/8_4_4-gravamen-base-liquidable-ahorro.html"),
],
"body": """
<h2>Cuánto dinero necesitas para ser FIRE</h2>
<p>FIRE son las siglas en inglés de <em>Financial Independence, Retire Early</em>: independencia financiera y retiro anticipado. La idea es reunir un patrimonio que pague tus gastos, de modo que trabajar sea una opción. También sirve si solo quieres reducir jornada o tomarte un año sabático.</p>
<p>La cuenta básica es una división: <strong>tu gasto anual entre la tasa de retirada</strong>. Con un 4%, equivale a multiplicar el gasto por 25. Esta tabla te da una primera idea:</p>
<div class="tw"><table>
<thead><tr><th>Gasto al mes</th><th>Con el 4%</th><th>Con el 3,5%</th><th>Con el 3%</th></tr></thead>
<tbody>
<tr><td>1.000 €</td><td>300.000 €</td><td>342.857 €</td><td>400.000 €</td></tr>
<tr><td>1.500 €</td><td>450.000 €</td><td>514.286 €</td><td>600.000 €</td></tr>
<tr><td>2.000 €</td><td>600.000 €</td><td>685.714 €</td><td>800.000 €</td></tr>
<tr><td>2.500 €</td><td>750.000 €</td><td>857.143 €</td><td>1.000.000 €</td></tr>
<tr><td>3.000 €</td><td>900.000 €</td><td>1.028.571 €</td><td>1.200.000 €</td></tr>
</tbody><caption>Cálculo propio, en euros de hoy y sin impuestos.</caption></table></div>
<h2>Cuántos años tardarías</h2>
<p>El tiempo depende sobre todo de cuánto aportas. Un ejemplo para un objetivo de 600.000 euros, partiendo de cero:</p>
<div class="tw"><table>
<thead><tr><th>Aportas al mes</th><th>Rentabilidad real del 2%</th><th>Del 4%</th><th>Del 5%</th></tr></thead>
<tbody>
<tr><td>300 €</td><td>73 años y 9 meses</td><td>51 años y 7 meses</td><td>45 años y 5 meses</td></tr>
<tr><td>600 €</td><td>49 años y 3 meses</td><td>37 años y 1 mes</td><td>33 años y 4 meses</td></tr>
<tr><td>900 €</td><td>37 años y 6 meses</td><td>29 años y 7 meses</td><td>26 años y 11 meses</td></tr>
<tr><td>1.200 €</td><td>30 años y 5 meses</td><td>24 años y 9 meses</td><td>22 años y 10 meses</td></tr>
</tbody><caption>Cálculo propio con rentabilidad constante, descontada la inflación. No es una previsión.</caption></table></div>
<p>La tabla «Qué pasa si…» de la calculadora hace esta comparación con tus datos. Gastar menos suele ser la palanca más potente, porque baja el objetivo y a la vez te deja más para invertir. Si no sabes cuánto gastas, empieza por <a href="../articulos/presupuesto-personal-con-ia.html">ordenar tu presupuesto</a>.</p>
<h2>Los impuestos que casi nadie suma</h2>
<p>Si necesitas 24.000 euros limpios al año, tendrás que retirar algo más. En España tributa la <strong>ganancia</strong>, no todo lo que retiras, con una <a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-ayuda-presentacion/irpf-2025/8-cumplimentacion-irpf/8_4-cuota-integra/8_4_4-gravamen-base-liquidable-ahorro.html" rel="noopener">escala del ahorro</a> que va del 19% al 30%.</p>
<p>Al marcar la casilla de impuestos, la calculadora busca la retirada bruta que te deja el dinero que necesitas. Si la mitad de lo que retiras es ganancia, para 24.000 euros limpios habría que sacar unos 26.682. Con el 4%, el objetivo sube de 600.000 a unos <strong>667.000 euros</strong>.</p>
<p>La parte de ganancia crece con los años: si tu inversión se ha duplicado, es el 50%; si se ha triplicado, cerca del 67%. Además, Hacienda mira la ganancia sin descontar la inflación. En <a href="../articulos/fondos-indexados-hacienda-fifo-reembolso.html">fondos indexados y Hacienda</a> explicamos el cálculo completo.</p>
<h2>De dónde sale la regla del 4% y por qué no es una garantía</h2>
<p>La referencia nació en 1994 con el <a href="https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf" rel="noopener">estudio del asesor William Bengen</a>. Con datos históricos de Estados Unidos, comprobó que retirar un 4% el primer año y ajustar después esa cantidad a la inflación nunca había agotado el dinero antes de 33 años.</p>
<p>En 1998, tres profesores de la Universidad Trinity llegaron a algo parecido: con mitad en bolsa y mitad en bonos, el 4% aguantó 30 años en <a href="https://web.stanford.edu/~wfsharpe/retecon/4percent.pdf" rel="noopener">el 95% de los periodos analizados</a>.</p>
<p>Tiene dos límites importantes. Usa el pasado de un solo país y mira plazos de unos 30 años. Si dejas de trabajar a los 45, el dinero podría tener que durar 50. Por eso mucha gente hace la cuenta también con el 3% o el 3,5%, y la calculadora te enseña las tres.</p>
<h2>Qué es Coast FIRE</h2>
<p>Es el punto en el que ya no necesitas aportar más: lo que tienes, si crece como esperas, llega solo al objetivo. Para reunir 600.000 euros en 20 años con un 4% real, harían falta hoy unos <strong>274.000 euros</strong>. A partir de ahí, te bastaría con ganar lo justo para tus gastos.</p>
<h2>Cómo rellenar la calculadora</h2>
<ul>
<li><strong>Gasto anual:</strong> a precios de hoy, sin olvidar los gastos que llegan una vez al año.</li>
<li><strong>Otros ingresos:</strong> solo los que tendrías desde el primer día, como un alquiler o un trabajo parcial. No incluyas la pensión pública si vas a parar antes de cobrarla.</li>
<li><strong>Rentabilidad real:</strong> la que esperas <em>menos</em> la inflación y las comisiones. Prueba varias y planifica con la más prudente.</li>
<li><strong>Plazo:</strong> en cuántos años te gustaría llegar. Verás cuánto tendrías que aportar al mes.</li>
</ul>
<h2>Lo que la calculadora no puede saber</h2>
<p>Supone una rentabilidad igual todos los años, y eso no ocurre. Una caída fuerte justo al empezar a retirar es uno de los mayores riesgos de estos planes. Tampoco incluye la futura pensión pública, los cambios en los impuestos ni los gastos inesperados. Úsala para hacerte una idea del tamaño de la meta, no como una promesa.</p>
<div class="takeaway"><strong>En resumen:</strong> divide tu gasto anual entre 0,04 para tener una primera cifra, repite la cuenta con el 3% y suma los impuestos. Si el plan solo sale con la hipótesis más optimista, todavía le falta margen.</div>
""",
"faq": [
 ("¿Cuánto dinero necesito para vivir de las rentas con 2.000 euros al mes?", "Con una tasa de retirada del 4%, unos 600.000 euros antes de impuestos; con el 3%, unos 800.000. Si sumas los impuestos y la mitad de lo que retiras es ganancia, la cifra al 4% sube a unos 667.000."),
 ("¿La regla del 4% garantiza que no me quedaré sin dinero?", "No. Es una referencia basada en el pasado de Estados Unidos y en plazos de unos 30 años. El futuro puede ser peor, y un retiro más largo exige más prudencia."),
 ("¿Tengo que contar la inflación aparte?", "No. Todo está en euros de hoy y la rentabilidad que introduces es real, es decir, ya sin la inflación."),
 ("¿Incluyo el valor de mi casa en el patrimonio?", "Si vives en ella, no: no te da dinero para pagar gastos. Lo que sí cambia es tu gasto anual, que será menor si no pagas alquiler ni hipoteca."),
],
},
{
"slug": "comisiones",
"page": "calculadora-comisiones",
"cat": "Calculadora",
"seo": "Calculadora de ahorro en comisiones de fondos de inversión",
"title": "Calculadora de ahorro en comisiones: cuánto te quedarías al cambiar de fondo",
"short": "Ahorro en comisiones",
"dek": "Compara lo que pagas hoy por tu fondo con una alternativa más barata y descubre cuánto ahorrarías con los años y cuándo compensa el cambio.",
"cta": "¿Cuánto ahorrarías en comisiones si cambiaras de fondo?",
"seed": 239,
"act": "2026-12-26",
"fuentes": [
  ("CNMV: las principales comisiones de los fondos de inversión", "https://www.cnmv.es/portal/inversor/fondos-comisiones?lang=es"),
  ("CNMV: Boletín I/2026, con la comisión media de gestión de 2025", "https://www.cnmv.es/DocPortal/Publicaciones/Boletin/Boletin_I_2026_ES.pdf"),
  ("CNMV: guía rápida de traspasos entre fondos", "https://www.cnmv.es/docportal/publicaciones/fichas/gr15_traspasos_entre_fondos.pdf"),
  ("CNMV: guía de fiscalidad de los fondos de inversión", "https://www.cnmv.es/docportal/publicaciones/guias/guia_fiscalidad_fondos_de_inversion.pdf"),
],
"body": """
<h2>Cuánto se ahorra al bajar las comisiones</h2>
<p>Una comisión del 1,5% parece poca cosa. Pero se cobra todos los años, sobre un dinero que va creciendo, y lo que se lleva deja de generar rendimientos. Por eso la diferencia se dispara con el tiempo.</p>
<p>Este es el resultado de invertir 10.000 euros y añadir 200 al mes, con la misma rentabilidad del 6% antes de costes:</p>
<div class="tw"><table>
<thead><tr><th>Años</th><th>Con un 1,5%</th><th>Con un 0,83%</th><th>Con un 0,2%</th><th>Ahorro del 1,5% al 0,2%</th></tr></thead>
<tbody>
<tr><td>10</td><td>45.354 €</td><td>47.539 €</td><td>49.697 €</td><td>4.343 €</td></tr>
<tr><td>20</td><td>99.787 €</td><td>109.390 €</td><td>119.378 €</td><td>19.592 €</td></tr>
<tr><td>30</td><td>183.593 €</td><td>211.298 €</td><td>241.694 €</td><td>58.101 €</td></tr>
</tbody><caption>Cálculo propio con rentabilidad constante, sin impuestos ni inflación. No es una previsión.</caption></table></div>
<p>El 0,83% no es casual: es la <a href="https://www.cnmv.es/DocPortal/Publicaciones/Boletin/Boletin_I_2026_ES.pdf" rel="noopener">comisión media de gestión en 2025</a> que publica la CNMV para las instituciones de inversión colectiva españolas. Solo cuenta la gestión, así que el coste total es algo mayor. El 1,5% y el 0,2% son ejemplos nuestros.</p>
<h2>Cómo usar la calculadora</h2>
<ul>
<li><strong>Pon tu fondo actual en la primera columna</strong> y la alternativa en la segunda. Puedes cambiarles el nombre y añadir una tercera opción.</li>
<li><strong>Usa la misma rentabilidad para todos.</strong> Así ves solo el efecto de los costes. La calculadora ya lo hace por ti.</li>
<li><strong>Mira el ahorro y la tabla por años.</strong> Si vas a necesitar el dinero pronto, la diferencia puede ser pequeña.</li>
<li><strong>Marca los euros de hoy</strong> para descontar la inflación en plazos largos.</li>
</ul>
<h2>Qué comisiones tienes que buscar</h2>
<ul>
<li><strong>Gastos corrientes o TER:</strong> suma la gestión, el depósito y otros gastos del fondo. <a href="https://www.cnmv.es/portal/inversor/fondos-comisiones?lang=es" rel="noopener">Se descuenta del valor del fondo</a>, así que no verás ningún cargo en tu cuenta. Aparece en el documento de datos fundamentales; te ayudamos a encontrarlo en la <a href="../articulos/como-leer-la-ficha-de-un-fondo-indexado.html">guía para leer la ficha de un fondo</a>.</li>
<li><strong>Custodia, asesor u otras:</strong> lo que cobra aparte la plataforma o un <a href="../articulos/robo-advisors-que-son.html">robo-advisor</a>, en porcentaje anual.</li>
<li><strong>Cuota fija y comisión por compra:</strong> son importes en euros, habituales en algunos brókers. Pesan mucho si inviertes poco y casi nada si inviertes mucho.</li>
<li><strong>Coste único de cambiarte:</strong> la comisión de reembolso o suscripción, si la hay, y los impuestos que pagues por vender.</li>
</ul>
<h2>¿Compensa cambiar si tengo que pagar algo?</h2>
<p>Escribe ese importe en «Coste único de cambiarte» y la calculadora te dirá cuánto tardas en recuperarlo. Con el ejemplo anterior, pasar del 1,5% al 0,2% pagando 200 euros se compensa en 1 año y 5 meses. Si el cambio cuesta 500 euros, hacen falta 3 años.</p>
<p>En España, <a href="https://www.cnmv.es/docportal/publicaciones/guias/guia_fiscalidad_fondos_de_inversion.pdf" rel="noopener">los traspasos entre fondos no tributan en el momento</a>: el impuesto se aplaza hasta que retiras el dinero. Con los ETF no ocurre lo mismo, y vender con ganancias para comprar otro sí se paga ese año. Antes de mover nada, lee <a href="../articulos/traspasar-fondos-indexados-paso-a-paso.html">cómo hacer un traspaso paso a paso</a> y las <a href="../articulos/fondos-indexados-y-etf-diferencias.html">diferencias entre fondos indexados y ETF</a>.</p>
<h2>Lo barato no siempre es comparable</h2>
<p>El cálculo solo es justo si comparas productos parecidos. Un fondo de bonos barato no sustituye a uno de bolsa caro, porque tienen riesgos distintos. Fíjate en que ambos inviertan en lo mismo y, si son indexados, en que sigan el mismo índice o uno muy similar.</p>
<p>La simulación supone una rentabilidad constante y no incluye los impuestos al retirar el dinero. No es una recomendación de ningún producto.</p>
<div class="takeaway"><strong>En resumen:</strong> suma todo lo que pagas al año, compáralo con una alternativa que invierta en lo mismo y mira el ahorro en tu plazo real. Si cambiar tiene un coste, comprueba primero cuánto tardas en recuperarlo.</div>
""",
"faq": [
 ("¿Cómo sé qué comisión estoy pagando?", "Busca los gastos corrientes en el documento de datos fundamentales de tu fondo y suma lo que cobre tu banco o plataforma por custodia o asesoramiento, que figura en sus tarifas."),
 ("¿Por qué el coste es mayor que las comisiones pagadas?", "Porque el dinero de cada comisión deja de crecer. La tabla «De dónde sale el coste» separa lo que pagas de la rentabilidad que pierdes."),
 ("¿Pago impuestos si cambio de fondo?", "Si haces un traspaso entre fondos que cumplen los requisitos, no en ese momento. Si vendes un ETF o reembolsas el fondo para comprar otro, la ganancia tributa ese año."),
 ("¿Cuánto es una comisión razonable?", "Depende del tipo de producto. Compara siempre con otros que inviertan en lo mismo: entre fondos que siguen el mismo índice, una diferencia de costes suele ser fácil de ver y difícil de justificar."),
],
},
]
