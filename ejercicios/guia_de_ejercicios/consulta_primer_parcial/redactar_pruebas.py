from logica import *
import json
proofs=json.loads((HERE/'pruebas.json').read_text())
basic='''| Regla | Datos → resultado | Restricción |
|---|---|---|
| I∧ | A, B → A∧B | Ambos disponibles; no basta uno. |
| E∧ | A∧B → A, o B | Sólo un componente inmediato por paso. |
| I∨ | A → A∨B, o B∨A | B puede ser cualquier fórmula; no se afirma B. |
| E∨ | A∨B, A→C, B→C → C | Mismo C para los dos disyuntos completos. |
| E→ | A→B, A → B | El antecedente debe coincidir exactamente. |
| DN | ¬¬A → A | Quitar dos negaciones; regla clásica. |
| Rep | A → A | Citar una línea accesible; no alterar A. |'''
blocks='''| Regla | Bloque o datos | Al cerrar / resultado |
|---|---|---|
| I→ | Suponer A en i; obtener B en j | A→B, referencia i–j; descargar A. |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, referencia i–j; descargar A. |
| E¬ | A y ¬A accesibles | ⊥; no descarga nada. |
| EFSQ | ⊥ accesible | Cualquiera C; no descarga nada. |

**Alcance.** Una línea es accesible si está en el bloque actual o en uno exterior todavía abierto. Las barras verticales indican supuestos abiertos. Una vez cerrado un bloque, no se pueden usar sus líneas internas fuera de él. I→ e I¬ citan el bloque que descargan; esto no es usar libremente sus líneas. Cerrar de adentro hacia afuera. Los supuestos no son nuevas premisas permanentes.

**E∨ en esta guía.** Se construyen los dos condicionales A→C y B→C y luego se aplica E∨ a esos condicionales y A∨B. Si otro formato representa directamente dos subpruebas, no mezclar sus referencias con la versión que aquí se exige.'''
strategy={
'1a':'La meta es una disyunción cuyo disyunto izquierdo se obtiene de p. Introducir primero p∨q y después la disyunción exterior. No hace falta probar r ni ¬¬s.',
'1b':'Aplicar primero el condicional externo con p; el resultado es q→r, al que se aplica q.',
'1c':'Extraer p y q∧r; extraer q y r; reconstruir en la nueva agrupación. La última I∧ usa p∧q y r, no q y p∧q.',
'1d':'Extraer cada conyunto, introducir la disyunción correspondiente y reunir ambas.',
'1e':'Extraer ¬¬p, quitar las dos negaciones y activar p→r. No aplicar E→ directamente a ¬¬p.',
'1f':'El condicional pide p∨q. Construirlo desde p, obtener r y ampliar la conclusión por I∨.',
'1g':'Obtener q; el segundo condicional necesita toda la conjunción p∧q. Construirla antes de usarlo.',
'1h':'Cada DN quita dos negaciones, no una ni todas sin referencia. Tres pasos eliminan las seis.',
'1i':'Los casos son las fórmulas completas p∧q y q∧r. Ya se tienen ambos condicionales hacia s; E∨ no requiere supuestos nuevos. Luego I∨.',
'1j':'Reducir ¬¬¬s a ¬s; encadenar los tres condicionales. No reducir a s.',
'3a':'Construir una conjunción cuyos componentes coinciden. Se escribe Rep para exhibir dos líneas, conforme al formato de la clave.',
'3b':'Meta condicional anidada: suponer ϕ, luego ψ; ϕ sigue accesible desde el bloque exterior. Repetirla y cerrar en orden inverso.',
'3c':'Suponer el condicional inicial, luego q y luego p. E→ produce q→r y después r. Descargar p, luego q, luego la primera hipótesis.',
'3d':'Suponer toda la conjunción del antecedente; extraer ϕ y ϕ→ψ, obtener ψ y cerrar.',
'3e':'Ambas alternativas son ϕ. Construir ϕ→ϕ y repetir ese condicional para aplicar la versión de E∨ de la guía.',
'3f':'Construir ϕ→ϕ y (ϕ∧ψ)→ϕ. La disyunción sola no autoriza escoger el primer disyunto.',
'3g':'Suponer ϕ para introducir →. Choca con ¬ϕ y da ⊥; EFSQ permite ψ. Esta prueba requiere intuicionista o clásica, no minimal.',
'3h':'Suponer ¬ϕ; la premisa produce ϕ y la contradicción permite ¬¬ϕ. DN entrega ϕ. El último paso es específicamente clásico.',
'3i':'Desde ϕ introducir ϕ∨ψ; combinar la premisa con esa disyunción. No usar la premisa como si ya fuera la conclusión completa.',
'3j':'Por casos, obtener ψ∨ϕ desde cada alternativa. Cerrar los dos condicionales y aplicar E∨. Cada I∨ cita el supuesto de su propio bloque.',
'4a':'Ida: suponer ¬ψ y luego ϕ; producir ψ y una contradicción. Vuelta: suponer ϕ y luego ¬ψ; obtener ¬ϕ, cerrar ¬¬ψ y usar DN. La vuelta usa lógica clásica.',
'4b':'Suponer la conjunción; separar ¬ψ y ϕ→ψ. Para ¬ϕ, suponer ϕ y llegar a ψ/¬ψ.',
'4c':'Hacer casos sobre la disyunción principal; cuando un caso sea otra disyunción, hacer casos internos. No citar asociatividad: es justamente lo que se demuestra. Se desarrollan los dos sentidos.',
'4d':'Tras suponer las dos condiciones, buscar p por contradicción clásica: ¬p produce q∧r y por tanto q, contra ¬q. Cerrar y eliminar doble negación.',
'4e':'Bajo ¬q y q se obtiene ⊥. EFSQ permite toda la disyunción final sin tener que demostrar sus disyuntos.',
'4f':'Para SD, construir ϕ→ψ mediante contradicción y explosión, y ψ→ψ por identidad; luego E∨. No citar SD como regla básica.',
'4g':'Para MT, suponer ϕ; E→ produce ψ, que contradice ¬ψ; cerrar con I¬. No citar MT para probar MT.',
'4h':'Suponer el interior de la negación. Para activar su antecedente, construir (p→q)→q usando la premisa q. Entonces obtener p y chocar con ¬p.',
'4i':'Ida: negar la disyunción meta; construir ¬ϕ mediante un subargumento que primero obtiene ¬ψ; producir la disyunción y contradicción. Cerrar con doble negación y DN. Vuelta: por casos ¬ϕ/¬ψ, negar ϕ∧ψ. No usar De Morgan como atajo.',
'4j':'Ida: negar por separado cada disyunto, pues cualquiera produciría la disyunción prohibida. Vuelta: suponer ϕ∨ψ y obtener ⊥ por casos; después I¬.',
'4k':'Ida: el supuesto ϕ∧¬ψ permite activar ϕ→ψ y contradecir ¬ψ. Vuelta: bajo ϕ, suponer ¬ψ y obtener la conjunción prohibida; cerrar ¬¬ψ y usar DN.',
'4l':'Ida: negar la disyunción, obtener ¬¬ϕ, luego ϕ y ψ, y contradecir la negación inicial. Vuelta: por casos, producir ϕ→ψ; el caso ¬ϕ requiere EFSQ.',
'4m':'Ida: suponer el condicional negado y confrontar su consecuente con ψ. Vuelta: obtener ϕ y ψ por dos reducciones al absurdo independientes y reunirlas.',
'4n':'Ida: desde ϕ∧¬ψ, el condicional ϕ→ψ lleva a contradicción. Vuelta: demostrar ϕ por DN y ¬ψ por I¬. No confundir este inciso con m: aquí el consecuente negado es ψ.',
'4ñ':'Los tres antecedentes de la meta proporcionan exactamente las tres entradas de E∨. Obtener q y descargar los tres supuestos.',
'4o':'Suponer t∨¬s. En el caso t, construir t∨u; en el caso ¬s, eliminar ¬¬q. Ambos caminos producen r. E∨ y cierre del condicional.',
'4p':'Suponer ¬¬r, reducir a r, activar la primera premisa y reducir ¬¬(s→q). Extraer s de la segunda premisa y obtener q.',
'4q':'El primer condicional requiere r→¬w, aunque no se tenga r. Construirlo suponiendo r y extrayendo ¬w de la premisa. Así se habilita ¬q→t y la cadena hacia s∨r.',
'4r':'Con ¬s, obtener p∨r por contradicción clásica: su negación produciría s. Luego casos: desde p construir p∧q y obtener r; desde r reiterarlo. Cerrar ¬s→r.',
'4s':'Con p obtener q∨r. Rama q: obtener t; usar ¬t∨s para producir w en ambos casos. Rama r: obtener ¬(w→¬u); suponer ¬w, fabricar w→¬u mediante explosión y llegar a contradicción. DN da w. Unificar las dos ramas y cerrar p→w.',
'5a':'Sin Rep: dentro del supuesto ϕ, suponer ¬ϕ, obtener ⊥ y cerrar ¬¬ϕ; DN vuelve a ϕ. Así se puede introducir ϕ→ϕ sin repetición.',
'5b':'Crear una nueva aparición de ϕ usando sólo ∨ y ∧: introducir ϕ∨ϕ, unirla con ϕ y extraer ϕ. Con esa línea y la premisa formar ϕ∧ϕ.'}
intro={
'1':('Sin supuestos','p. 14','**Procedimiento.** Copiar premisas → extraer conjunciones y pares de negaciones → aplicar condicionales cuyo antecedente esté disponible → construir la conectiva de la meta. En esta consigna no se abren supuestos ni se usan I→, I¬, E¬ o EFSQ.\n\n'+basic+'\n\n**Formato.** Una línea por fórmula, con regla y números anteriores. E∨ aquí usa tres fórmulas, no extrae un disyunto. La última línea debe ser la meta completa. Las letras irrelevantes de una disyunción pueden aparecer por I∨ sin probarse.'),
'3':('Todas las reglas básicas','p. 15','**Procedimiento.** Mirar la conectiva principal de la meta: ∧ exige reunir; → suponer antecedente; ¬ suponer su interior y buscar ⊥; ∨ buscar un disyunto o hacer casos. Mirar también las premisas hacia adelante. Para una meta positiva sin ruta directa, en clásica puede suponerse su negación y usar I¬ + DN.\n\n'+basic+'\n\n'+blocks+'\n\n**Formato.** Premisas rotuladas; cada supuesto con barra; cada descarga cita el inicio y el final del bloque. Con ⊢ sin premisas, al terminar no puede quedar ningún supuesto abierto. EFSQ y DN deben escribirse, no quedar como saltos tácitos.'),
'4':('Pruebas intermedias y difíciles','p. 15','**Procedimiento.** Distinguir ⊢ de ⊣⊢ → fijar premisas de cada dirección → planificar regla final → descomponer metas auxiliares → justificar y descargar cada bloque. Una regla derivada nombrada en la consigna es aquí la **meta**, no un permiso para citarla.\n\n'+basic+'\n\n'+blocks+'\n\n**Atajos prohibidos en estas respuestas.** No se citan como reglas MT, SD, De Morgan, transposición, tercero excluido o equivalencias semánticas. Se despliegan mediante reglas básicas. En ϕ⊣⊢ψ las pruebas tienen premisas opuestas: reiniciar numeración y distinguir los sentidos.'),
'5':('Pruebas con reglas prohibidas','pp. 15–16','**Procedimiento.** Listar prohibiciones antes de buscar → verificar cada paso, también pasos auxiliares → exhibir una prueba que sólo use el repertorio restante. La verdad de la conclusión no demuestra que se haya respetado la restricción.\n\n**a.** Se prohíbe Rep, pero se permiten I→, I¬, E¬ y DN: I→ descarga un supuesto A tras obtener B; I¬ descarga A tras ⊥; E¬ obtiene ⊥ de A y ¬A; DN obtiene A de ¬¬A.\n\n**b.** Se prohíben Rep y todas las reglas de → y ¬. Usar: I∨ de A a A∨B; I∧ de A y B a A∧B; E∧ de A∧B a cada conyunto. La prueba evita incluso citar dos veces la misma línea en una I∧.\n\n**Formato.** Prueba numerada con referencias y barras de alcance; no ocultar una repetición bajo «es obvio» ni usar equivalencias como pasos.')}
out=''
for g in ['1','3','4','5']:
 title,pages,body=intro[g]
 out+=card('e14'+g,'1.4.'+g+' · '+title,'Guía '+pages,body,'Deducción natural · reglas y pruebas')
 for p in [x for x in proofs if x['g']==g]:
  label=p['label'];k=g+label;rows=p['rows'];intervals=p['intervals']
  cons=incisos('1.4-'+g).get(label,'') if g!='5' else ('⊢ ϕ→ϕ; sin Rep.' if label=='a' else 'ϕ ⊢ ϕ∧ϕ; sin Rep, reglas de → ni de ¬.')
  subtitle=(' · vuelta' if p['direction'] else ' · ida') if '⊣⊢' in cons else ''
  pure=re.split(r' (?:Transposición|Asociatividad|Silogismo|Modus|Regla|Definición)',cons)[0]
  if '⊣⊢' in pure:
   left,right=pure.split('⊣⊢');left,right=(right,left) if p['direction'] else (left,right);pure=left.strip()+' ⊢ '+right.strip()
  body='**Meta:** `'+pure+'`.\n\n**Plan.** '+strategy[k]+'\n\n```text\n'
  for n,f,r in rows:
   depth=sum(a<=n<=b for a,b in intervals)
   f=fmt(parse(f));f=f[1:-1] if f.startswith('(') else f
   body+=str(n)+' '+('│ '*depth)+f+'  '+r.replace('Rep.','Rep')+'\n'
  body+='```\n\n**Control.** '+('No se abrió ningún supuesto.' if g=='1' else 'Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.' if any(r=='premisa' for n,f,r in rows) else 'No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.')
  out+=card('dn-'+p['key'].replace('ñ','nn'),f'1.4.{g} {label}'+subtitle,'Guía '+pages,body)
(HERE/'06_deducciones.md').write_text(out)
print(len(proofs))
