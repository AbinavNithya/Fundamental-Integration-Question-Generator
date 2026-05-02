import random
import sympy as sp
import streamlit as st

x = sp.Symbol('x')

bound_pairs = [(0, 1), (1, 2), (0, sp.pi), (0, sp.pi/2), (1, sp.E)]

easy_seeds = [
    # original 5
    x**2,
    sp.sin(x),
    sp.cos(x),
    sp.exp(x),
    sp.ln(x),
    # new 30
    x**3,
    x**4,
    x**5,
    x**6,
    sp.sqrt(x),
    x**sp.Rational(3, 2),
    x**sp.Rational(5, 2),
    1/x,
    x**(-2),
    x**(-3),
    sp.tan(x),
    sp.sinh(x),
    sp.cosh(x),
    sp.atan(x),
    sp.asin(x),
    sp.acos(x),
    x**2 + x,
    x**3 + x**2,
    x**4 + sp.sin(x),
    sp.exp(x) + sp.cos(x),
    sp.ln(x) + x**2,
    sp.sin(x) + sp.cos(x),
    x + sp.exp(x),
    x**2 + sp.ln(x),
    1/x + x**2,
    sp.tan(x) + x,
    sp.sqrt(x) + x**2,
    sp.exp(x) + sp.ln(x),
    x**3 + sp.cos(x),
]

medium_seeds = [
    # original 3
    x * sp.sin(x),
    x * sp.ln(x),
    sp.sin(x)**2,
    # new 30
    x * sp.cos(x),
    x * sp.exp(x),
    x**2 * sp.ln(x),
    x * sp.atan(x),
    x * sp.asin(x),
    sp.cos(x)**2,
    sp.sin(x) * sp.cos(x),
    sp.ln(x)**2,
    sp.ln(x**2 + 1),
    x / (x**2 + 1),
    x / (x + 1),
    x**2 / (x + 1),
    sp.sqrt(x**2 + 1),
    sp.sqrt(1 - x**2),
    x * sp.sqrt(x + 1),
    x * sp.sqrt(x**2 + 1),
    sp.exp(x) * sp.sin(x),
    sp.exp(x) * sp.cos(x),
    sp.sin(x)**3,
    sp.cos(x)**3,
    sp.tan(x)**2,
    sp.ln(sp.sin(x)),
    sp.ln(sp.cos(x)),
    sp.asin(x)**2,
    x * sp.sinh(x),
    x * sp.cosh(x),
    sp.sinh(x)**2,
    sp.cosh(x)**2,
    x**2 * sp.sin(x),
    sp.exp(sp.sin(x)) * sp.cos(x),
]

hard_seeds = [
    # original 2
    x**2 * sp.sin(x),
    sp.sin(x) * sp.exp(x),
    # new 30
    x**2 * sp.cos(x),
    x**2 * sp.exp(x),
    x**2 * sp.ln(x)**2,
    x**3 * sp.ln(x),
    x * sp.ln(x)**2,
    x**2 * sp.atan(x),
    x * sp.asin(x),
    sp.sin(x)**4,
    sp.cos(x)**4,
    sp.sin(x)**2 * sp.cos(x)**2,
    sp.tan(x)**3,
    sp.ln(x + sp.sqrt(x**2 + 1)),
    sp.ln(x + sp.sqrt(x**2 - 1)),
    x * sp.ln(x + sp.sqrt(x**2 + 1)),
    sp.sqrt(x**2 + 1),
    sp.sqrt(x**2 - 1),
    x * sp.sqrt(x**2 - 1),
    sp.atan(x)**2,
    sp.asin(x)**2,
    x**2 / (x**2 + 1),
    x**3 / (x**2 + 1),
    sp.exp(x) * sp.sin(x)**2,
    sp.exp(x) * sp.cos(x)**2,
    sp.exp(x) * x**2 * sp.sin(x),
    sp.ln(x**2 + x + 1),
    sp.ln(sp.sin(x) + sp.cos(x)),
    x * sp.exp(x) * sp.sin(x),
    x * sp.exp(x) * sp.cos(x),
    sp.sin(x) * sp.cos(x) * sp.exp(x),
    x**3 * sp.sin(x),
]

hard_definite_seeds = [
    x**2 * sp.sin(x),
    sp.sin(x) * sp.exp(x),
    x**2 * sp.cos(x),
    x**2 * sp.exp(x),
    x**3 * sp.ln(x),
    x * sp.ln(x)**2,
    sp.sin(x)**4,
    sp.cos(x)**4,
    sp.sin(x)**2 * sp.cos(x)**2,
    x**2 / (x**2 + 1),
    x**3 / (x**2 + 1),
    sp.exp(x) * sp.sin(x)**2,
    sp.exp(x) * sp.cos(x)**2,
    x * sp.exp(x) * sp.sin(x),
    x * sp.exp(x) * sp.cos(x),
    x**3 * sp.sin(x),
]

seeds = {"easy": easy_seeds, "medium": medium_seeds, "hard": hard_seeds}

def generate(difficulty, definite, seen, max_attempts=30):
    
    if difficulty not in seeds:
        return None, None
    
    if not definite:
        for _ in range(max_attempts):
            
            rand_a = random.randint(2, 4) if difficulty != "hard" else 1
            rand_b = random.randint(1, 9) if difficulty != "easy" else 0
            
            answer = random.choice(seeds[difficulty])
            answer = answer.subs(x, rand_a * x + rand_b)
            question = sp.diff(answer, x)
            latex_q = sp.latex(question)
            
            if latex_q not in seen:
                seen.add(latex_q)
                return question, answer, None, None
    elif definite:
        for _ in range(max_attempts):
            
            rand_a = random.randint(2, 4) if difficulty != "hard" else 1
            rand_b = random.randint(1, 9) if difficulty != "easy" else 0
            lower, upper = random.choice(bound_pairs)
            
            base_seed = random.choice(hard_definite_seeds if difficulty == "hard" else seeds[difficulty])
            augmented_base_seed = base_seed.subs(x, rand_a * x + rand_b)
            question = sp.diff(augmented_base_seed, x)
            answer = sp.integrate(question, (x, lower, upper))
            latex_q = sp.latex(question)
            
            if latex_q not in seen:
                seen.add(latex_q)
                return question, answer, lower, upper
            
    return None, None, None, None

if "seen" not in st.session_state:
    st.session_state.seen = set()

st.title("Integration Bee Fundamental Question Generator")

difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"])
definite = st.checkbox("Definite integral")

if st.button("Generate"):
    
    question, answer, lower, upper = generate(difficulty, definite, st.session_state.seen)
    
    if question is None:
        st.warning("Ran out of unique problems - try again or refresh page!")
    else:
        st.write("Question")
        if definite:
            st.latex(r"\int_{" + sp.latex(lower) + r"}^{" + sp.latex(upper) + r"} " + sp.latex(question) + r"\, dx")
        else:
            st.latex(r"\int " + sp.latex(question) + r"\, dx")
        
        st.write("Answer")
        if definite:
            st.latex(sp.latex(answer))
        else:
            st.latex(sp.latex(answer) + " + C")
    

st.write("")
st.write("")
st.write("")

if st.button("Reset Session"):
    st.session_state.seen = set()
    st.rerun()