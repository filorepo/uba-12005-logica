## Sintaxis · árboles completos
### arbol-a | 1.2.1.1 a · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `p`.

<ul class="syntax-tree"><li><code>p</code></li></ul>

### arbol-c | 1.2.1.1 c · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `¬p`.

<ul class="syntax-tree"><li><code>¬p</code><ul><li><code>p</code></li></ul></li></ul>

### arbol-e | 1.2.1.1 e · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `(p ∨ q)`.

<ul class="syntax-tree"><li><code>(p∨q)</code><ul><li><code>p</code></li><li><code>q</code></li></ul></li></ul>

### arbol-f | 1.2.1.1 f · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `p ∨ p`.

<ul class="syntax-tree"><li><code>(p∨p)</code><ul><li><code>p</code></li><li><code>p</code></li></ul></li></ul>

### arbol-h | 1.2.1.1 h · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `p ∨ (¬p → q)`.

<ul class="syntax-tree"><li><code>(p∨(¬p→q))</code><ul><li><code>p</code></li><li><code>(¬p→q)</code><ul><li><code>¬p</code><ul><li><code>p</code></li></ul></li><li><code>q</code></li></ul></li></ul></li></ul>

### arbol-j | 1.2.1.1 j · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `p ∨ ¬(p → q)`.

<ul class="syntax-tree"><li><code>(p∨¬(p→q))</code><ul><li><code>p</code></li><li><code>¬(p→q)</code><ul><li><code>(p→q)</code><ul><li><code>p</code></li><li><code>q</code></li></ul></li></ul></li></ul></li></ul>

### arbol-k | 1.2.1.1 k · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `¬¬¬¬p`.

<ul class="syntax-tree"><li><code>¬¬¬¬p</code><ul><li><code>¬¬¬p</code><ul><li><code>¬¬p</code><ul><li><code>¬p</code><ul><li><code>p</code></li></ul></li></ul></li></ul></li></ul></li></ul>

### arbol-l | 1.2.1.1 l · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `¬¬¬(¬p ∧ ¬p)`.

<ul class="syntax-tree"><li><code>¬¬¬(¬p∧¬p)</code><ul><li><code>¬¬(¬p∧¬p)</code><ul><li><code>¬(¬p∧¬p)</code><ul><li><code>(¬p∧¬p)</code><ul><li><code>¬p</code><ul><li><code>p</code></li></ul></li><li><code>¬p</code><ul><li><code>p</code></li></ul></li></ul></li></ul></li></ul></li></ul></li></ul>

**Lectura desde afuera.** Tres nodos ¬ sucesivos conducen a una conjunción. Cada rama añade otra ¬ y termina en una ocurrencia distinta de p. Hay cinco negaciones en total; sólo tres son externas.

### arbol-n | 1.2.1.1 n · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `¬((q ∧ (r ∨ ¬p)) → s)`.

<ul class="syntax-tree"><li><code>¬((q∧(r∨¬p))→s)</code><ul><li><code>((q∧(r∨¬p))→s)</code><ul><li><code>(q∧(r∨¬p))</code><ul><li><code>q</code></li><li><code>(r∨¬p)</code><ul><li><code>r</code></li><li><code>¬p</code><ul><li><code>p</code></li></ul></li></ul></li></ul></li><li><code>s</code></li></ul></li></ul></li></ul>

**Lectura desde afuera.** La raíz ¬ tiene por hijo un condicional. Su antecedente es una conjunción: q a la izquierda y una disyunción a la derecha. La última negación afecta sólo a p.

### arbol-nn | 1.2.1.1 ñ · Árbol completo | Guía pp. 7–8 · paréntesis restituidos en nodos binarios

**Expresión:** `¬(p ∨ (q → (r ∨ (s ∧ s))))`.

<ul class="syntax-tree"><li><code>¬(p∨(q→(r∨(s∧s))))</code><ul><li><code>(p∨(q→(r∨(s∧s))))</code><ul><li><code>p</code></li><li><code>(q→(r∨(s∧s)))</code><ul><li><code>q</code></li><li><code>(r∨(s∧s))</code><ul><li><code>r</code></li><li><code>(s∧s)</code><ul><li><code>s</code></li><li><code>s</code></li></ul></li></ul></li></ul></li></ul></li></ul></li></ul>

**Lectura desde afuera.** La raíz es ¬; debajo hay ∨, luego → en la rama derecha, luego ∨ y al final ∧. Las dos hojas s deben figurar por separado. No puede saltarse la cadena de alcance.

