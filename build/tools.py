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
<li>No se descuentan comisiones ni impuestos. Para ver el efecto de los costes, usa el <a href="calculadora-comisiones.html">comparador de comisiones</a>.</li>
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
"title": "Calculadora FIRE: cuánto necesitas ahorrar y cuándo llegarías",
"short": "Aportaciones y FIRE",
"dek": "Calcula el patrimonio que necesitarías para vivir de tus inversiones, cuántos años tardarías con tu ahorro actual y cuánto deberías aportar al mes para llegar en el plazo que quieras.",
"cta": "¿Cuánto tendrías que ahorrar para vivir de tus inversiones?",
"seed": 223,
"body": """
<h2>Qué es el movimiento FIRE</h2>
<p>FIRE son las siglas en inglés de <em>Financial Independence, Retire Early</em>: independencia financiera y retiro anticipado. La idea es acumular un patrimonio suficiente para que sus rendimientos cubran tus gastos, de modo que trabajar pase a ser una opción y no una obligación. No hace falta querer jubilarse a los 40 para que la cuenta te sea útil: también sirve para saber cuánto necesitarías para reducir jornada, tomarte un año sabático o complementar tu pensión.</p>
<h2>La regla del 4% y de dónde sale</h2>
<p>La cifra objetivo se calcula dividiendo tu gasto anual entre una <strong>tasa de retirada</strong>. La más conocida es el 4%, que equivale a multiplicar tus gastos anuales por 25. Si necesitas 24.000 euros al año, el objetivo sería de 600.000 euros.</p>
<p>Esa referencia procede del trabajo del asesor financiero estadounidense William Bengen, publicado en 1994, y de un estudio posterior de tres profesores de la Universidad Trinity, en Texas. Ambos analizaron datos históricos de bolsa y bonos de Estados Unidos para ver qué porcentaje inicial se podía retirar cada año, ajustado por la inflación, sin que el dinero se agotara en un periodo de unos 30 años.</p>
<p>Conviene tener claras sus limitaciones. Está basada en el pasado de un solo país, cuyo mercado ha tenido un comportamiento especialmente bueno, y pensada para unos 30 años de retiro. Si te retiras muy joven, el dinero tendrá que durar mucho más, y por eso muchas personas prefieren usar tasas más prudentes, del 3% o el 3,5%. Cuanto más baja es la tasa, más alto es el objetivo y más margen de seguridad tienes.</p>
<h2>Cómo usar esta calculadora</h2>
<ul>
<li><strong>Gasto anual:</strong> lo que necesitarías al año para vivir, a precios de hoy. Si no lo sabes, revisa tus gastos de los últimos meses; nuestra guía para <a href="../articulos/presupuesto-personal-con-ia.html">ordenar tus gastos con ayuda de la IA</a> te puede servir.</li>
<li><strong>Tasa de retirada:</strong> el porcentaje que retirarías cada año. Prueba con 4%, 3,5% y 3% para ver la diferencia.</li>
<li><strong>Patrimonio actual y aportación mensual:</strong> lo que ya tienes invertido y lo que puedes añadir cada mes.</li>
<li><strong>Rentabilidad real:</strong> la rentabilidad esperada <em>menos</em> la inflación. Como el objetivo está en euros de hoy, hay que usar una rentabilidad descontada de inflación para que la comparación sea coherente.</li>
<li><strong>Años para conseguirlo:</strong> el plazo que te gustaría. La calculadora te dirá cuánto deberías aportar al mes para llegar en ese tiempo.</li>
</ul>
<h2>Cómo leer el resultado</h2>
<p>Verás tres datos. El <strong>objetivo</strong> es el patrimonio que necesitarías. Los <strong>años hasta llegar</strong> son los que tardarías manteniendo tu aportación actual con la rentabilidad indicada. Y la <strong>aportación necesaria</strong> es lo que tendrías que invertir cada mes para alcanzar el objetivo en el plazo que has elegido.</p>
<p>Lo más útil suele ser jugar con las palancas. Reducir el gasto anual tiene un efecto doble: baja el objetivo y, a la vez, te deja más dinero para aportar. Aumentar la rentabilidad supuesta, en cambio, es la palanca más tentadora y la menos fiable, porque no depende de ti.</p>
<h2>Lo que la calculadora no tiene en cuenta</h2>
<p>El resultado es orientativo. No incluye impuestos, que en España se pagan al vender con ganancias; tampoco comisiones, pensiones públicas futuras, gastos imprevistos ni la posibilidad de que los mercados caigan justo cuando empiezas a retirar dinero, que es uno de los mayores riesgos de cualquier plan de este tipo. Úsala para hacerte una idea del orden de magnitud y para tomar decisiones de ahorro, no como una promesa.</p>
""",
"faq": [
 ("¿La regla del 4% garantiza que no me quedaré sin dinero?", "No. Es una referencia histórica de Estados Unidos, no una garantía. El futuro puede ser peor que el pasado, y un plazo de retiro más largo exige más prudencia."),
 ("¿Qué rentabilidad real es razonable?", "Depende de en qué inviertas y de cuánto riesgo asumas, y nadie la conoce de antemano. Usa varias cifras y planifica pensando en la más prudente."),
 ("¿Por qué el objetivo no tiene en cuenta la inflación?", "Sí la tiene, de forma implícita: todo está en euros de hoy y la rentabilidad que introduces es real, es decir, ya descontada la inflación."),
],
},
{
"slug": "comisiones",
"page": "calculadora-comisiones",
"cat": "Calculadora",
"title": "Comparador de comisiones: cuánto te cuestan de verdad tus fondos o tu bróker",
"short": "Comparador de comisiones",
"dek": "Compara hasta tres productos con sus comisiones anuales, de custodia y por operación, y descubre cuánto dinero se queda por el camino en 10, 20 o 30 años.",
"cta": "¿Cuánto se llevan las comisiones de tu inversión a largo plazo?",
"seed": 239,
"body": """
<h2>Por qué una comisión pequeña puede salir tan cara</h2>
<p>Una comisión del 1,5% anual suena pequeña. El problema es que no se cobra una vez, sino cada año, y sobre un capital que va creciendo. Además, el dinero que se lleva la comisión deja de generar rendimientos durante el resto del periodo. Es el interés compuesto funcionando en tu contra.</p>
<p>Este comparador te permite poner cifras a ese efecto. Introduce lo que inviertes y las comisiones de hasta tres productos, y verás cuánto tendrías al final con cada uno y cuánto te han costado las comisiones, incluida la rentabilidad que ese dinero ha dejado de generar.</p>
<h2>Qué comisiones puedes comparar</h2>
<ul>
<li><strong>Gastos corrientes o TER (% anual):</strong> lo que cobra el propio fondo o ETF por gestionarlo. Aparece en el documento de datos fundamentales del producto. No se ve como un cargo en tu cuenta porque se descuenta directamente del valor de las participaciones.</li>
<li><strong>Otras comisiones anuales sobre el patrimonio (%):</strong> por ejemplo, la comisión de un robo-advisor o la de custodia de algunas entidades.</li>
<li><strong>Cuota fija anual (€):</strong> lo que algunas plataformas cobran al año por mantener la cuenta, independientemente de cuánto tengas.</li>
<li><strong>Comisión por compra (€ por aportación):</strong> lo que pagas cada vez que compras, habitual al comprar ETF o acciones en un bróker. Si aportas cada mes, se paga doce veces al año.</li>
</ul>
<p>Los valores que aparecen por defecto son un <strong>ejemplo ilustrativo</strong>, no las comisiones de ninguna entidad concreta. Sustitúyelos por los de los productos que estés valorando: los encontrarás en el folleto, en el documento de datos fundamentales y en las tarifas que cada entidad publica.</p>
<h2>Cómo leer el resultado</h2>
<p>Para cada producto verás el valor final estimado y el <strong>coste total de las comisiones</strong>, calculado como la diferencia entre lo que tendrías sin ningún coste y lo que tienes con ellos. Esa cifra suele ser bastante mayor que la simple suma de lo que has pagado, porque incluye los rendimientos perdidos.</p>
<p>Fíjate también en cómo cambian las cosas con el tamaño de la inversión. Una cuota fija o una comisión por operación pesan mucho cuando aportas cantidades pequeñas y casi nada cuando el patrimonio es grande. Las comisiones porcentuales hacen lo contrario: cuanto más tienes, más pagas. Por eso no existe un producto más barato para todo el mundo; depende de cuánto inviertes y de cómo lo haces.</p>
<h2>Lo que debes tener en cuenta</h2>
<p>El coste no lo es todo. Un producto barato que no encaja con tu perfil de riesgo no es una buena elección, y dos productos con comisiones parecidas pueden comportarse de forma muy distinta. Tampoco olvides la fiscalidad: en España, los traspasos entre fondos de inversión no tributan en el momento, mientras que la venta de un ETF para comprar otro sí. Lo explicamos en nuestro artículo sobre <a href="../articulos/fondos-indexados-y-etf-diferencias.html">fondos indexados y ETF</a>. Si te interesan las carteras automatizadas, en la guía de <a href="../articulos/robo-advisors-que-son.html">robo-advisors</a> repasamos qué conceptos suelen cobrar.</p>
<p>La simulación supone una rentabilidad constante antes de costes, sin impuestos, y no es una recomendación de ningún producto. Su objetivo es que puedas comparar con números en la mano.</p>
""",
"faq": [
 ("¿Dónde encuentro el TER de un fondo o ETF?", "En el documento de datos fundamentales (DFI o KID) del producto, normalmente bajo el epígrafe de costes corrientes, y en la web de la gestora."),
 ("¿Por qué el coste total es mayor que la suma de comisiones pagadas?", "Porque el dinero que se lleva cada comisión deja de crecer. El comparador calcula la diferencia entre invertir sin costes y con ellos, que incluye esa rentabilidad perdida."),
 ("¿Incluye la comisión por vender?", "No. Si el producto tiene comisión de reembolso o de venta, réstala aparte del valor final."),
],
},
]
