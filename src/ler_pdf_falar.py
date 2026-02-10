# ler_pdf_falar.py
import PyPDF2 # lê o pdf
import pyttsx3 #fala o texto

#pip install PyPDF2 pyttsx3
# consultar as bibliotecas instaladas: pip list

# Iniciar o mecanismo de voz
engine = pyttsx3.init()

# Opcional (Ajustes de voz)
engine.setProperty('rate',160) # Velocidade da fala
engine.setProperty('volume', 1.0) # Volume

#Abrir o PDF
with open("texto_exemplo.pdf", "rb") as texto_pdf:
    leitor = PyPDF2.PdfReader(texto_pdf)

    #ler todas as páginas
    for pagina in leitor.pages:
        texto = pagina.extract_text()
        if texto:
            print(texto) # mostrar o texto no console
            engine.say(texto) # falar o texto

# Executar a fala
engine.runAndWait()