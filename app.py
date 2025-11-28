import streamlit as st
import numpy as np
from main import calc_Matrixes, traceback

st.title("RNA Folding Predictor")

# Input RNA sequence
seq = st.text_input("Enter your RNA sequence:")

if seq:
    seqLength = len(seq)
    matrixM = np.zeros((seqLength, seqLength), dtype=int)
    matrixK = np.zeros((seqLength, seqLength), dtype=int)

    # Calculate matrices
    matrixM, matrixK = calc_Matrixes(matrixM, matrixK, seqLength, seq)
    pairs = traceback(0, seqLength - 1, matrixK)

    # Display matrices
    st.subheader("Matrix M (Max Base Pairs):")
    st.write(matrixM)

    st.subheader("Matrix K (Traceback):")
    st.write(matrixK)

    # Display results
    st.subheader("Base Pairs:")
    for a, b in pairs:
        st.write(f"({int(a)}, {int(b)})")

# Add a predefined URL button
url = "https://www.unafold.org/mfold/applications/rna-folding-form.php"  
if st.button("VisitThe mFold Web Server to compare your resualts"):
    st.markdown(f"[Click here to visit the link]({url})")