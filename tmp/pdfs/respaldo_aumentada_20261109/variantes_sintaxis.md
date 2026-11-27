# Variantes resueltas · Sintaxis (V76–V80)

## V76 · Un cuantificador en cada rama

**Enunciado:** Analice ∀x(Px→Rxy)∧∃yQy: árbol, signo principal, alcance y variables libres. Calcule además [a/y].

1. El signo principal es ∧. La izquierda es una universal sobre Px→Rxy; la derecha, una existencia sobre Qy.

2. La y de Rxy está libre: el ∃y de la derecha no alcanza la rama izquierda. Las x de la izquierda y la y de Qy están ligadas. La fórmula es abierta.

3. Hay tres predicados distintos: P y Q unarios, R binario.

4. Al sustituir a por y sólo cambia la aparición libre: ∀x(Px→Rxa)∧∃yQy.

```text
∀x(Px→Rxy)∧∃yQy
├── ∀x(Px→Rxy)
│   └── Px→Rxy
│       ├── Px
│       └── Rxy
└── ∃yQy
    └── Qy
```

## V77 · Evitar captura al sustituir una variable

**Enunciado:** Calcule [y/x]∃y(Rxy∧Py), evitando captura.

1. La x de Rxy está libre y debe reemplazarse. Si escribieras ∃y(Ryy∧Py), la nueva y quedaría ligada y cambiarías el significado.

2. Renombrá primero la variable ligada con una nueva z: ∃z(Rxz∧Pz). Cambian las apariciones ligadas de y, no la x libre.

3. Ahora sustituí y por x: ∃z(Ryz∧Pz). La y que entró queda libre, como corresponde.

## V78 · La aridad y el argumento que falta

**Enunciado:** En un lenguaje con R binario y P unario, determine si ∀x(Rx→Px) es fórmula. Si no, indique el defecto y muestre dos reparaciones posibles.

1. El universal necesita una matriz que sea fórmula. Para construir Rx→Px, ambos componentes deberían ser fórmulas.

2. Px está bien formado, pero Rx tiene un solo argumento y R requiere dos. La expresión completa no es fórmula.

3. Dos reparaciones posibles son ∀x(Rxa→Px) y ∀x(Rxx→Px). Son fórmulas diferentes: una relaciona x con a y otra consigo mismo. No se puede elegir cuál expresa la intención sin más información.

## V79 · Un cuantificador vacuo dentro de otro

**Enunciado:** Analice ∀x∃y(Px∧Rxx). Indique signo principal, alcances, variables libres y subfórmulas distintas.

1. El constructor exterior es ∀x y su alcance es ∃y(Px∧Rxx). El alcance de ∃y es Px∧Rxx.

2. No aparece y en la matriz: el existencial es vacuo. Todas las x quedan ligadas por ∀x. La fórmula es cerrada.

3. Al desarmar el árbol obtenés cinco subfórmulas distintas: la completa, ∃y(Px∧Rxx), Px∧Rxx, Px y Rxx.

4. Hay dos predicados distintos, P unario y R binario. Que y no aparezca no vuelve mal formada a la fórmula.

```text
∀x∃y(Px∧Rxx)
└── ∃y(Px∧Rxx)
    └── Px∧Rxx
        ├── Px
        └── Rxx
```

## V80 · Términos anidados y variable libre

**Enunciado:** Con f unaria, R binario y P unario, clasifique f(f(a)), Rf(a)x y ∀x(Pf(x)→Rf(x)y). Analice la última fórmula y calcule [b/y].

1. f(f(a)) es término: a es término y se aplica f dos veces. No es una fórmula.

2. Rf(a)x es fórmula atómica: sus términos son f(a) y x. Es abierta por x.

3. La última es fórmula: Pf(x) es atómica unaria y Rf(x)y es atómica binaria. El signo principal es ∀x; su alcance es el condicional completo.

4. Las x dentro de f(x) están ligadas; y queda libre. Por eso la fórmula es abierta.

5. Al sustituir b por y sólo cambia el segundo argumento de R: ∀x(Pf(x)→Rf(x)b). Los términos f(x) se conservan.
