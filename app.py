import streamlit as st
import fitz
import google.generativeai as genai

st.set_page_config(page_title="LEXA PRO", page_icon="⚖️", layout="wide")
st.title("⚖️ LEXA PRO: Analisi Legale Online")

# Sidebar per la chiave
st.sidebar.header("Configurazione")
api_key = st.sidebar.text_input("Inserisci Gemini API Key", type="password")
st.sidebar.info("Prendi la chiave gratis su: aistudio.google.com")

col1, col2 = st.columns(2)
testo_da_analizzare = ""

with col1:
    st.subheader("Opzione 1: Carica PDF")
    uploaded_file = st.file_uploader("Scegli un file", type="pdf")
    if uploaded_file:
        doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        testo_da_analizzare = "".join([p.get_text() for p in doc])
        st.success("PDF letto con successo!")

with col2:
    st.subheader("Opzione 2: Incolla Testo")
    testo_manuale = st.text_area("Incolla qui le clausole o scrivi la tua domanda...", height=250)
    if testo_manuale:
        testo_da_analizzare = testo_manuale

st.divider()
if st.button("🚀 AVVIA ANALISI LEGALE", use_container_width=True):
    if not api_key:
        st.error("Inserisci la API Key di Google nella barra laterale!")
    elif not testo_da_analizzare:
        st.warning("Carica un file o scrivi del testo prima di analizzare.")
    else:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            with st.spinner("Analisi in corso..."):
                prompt = "Agisci come LEXA, avvocato esperto tech italiano. Analizza questo testo per rischi IP (proprietà intellettuale), clausole vessatorie e mancanze. Sii schematico."
                response = model.generate_content(prompt + testo_da_analizzare)
                st.subheader("Report dell'Analisi")
                st.markdown(response.text)
        except Exception as e:
            st.error(f"Errore: {e}")

st.caption("LEXA - Startup Legal Tech MVP")
