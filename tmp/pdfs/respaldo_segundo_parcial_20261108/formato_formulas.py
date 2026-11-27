"""Preparación de fórmulas Unicode y LaTeX para el renderizador KaTeX."""
import re,html
COMMANDS={'\\forall':'∀','\\exists':'∃','\\neg':'¬','\\land':'∧','\\lor':'∨','\\to':'→','\\leftrightarrow':'↔','\\vdash':'⊢','\\models':'⊨','\\bot':'⊥','\\in':'∈','\\notin':'∉','\\Gamma':'Γ','\\emptyset':'∅'}
def unicode_formula(s):
 for k,v in sorted(COMMANDS.items(),key=lambda p:-len(p[0])):s=s.replace(k,v)
 return s.replace('\\,',' ').replace('\\;',' ').replace('\\left','').replace('\\right','').strip()
def latex_formula(s):
 s=s.replace('{',chr(92)+'{').replace('}',chr(92)+'}')
 for k,v in COMMANDS.items():s=s.replace(v,k+' ')
 for symbol,command in [('⟨','langle'),('⟩','rangle'),('⊣','dashv'),('⊭','not\\models'),('≤','leq'),('≥','geq'),('≠','neq'),('⊆','subseteq'),('ℕ','mathbb{N}'),('↦','mapsto')]:s=s.replace(symbol,chr(92)+command+' ')
 for i,ch in enumerate('₀₁₂₃₄₅₆₇₈₉'):s=s.replace(ch,'_{'+str(i)+'}')
 s=s.replace('ₘ','_{m}').replace('′',"'")
 s=re.sub(r'(\\(?:forall|exists)\s*[a-z])(?!\\,)',lambda m:m[1]+chr(92)+',',s)
 return s
def is_formula(s):
 s=s.strip()
 return bool(re.search(r'[∀∃¬∧∨→↔⊢⊨⊥]',s)) and not re.search(r'[áéíóúñ¿?!:]|\b[a-z]{3,}\b',s) and all(c.isascii() or c in '∀∃¬∧∨→↔⊢⊣⊨⊭⊥Γ∈∉∅₀₁₂₃₄₅₆₇₈₉⟨⟩ℕ≤≥≠' for c in s)
def tex_markup(s,display=False):
 return '<span class="tex-math'+(' display' if display else '')+'" data-tex="'+html.escape(s,quote=True)+'"></span>'
def mathml(s,display=False):
 return tex_markup(latex_formula(s),display)
