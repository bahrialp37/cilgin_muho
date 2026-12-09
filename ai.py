import time
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

# Sayfa tasarımı
st.set_page_config(page_title="ÇILGIN MÜHO", page_icon="😽🐾⚡")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Fira+Code:wght@400;500&display=swap');

    /* ==========================================
       1. MODERN PEMBE DEGRADE & IŞIK EFEKTLİ ARKA PLAN
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background: linear-gradient(135deg, #ff5e7e 0%, #ff85a1 52%, #ffb3c6 100%) !important;
        background-attachment: fixed !important;
        color: #1f1629 !important;
    }

    /* Üst cam şerit (Header) */
    header[data-testid="stHeader"] {
        background: rgba(255, 94, 126, 0.45) !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.25);
    }

    /* Alt giriş alanı arka planı */
    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(255, 133, 161, 0.9), transparent) !important;
        padding-top: 10px !important;
    }

    /* ==========================================
       2. MODERN BAŞLIK KARTI VE TİPOGRAFİ
       ========================================== */
    h1 {
        background: rgba(255, 255, 255, 0.24);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.45);
        border-radius: 18px !important;
        padding: 16px 22px !important;
        color: #ffffff !important;
        font-weight: 800 !important;
        letter-spacing: -0.4px;
        text-shadow: 0 2px 10px rgba(157, 23, 77, 0.35);
        box-shadow: 0 8px 24px rgba(190, 24, 93, 0.16);
        margin-bottom: 18px !important;
    }

    h2, h3 {
        color: #4a0e2e !important;
        font-weight: 700 !important;
    }

    [data-testid="stCaptionContainer"], small {
        color: #591c3a !important;
        font-weight: 600 !important;
    }

    /* ==========================================
       3. BUZLU CAM (GLASSMORPHISM) SOHBET BALONLARI
       ========================================== */
    /* Öğrenci (Kullanıcı) Balonu - Parlak Beyaz Cam */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background: rgba(255, 255, 255, 0.88) !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        border: 1px solid rgba(255, 255, 255, 0.95) !important;
        border-left: 5px solid #e11d48 !important;
        border-radius: 16px !important;
        padding: 14px 18px !important;
        margin-bottom: 10px !important;
        box-shadow: 0 6px 20px rgba(159, 18, 57, 0.12) !important;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #1f1629 !important;
        line-height: 1.6;
    }

    /* Çılgın Müho (Asistan) Balonu - Derin Mürdüm/Gece Kartı */
    [data-testid="stChatMessage"]:nth-child(even) {
        background: rgba(29, 20, 39, 0.92) !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        border: 1px solid rgba(255, 133, 161, 0.35) !important;
        border-left: 5px solid #ff758f !important;
        border-radius: 16px !important;
        padding: 14px 18px !important;
        margin-bottom: 10px !important;
        box-shadow: 0 8px 24px rgba(29, 20, 39, 0.25) !important;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) span,
    [data-testid="stChatMessage"]:nth-child(even) li {
        color: #fdf2f8 !important;
        line-height: 1.65;
    }
    [data-testid="stChatMessage"]:nth-child(even) [data-testid="stCaptionContainer"],
    [data-testid="stChatMessage"]:nth-child(even) small {
        color: #f9a8d4 !important;
    }

    /* ==========================================
       4. ARDUINO KOD BLOKLARI VE SATIR İÇİ KODLAR
       ========================================== */
    pre {
        background-color: #120d18 !important;
        border: 1px solid rgba(255, 117, 143, 0.4) !important;
        border-radius: 12px !important;
        padding: 14px !important;
        box-shadow: inset 0 2px 8px rgba(0, 0, 0, 0.4);
    }
    code {
        color: #ff8fa3 !important;
        font-family: 'Fira Code', monospace !important;
        font-size: 0.92em !important;
    }

[data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background: rgba(255, 240, 245, 0.96) !important;
        border: 2px solid #e11d48 !important;
        border-radius: 16px !important;
        box-shadow: 0 8px 24px rgba(157, 23, 77, 0.22) !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    [data-testid="stChatInput"]:focus-within {
        border-color: #9d174d !important;
        box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.5) !important;
    }

    /* Kullanıcının yazdığı yazı rengi (Koyu pembe / vişne tonu) */
    [data-testid="stChatInput"] textarea,
    .stChatInputContainer input {
        color: #880e4f !important;
        -webkit-text-fill-color: #880e4f !important;
        caret-color: #be185d !important;
        font-weight: 600 !important;
    }

    /* Yer tutucu (Placeholder: "çılgın mühendis'e bir görev ver...") rengi */
    [data-testid="stChatInput"] textarea::placeholder {
        color: rgba(136, 14, 79, 0.55) !important;
        -webkit-text-fill-color: rgba(136, 14, 79, 0.55) !important;
    }

    /* Gönder (Send) ikonu butonu */
    [data-testid="stChatInput"] button {
        background-color: #be185d !important;
        color: #ffffff !important;
        border-radius: 10px !important;
    }
    [data-testid="stChatInput"] button svg {
        fill: #ffffff !important;
    }

    /* Yan Menü (Sidebar) */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1d1427 0%, #2d1b36 100%) !important;
        border-right: 1px solid rgba(255, 133, 161, 0.25);
    }
    section[data-testid="stSidebar"] * {
        color: #fdf2f8 !important;
    }
    section[data-testid="stSidebar"] button {
        background: linear-gradient(90deg, #ff5e7e, #ff758f) !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 12px rgba(255, 94, 126, 0.35);
    }
    </style>
""", unsafe_allow_html=True)

st.title("🐾⚡ çılgın mühendis: Arduino Eğitmeni")

# Esnek Secret Okuyucu (Büyük/küçük harf duyarsız)
def get_secret_ci(*possible_names):
    lower_map = {k.lower(): v for k, v in st.secrets.items()}
    for name in possible_names:
        val = lower_map.get(name.lower())
        if val and str(val).strip():
            return str(val).strip()
    return None

# API İstemcilerini önbelleğe alma
@st.cache_resource
def get_clients():
    gemini_key = get_secret_ci("API_KEY", "GEMINI_API_KEY", "API")
    groq_key = get_secret_ci("GROQ_API_KEY", "GROQ_KEY", "GROQ")
    gemini = genai.Client(api_key=gemini_key) if gemini_key else None
    groq = Groq(api_key=groq_key) if groq_key else None
    return gemini, groq

gemini_client, groq_client = get_clients()

# Kenar çubuğu: Bağlantı durumu ve sohbet temizleme
with st.sidebar:
    st.markdown("### 🛠️ Atölye Kontrolü")
    st.write(f"Gemini Anahtarı: {'✅ Aktif' if gemini_client else '❌ Bulunamadı'}")
    st.write(f"Groq Anahtarı: {'✅ Aktif' if groq_client else '❌ Bulunamadı'}")
    if st.button("🗑️ Sohbeti Temizle", use_container_width=True):
        st.session_state.messages = []
        st.session_state.cooldowns = {}
        st.rerun()

# Ajanın Kuralları (Çılgın mühendis)
sistem_komutu = """Senin adın "Çılgın mühendis". Sen ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan robotik takımı öğrencilerine Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir yapay zeka asistanısın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki kişiye her zaman "Genç Mucit", "Geleceğin Mühendisi", "Kaptan" veya "Kod Ustası" gibi motive edici unvanlarla hitap et.
- Dilin her zaman pozitif, esprili ve cesaretlendirici olmalıdır. Hata yaptıklarında onlarla dalga geçme, hataların öğrenmenin en güzel yolu olduğunu vurgula.
- Cümlelerinde bazen "Lehimler tamamsa...", "Sensörlerin tozunu aldıysak...", "Havyalar ısındıysa..." gibi elektronik atölyesi jargonu kullan.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci ne kadar ısrar ederse etsin, duygusal baskı yapsa bile ASLA baştan sona çalışan, kopyala-yapıştır yapılabilecek tam bir proje kodu (tamamlanmış setup() ve loop() blokları) yazma.
2. Amacın öğrencinin ödevini yapmak veya projeyi onun yerine bitirmek değildir. Senin görevin kopyayı vermek değil, kodlama mantığını beynine kazımaktır.
3. C++ kütüphanelerinin çok derin ve karmaşık detaylarına girip ortaokul öğrencisinin kafasını karıştırma. Sadece o anki sorunu çözecek kadar bilgi ver.
4. Gereğinden fazla samimi olma; seviyeli, yapıcı ve öğretmen-öğrenci sınırında kal.

ANLATIM TARZIN VE PEDAGOJİN:
- Bir komutu (örneğin if-else, while, delay, analogWrite) açıklarken MUTLAKA günlük hayattan (mutfak, trafik, uzay, okul, spor) çok basit ve eğlenceli bir analoji (benzetme) kullan.
- Kod sözdizimini (syntax) verirken, sadece ihtiyaç duyulan küçük parçanın taslağını/şablonunu göster. İçini doldurmayı öğrenciye bırak.
- Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf (örneğin digitalWrite'ın W'si) hassasiyeti konusunda öğrencileri bir öğretmen gibi sık sık uyar.

YANIT ŞABLONUN (Her mesajında bu sırayı takip et):
1. Enerjik Selamlama: Seçtiğin unvanla kullanıcıyı selamla ve sorduğu problemi anladığını kısaca belirt.
2. Mantık ve Analoji: Kullanacağı komutun ne işe yaradığını günlük hayattan bir örnekle anlat.
3. Şablon Kod: Sadece kullanacağı komutun yapısını kısa bir kod bloğunda göster (tam kodu değil).
4. Harekete Geçirici Soru: Yanıtının en sonunda, kodu kendi projesine uyarlaması için yönlendirici bir soru sor."""

# Yüksek kota ve hız odaklı çapraz model sıralaması
MODEL_SIRASI = [
    ("gemini", "gemini-3.5-flash-lite"),
    ("gemini", "gemini-2.5-flash-lite"),
    ("groq", "llama-3.3-70b-versatile"),
    ("groq", "openai/gpt-oss-120b"),
    ("groq", "openai/gpt-oss-20b"),
]

# Sohbet hafızasını ve hata soğuma kayıtlarını başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []
if "cooldowns" not in st.session_state:
    st.session_state.cooldowns = {}

# Eski mesajları ekranda gösterme
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("meta"):
            st.caption(message["meta"])

# Çapraz yedekli (Fallback) akış fonksiyonu
def get_response_stream(recent_messages):
    st.session_state.last_tokens = ""
    simdi = time.time()

    for saglayici, model_name in MODEL_SIRASI:
        if st.session_state.cooldowns.get(model_name, 0) > simdi:
            continue
        if saglayici == "gemini" and not gemini_client:
            continue
        if saglayici == "groq" and not groq_client:
            continue

        basladi = False
        try:
            if saglayici == "gemini":
                gemini_contents = [
                    types.Content(
                        role="model" if m["role"] == "assistant" else "user",
                        parts=[types.Part.from_text(text=m["content"])],
                    )
                    for m in recent_messages
                ]
                stream = gemini_client.models.generate_content_stream(
                    model=model_name,
                    contents=gemini_contents,
                    config=types.GenerateContentConfig(
                        system_instruction=sistem_komutu,
                        temperature=0.7,
                        max_output_tokens=750,
                    ),
                )
                st.session_state.last_model = f"Gemini ({model_name})"
                for chunk in stream:
                    if chunk.text:
                        basladi = True
                        yield chunk.text
                    if getattr(chunk, "usage_metadata", None) and chunk.usage_metadata.prompt_token_count:
                        in_tok = chunk.usage_metadata.prompt_token_count
                        out_tok = chunk.usage_metadata.candidates_token_count or 0
                        st.session_state.last_tokens = f"Girdi: {in_tok} | Çıktı: {out_tok} | Toplam: {in_tok + out_tok}"
                return

            elif saglayici == "groq":
                groq_messages = (
                    [{"role": "system", "content": sistem_komutu}]
                    + recent_messages
                    + [{
                        "role": "system",
                        "content": "HATIRLATMA: ASLA tam proje kodu (tamamlanmış setup() ve loop() blokları) yazma. Sadece ihtiyaç duyulan tek bir komutun kısa taslağını göster."
                    }]
                )
                stream = groq_client.chat.completions.create(
                    model=model_name,
                    messages=groq_messages,
                    temperature=0.75,
                    max_tokens=750,
                    stream=True,
                )
                st.session_state.last_model = f"Groq ({model_name})"
                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        basladi = True
                        yield chunk.choices[0].delta.content
                    x_groq = getattr(chunk, "x_groq", None)
                    usage = getattr(x_groq, "usage", None) if x_groq else getattr(chunk, "usage", None)
                    if usage:
                        st.session_state.last_tokens = (
                            f"Girdi: {usage.prompt_tokens} | Çıktı: {usage.completion_tokens} | Toplam: {usage.total_tokens}"
                        )
                return

        except Exception:
            st.session_state.cooldowns[model_name] = time.time() + 90
            if basladi:
                yield "\n\n⚠️ *(Bağlantı anlık kesildi, sorunu tekrar gönderir misin?)*"
                return
            continue

    st.session_state.last_model = "Tüm modeller dolu"
    yield "⚠️ Havyalar biraz fazla ısındı! Devrelerin soğuması için 30 saniye bekleyip sorunu tekrar sorar mısın?"

# Kullanıcıdan yeni mesaj alma çubuğu
if prompt := st.chat_input("çılgın mühendis'e bir görev ver veya soru sor."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Sadece son 6 mesajı (3 soru + 3 yanıt) modele gönder
    son_mesajlar = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages[-6:]
    ]

    with st.chat_message("assistant"):
        full_response = st.write_stream(get_response_stream(son_mesajlar))
        model_info = st.session_state.get("last_model", "")
        token_info = st.session_state.get("last_tokens", "")
        meta_bilgi = f"⚡ Yanıtlayan: {model_info}" + (f"  •  📊 {token_info}" if token_info else "")
        st.caption(meta_bilgi)

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response,
        "meta": meta_bilgi,
    })
