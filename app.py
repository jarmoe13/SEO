import streamlit as st
import requests
from bs4 import BeautifulSoup
import time
import json

# --- KONFIGURACJA STRONY ---
st.set_page_config(page_title="Lyreco AI SEO Agent", page_icon="🟢", layout="wide")

# --- STYLE CSS (Lyreco Vibe) ---
st.markdown("""
    <style>
    .main {background-color: #f5f5f5;}
    .stButton>button {background-color: #2b5c96; color: white; border-radius: 5px;}
    .metric-card {background-color: white; padding: 15px; border-radius: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1);}
    h1 {color: #2b5c96;}
    </style>
""", unsafe_allow_html=True)

# --- PROMPT SYSTEMOWY (MÓZG) ---
SYSTEM_PROMPT = """
Jesteś ekspertem Lyreco ds. GEO (Generative Engine Optimization).
Twój cel: Przekształć surowy opis produktu w format zoptymalizowany pod AI Overviews i Agenty Zakupowe.

ZASADY:
1. Information Gain: Wnioskuj korzyści z parametrów technicznych.
2. Kontekst: Biuro, Szkoła, Magazyn (B2B).
3. Format: Zwróć wynik w 3 sekcjach:
   - SEKCJA 1: AI SNAPSHOT (Krótka definicja problem-rozwiązanie)
   - SEKCJA 2: HUMAN DEEP DIVE (Zastosowania w punktach + Pro Tip)
   - SEKCJA 3: AGENTIC DATA (Tylko JSON z parametrami)
"""

# --- FUNKCJA SCRAPERA ---
def scrape_lyreco(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return None, "Błąd połączenia ze sklepem."
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Próba wyciągnięcia danych (dostosowane do struktury Lyreco)
        title = soup.find('h1')
        title = title.text.strip() if title else "Nie znaleziono tytułu"
        
        # Szukamy opisu (to często się zmienia, szukam ogólnych kontenerów)
        description_div = soup.find('div', {'class': 'product-details-description'})
        raw_desc = description_div.text.strip() if description_div else "Brak opisu tekstowego."
        
        # Szukamy tabeli specyfikacji
        specs = {}
        table = soup.find('table', {'class': 'table-data-sheet'})
        if table:
            rows = table.find_all('tr')
            for row in rows:
                cols = row.find_all(['th', 'td'])
                if len(cols) == 2:
                    specs[cols[0].text.strip()] = cols[1].text.strip()
        
        full_context = f"PRODUKT: {title}\nOPIS: {raw_desc}\nSPECYFIKACJA: {str(specs)}"
        return full_context, None

    except Exception as e:
        return None, str(e)

# --- MOCKUP (Dla Demo bez klucza API) ---
def mock_ai_response():
    return """
### 🟢 SEKCJA 1: AI SNAPSHOT
**Bostik Blu Tack (Economy Pack)** to wszechstronna, wielorazowa masa mocująca, stanowiąca bezpieczną alternatywę dla taśm, pinezek i gwoździ w środowisku biurowym. Idealna do szybkiego montażu plakatów, map i notatek na ścianach bez uszkadzania powierzchni farby czy tynku. Niezbędna w biurach typu agile i salach szkoleniowych.

### 👥 SEKCJA 2: HUMAN DEEP DIVE
**Główne zastosowania w biurze:**
* **Bezpieczny montaż:** Mocowanie harmonogramów i regulaminów BHP na drzwiach i ścianach bez wiercenia.
* **Organizacja biurka:** Stabilizacja lekkich przedmiotów (np. korytek na kable, podkładek) zapobiegająca ich przesuwaniu.
* **Czyszczenie sprzętu:** Skutecznie usuwa kurz i okruchy z klawiatur komputerowych oraz trudno dostępnych szczelin w drukarkach.

💡 **Pro Tip Lyreco:** Użyj niewielkiej kulki Blu Tack do przytrzymania śrubki na końcu śrubokręta podczas drobnych napraw biurowych.

### 🤖 SEKCJA 3: AGENTIC DATA
```json
{
  "product_name": "Bostik Blu Tack Economy",
  "pack_weight": "120g",
  "reusability": "High",
  "surface_safety": "Non-damaging to paint/glass",
  "toxicity": "Non-toxic",
  "primary_category": "Adhesives & Tapes",
  "sku_ref": "719.594"
}
