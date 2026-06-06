import streamlit as st
import anthropic

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Lab Kimia — Politeknik AKA Bogor",
    page_icon="⚗️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CUSTOM CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=Inter:wght@300;400;500;600&display=swap');

/* Root & base */
:root {
    --accent: #00d4aa;
    --accent2: #3b82f6;
    --bg2: #111827;
    --bg3: #1a2235;
    --text2: #94a3b8;
}
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #0a0e1a;
    color: #f0f4ff;
}
.stApp { background: linear-gradient(135deg,#0a0e1a 0%,#0d1524 100%); }

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── HERO ── */
.hero-wrap {
    background: radial-gradient(ellipse 80% 50% at 20% 10%, rgba(0,212,170,.08) 0%,transparent 60%),
                radial-gradient(ellipse 60% 40% at 80% 80%, rgba(59,130,246,.08) 0%,transparent 60%);
    padding: 4rem 2rem 3rem;
    text-align: center;
    border-bottom: 1px solid rgba(255,255,255,.07);
}
.hero-badge {
    display: inline-block;
    background: rgba(0,212,170,.1);
    border: 1px solid rgba(0,212,170,.3);
    border-radius: 100px;
    padding: 6px 18px;
    font-size: .78rem;
    color: #00d4aa;
    letter-spacing: .06em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2rem, 5vw, 3.8rem);
    font-weight: 800;
    letter-spacing: -.03em;
    line-height: 1.1;
    margin-bottom: 1rem;
}
.hero-title span {
    background: linear-gradient(135deg, #00d4aa, #3b82f6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    color: #94a3b8;
    font-size: 1rem;
    max-width: 520px;
    margin: 0 auto 2rem;
    line-height: 1.7;
}
.stats-row {
    display: flex;
    justify-content: center;
    gap: 1px;
    background: rgba(255,255,255,.07);
    border: 1px solid rgba(255,255,255,.07);
    border-radius: 14px;
    overflow: hidden;
    max-width: 500px;
    margin: 0 auto;
}
.stat-box {
    flex: 1;
    background: #111827;
    padding: 1.2rem 1rem;
    text-align: center;
}
.stat-num {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    color: #00d4aa;
}
.stat-lbl { font-size: .75rem; color: #94a3b8; margin-top: 3px; }

/* ── NAV TABS ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,.04);
    border-bottom: 1px solid rgba(255,255,255,.07);
    padding: 0 1.5rem;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #94a3b8 !important;
    border-radius: 8px 8px 0 0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: .88rem !important;
    padding: .6rem 1.1rem !important;
    border: none !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(0,212,170,.12) !important;
    color: #00d4aa !important;
    border-bottom: 2px solid #00d4aa !important;
}
.stTabs [data-baseweb="tab-panel"] { padding: 2rem 2rem 3rem !important; }

/* ── ALAT CARDS ── */
.alat-card {
    background: #111827;
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 16px;
    overflow: hidden;
    transition: all .25s;
    cursor: pointer;
    height: 100%;
}
.alat-card:hover {
    border-color: rgba(0,212,170,.4);
    transform: translateY(-3px);
    box-shadow: 0 10px 30px rgba(0,212,170,.1);
}
.alat-emoji-wrap {
    background: #1a2235;
    padding: 1.5rem;
    text-align: center;
    font-size: 3.5rem;
    position: relative;
}
.cat-badge {
    position: absolute;
    top: 10px; right: 10px;
    font-size: .65rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: .05em;
    padding: 3px 9px;
    border-radius: 100px;
}
.cat-gelas   { background: rgba(59,130,246,.15); color: #60a5fa; }
.cat-ukur    { background: rgba(245,158,11,.15); color: #fbbf24; }
.cat-pemanas { background: rgba(239,68,68,.15);  color: #f87171; }
.cat-filter  { background: rgba(168,85,247,.15); color: #c084fc; }
.cat-analisis{ background: rgba(0,212,170,.15);  color: #00d4aa; }
.cat-k3      { background: rgba(34,197,94,.15);  color: #4ade80; }
.alat-body { padding: 1rem 1.1rem 1.2rem; }
.alat-name {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: .95rem;
    margin-bottom: .3rem;
}
.alat-desc { font-size: .78rem; color: #94a3b8; line-height: 1.5; }
.tag-row { display: flex; flex-wrap: wrap; gap: 5px; margin-top: .6rem; }
.tag {
    font-size: .68rem;
    padding: 2px 7px;
    border-radius: 5px;
    background: rgba(255,255,255,.05);
    color: #94a3b8;
    border: 1px solid rgba(255,255,255,.08);
}

/* ── EXPANDER (detail) ── */
.stExpander {
    background: #111827 !important;
    border: 1px solid rgba(255,255,255,.08) !important;
    border-radius: 14px !important;
}
.stExpander > details > summary {
    color: #f0f4ff !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
}

/* ── CHAT ── */
.chat-bubble-ai {
    background: #111827;
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 14px 14px 14px 4px;
    padding: .8rem 1rem;
    margin: .5rem 0;
    max-width: 80%;
    font-size: .88rem;
    line-height: 1.6;
}
.chat-bubble-user {
    background: #00d4aa;
    color: #000;
    border-radius: 14px 14px 4px 14px;
    padding: .8rem 1rem;
    margin: .5rem 0 .5rem auto;
    max-width: 80%;
    font-size: .88rem;
    font-weight: 500;
    line-height: 1.6;
    text-align: right;
}
.chat-row-ai  { display: flex; align-items: flex-start; gap: 10px; margin-bottom: .5rem; }
.chat-row-user{ display: flex; flex-direction: row-reverse; gap: 10px; margin-bottom: .5rem; }
.avatar {
    width: 34px; height: 34px;
    border-radius: 9px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.1rem;
    flex-shrink: 0;
}
.avatar-ai   { background: rgba(59,130,246,.15); }
.avatar-user { background: rgba(0,212,170,.15); }

/* ── K3 CARDS ── */
.k3-card {
    background: #111827;
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 14px;
    padding: 1.3rem;
    transition: all .25s;
    height: 100%;
}
.k3-card:hover { border-color: rgba(245,158,11,.35); transform: translateY(-2px); }
.k3-icon { font-size: 2rem; margin-bottom: .7rem; }
.k3-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: .9rem;
    margin-bottom: .4rem;
}
.k3-text { font-size: .8rem; color: #94a3b8; line-height: 1.55; }

/* ── QUIZ ── */
.quiz-card {
    background: #111827;
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 18px;
    padding: 2rem;
    max-width: 720px;
    margin: 0 auto;
}
.quiz-q {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    line-height: 1.45;
    margin-bottom: 1.2rem;
}
.progress-txt { font-size: .8rem; color: #94a3b8; margin-bottom: .3rem; }

/* ── SEARCH BAR ── */
.stTextInput > div > div > input {
    background: #111827 !important;
    border: 1px solid rgba(255,255,255,.1) !important;
    border-radius: 10px !important;
    color: #f0f4ff !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextInput > div > div > input:focus {
    border-color: #00d4aa !important;
    box-shadow: none !important;
}/* ── SELECT / RADIO ── */
.stSelectbox > div > div { background: #111827 !important; border-radius: 10px !important; color: #f0f4ff !important; }
.stRadio > div { gap: 8px !important; }
.stRadio label { background: #1a2235 !important; border-radius: 8px !important; padding: 8px 14px !important; border: 1px solid rgba(255,255,255,.08) !important; color: #f0f4ff !important; cursor: pointer !important; }
.stRadio label:hover { border-color: #3b82f6 !important; }

/* ── BUTTONS ── */
.stButton > button {
    background: #00d4aa !important;
    color: #000 !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    border: none !important;
    border-radius: 10px !important;
    padding: .55rem 1.4rem !important;
    transition: all .2s !important;
}
.stButton > button:hover { opacity: .85 !important; transform: translateY(-1px) !important; }

/* ── SECTION HEADER ── */
.sec-header {
    border-left: 3px solid #00d4aa;
    padding-left: 1rem;
    margin-bottom: 1.5rem;
}
.sec-header h2 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.5rem;
    margin: 0 0 .2rem;
}
.sec-header p { color: #94a3b8; font-size: .85rem; margin: 0; }

/* ── SPEC TABLE ── */
.spec-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: .5rem; }
.spec-item { background: #1a2235; border-radius: 9px; padding: .7rem .9rem; }
.spec-key { font-size: .7rem; color: #94a3b8; }
.spec-val { font-size: .85rem; font-weight: 600; margin-top: 2px; }
.safety-item { display: flex; gap: 8px; padding: 5px 0; font-size: .83rem; color: #94a3b8; }
</style>
""", unsafe_allow_html=True)

# ── DATA ─────────────────────────────────────────────────────────────────────
ALAT = [
    # ── GELAS ──
    dict(emoji="🧪", nama="Tabung Reaksi", cat="gelas", cat_lbl="Gelas",
         desc="Tabung silinder terbuka dari kaca borosilikat untuk menyimpan, mencampur, atau memanaskan sejumlah kecil larutan.",
         fungsi="Mereaksikan zat skala kecil, memanaskan sampel, uji organoleptik larutan.",
         specs=[("Bahan","Kaca borosilikat"),("Volume","10–25 mL"),("Suhu maks","500 °C"),("Bentuk","Silinder terbuka")],
         safety=["Gunakan penjepit saat memanaskan","Arahkan mulut tabung menjauhi orang","Isi max 1/3 volume","Dinginkan sebelum dipegang"],
         tags=["pemanasan","reaksi","skala kecil"]),
    dict(emoji="⚗️", nama="Labu Erlenmeyer", cat="gelas", cat_lbl="Gelas",
         desc="Labu kerucut berleher sempit untuk mencegah tumpahan saat dikocok, sangat umum dalam titrasi.",
         fungsi="Wadah titrasi, kultivasi media, penyimpanan larutan, reaksi dengan pengocokan.",
         specs=[("Bahan","Kaca borosilikat"),("Volume","50–2000 mL"),("Bentuk","Kerucut + leher sempit"),("Akurasi skala","±5%")],
         safety=["Periksa retakan sebelum digunakan","Gunakan clamp jika dipanaskan","Jangan tutup rapat saat ada gas","Letakkan di permukaan datar"],
         tags=["titrasi","pengocokan","reaksi"]),
    dict(emoji="🫙", nama="Gelas Beker", cat="gelas", cat_lbl="Gelas",
         desc="Wadah silinder berbibir menuang untuk mencampur, memanaskan, dan menyiapkan larutan. Bukan untuk pengukuran presisi.",
         fungsi="Mencampur larutan, memanaskan cairan, menampung filtrat, pelarutan zat.",
         specs=[("Bahan","Kaca / Plastik PP"),("Volume","25–5000 mL"),("Akurasi skala","±5%"),("Tahan suhu","200 °C (kaca)")],
         safety=["Bukan untuk pengukuran presisi","Gunakan kasa asbes saat dipanaskan","Jauhkan dari tepi meja","Periksa tidak retak"],
         tags=["umum","pelarutan","pencampuran"]),
    dict(emoji="🫗", nama="Labu Kjeldahl", cat="gelas", cat_lbl="Gelas",
         desc="Labu berbentuk pir berleher panjang, dirancang khusus untuk destruksi sampel organik pada analisis kadar nitrogen (protein).",
         fungsi="Destruksi basah sampel organik, penentuan kadar nitrogen/protein metode Kjeldahl.",
         specs=[("Bahan","Kaca borosilikat"),("Volume","100–800 mL"),("Leher","Panjang & sempit"),("Aplikasi","Analisis protein")],
         safety=["Gunakan di lemari asam","Tambahkan batu didih","Awasi tekanan gas H₂SO₄ panas","Gunakan APD lengkap"],
         tags=["protein","destruksi","nitrogen"]),
    dict(emoji="🥃", nama="Labu Destilasi", cat="gelas", cat_lbl="Gelas",
         desc="Labu bulat berleher satu dengan cabang samping (side arm) untuk proses destilasi sederhana maupun fraksinasi.",
         fungsi="Destilasi sederhana, pemisahan campuran cair berdasarkan titik didih, pemurnian pelarut.",
         specs=[("Bahan","Kaca borosilikat"),("Volume","100–2000 mL"),("Cabang","Side arm 75°"),("Tipe","Round bottom flask")],
         safety=["Selalu gunakan batu didih","Pasang semua sambungan erat sebelum dipanaskan","Jangan memanaskan labu kosong","Jaga tekanan tidak berlebih"],
         tags=["destilasi","pemurnian","pemisahan"]),
    dict(emoji="🧊", nama="Cawan Petri", cat="gelas", cat_lbl="Gelas",
         desc="Wadah dangkal bulat dengan tutup, terbuat dari kaca atau plastik, untuk menumbuhkan dan mengamati koloni mikroorganisme.",
         fungsi="Kultivasi mikroba pada media agar, uji sensitivitas antibiotik, penguapan larutan.",
         specs=[("Bahan","Kaca/Plastik PS"),("Diameter","60–150 mm"),("Tinggi","10–15 mm"),("Sterilisasi","Autoklaf/oven")],
         safety=["Sterilkan sebelum digunakan","Jangan buka di luar area steril","Buang media bekas dengan benar","Tandai dengan label jelas"],
         tags=["mikrobiologi","steril","kultur"]),

    # ── UKUR ──
    dict(emoji="🔭", nama="Labu Ukur", cat="ukur", cat_lbl="Ukur",
         desc="Labu pir berleher panjang satu tanda batas untuk membuat larutan standar dengan volume sangat presisi.",
         fungsi="Pembuatan larutan standar, pengenceran presisi, preparasi sampel analitik.",
         specs=[("Akurasi","±0.1–0.3 mL"),("Volume","10–2000 mL"),("Bahan","Kaca borosilikat A"),("Kelas","A (Analitik)")],
         safety=["Tambahkan solven sedikit demi sedikit","Homogenkan dengan membalik 10–15×","Jauhkan dari sumber panas","Jangan untuk pemanasan"],
         tags=["presisi","pengenceran","standar"]),
    dict(emoji="📏", nama="Buret", cat="ukur", cat_lbl="Ukur",
         desc="Tabung kaca panjang berskala dengan stopcock di bawah untuk menambahkan titran secara presisi dalam titrasi.",
         fungsi="Titrasi volumetri — mengukur volume titran hingga presisi 0.01 mL.",
         specs=[("Volume","25 atau 50 mL"),("Divisi terkecil","0.1 mL"),("Akurasi baca","±0.02 mL"),("Bahan","Kaca borosilikat")],
         safety=["Bilas dengan titran sebelum mengisi","Hilangkan gelembung udara","Baca miniskus bawah (larutan bening)","Cuci segera setelah titrasi"],
         tags=["titrasi","volumetri","presisi"]),
    dict(emoji="💉", nama="Pipet Volume", cat="ukur", cat_lbl="Ukur",
         desc="Pipet one-mark akurasi tinggi untuk memindahkan volume larutan tertentu secara presisi. Digunakan dengan rubber bulb atau filler.",
         fungsi="Transfer volume presisi dalam analisis volumetri dan gravimetri.",
         specs=[("Volume","1–100 mL (tetap)"),("Toleransi","±0.01–0.08 mL"),("Kelas","A (Analitik)"),("Bahan","Kaca borosilikat")],
         safety=["Jangan mengisap dengan mulut","Baca tanda batas sejajar mata","Tiriskan hingga tetes terakhir berhenti","Keringkan bagian luar sebelum digunakan"],
         tags=["presisi","transfer","analitik"]),
    dict(emoji="🩸", nama="Pipet Mohr (Ukur)", cat="ukur", cat_lbl="Ukur",
         desc="Pipet berskala penuh dari ujung hingga ujung, memungkinkan pengukuran berbagai volume berbeda dalam satu pipet.",
         fungsi="Transfer berbagai volume larutan, pengenceran serial, kerja di lapangan.",
         specs=[("Volume","1–25 mL (variabel)"),("Divisi","0.1 mL"),("Kelas","B (Teknis)"),("Bahan","Kaca")],
         safety=["Jangan mengisap dengan mulut","Gunakan bulb atau filler","Perhatikan tanda 0 ada di atas","Bilas sebelum mengisi"],
         tags=["ukur","variabel","pengenceran"]),
    dict(emoji="🌡️", nama="Termometer", cat="ukur", cat_lbl="Ukur",
         desc="Alat pengukur suhu larutan atau udara. Di laboratorium modern digunakan termometer digital atau alkohol.",
         fungsi="Mengukur suhu larutan, titik didih/lebur, monitoring reaksi ekso/endotermik.",
         specs=[("Rentang","-10 hingga 360 °C"),("Divisi","1 °C atau 0.1 °C"),("Media","Alkohol/Digital"),("Akurasi","±0.5–1 °C")],
         safety=["Jangan gunakan di atas batas suhu maks","Jika merkuri pecah — laporkan segera","Jangan aduk larutan dengan termometer","Jauhkan dari benturan"],
         tags=["suhu","pengukuran","monitoring"]),
    dict(emoji="🔲", nama="Gelas Ukur", cat="ukur", cat_lbl="Ukur",
         desc="Wadah silinder berskala untuk mengukur volume cairan secara semi-presisi. Lebih akurat dari beker namun kurang dari labu ukur.",
         fungsi="Mengukur volume cairan umum, menyiapkan larutan non-kritis, pengukuran lapangan.",
         specs=[("Volume","10–2000 mL"),("Akurasi","±2–5%"),("Bahan","Kaca/PP"),("Divisi","1–10 mL")],
         safety=["Letakkan di permukaan datar saat membaca","Baca miniskus bawah sejajar mata","Bukan untuk pengukuran sangat presisi","Periksa tidak retak"],
         tags=["semi-presisi","ukur volume","umum"]),

    # ── PEMANAS ──
    dict(emoji="🔥", nama="Pembakar Bunsen", cat="pemanas", cat_lbl="Pemanas",
         desc="Pembakar gas portabel menghasilkan nyala api terbuka untuk pemanasan, sterilisasi, dan uji nyala ion logam.",
         fungsi="Pemanasan larutan, sterilisasi alat inokulasi, flame test ion logam.",
         specs=[("Bahan bakar","Gas alam/LPG"),("Suhu nyala","hingga 1500 °C"),("Jenis nyala","Biru (oksidasi)/Kuning (reduksi)"),("Burner","11–13 mm")],
         safety=["Periksa selang gas sebelum menyalakan","Ikat rambut panjang","Jauhkan pelarut organik","Matikan segera setelah selesai","Jangan tinggalkan menyala tanpa pengawasan"],
         tags=["pemanasan","nyala api","sterilisasi"]),
    dict(emoji="🍳", nama="Hot Plate & Stirrer", cat="pemanas", cat_lbl="Pemanas",
         desc="Pemanas elektrik dengan/tanpa magnetic stirrer. Lebih aman dibanding Bunsen karena tidak ada nyala api terbuka.",
         fungsi="Pemanasan tanpa nyala api, pengadukan + pemanasan simultan, preparasi buffer.",
         specs=[("Suhu maks","300–500 °C"),("RPM","0–1600 rpm"),("Piringan","14×14 cm"),("Daya","500–800 W")],
         safety=["Piringan panas tidak selalu terlihat — tandai","Jangan letakkan bahan mudah terbakar di sekitar","Gunakan stir bar sesuai ukuran","Matikan dan cabut saat tidak digunakan"],
         tags=["pemanasan","pengadukan","aman"]),
    dict(emoji="🌡️", nama="Waterbath", cat="pemanas", cat_lbl="Pemanas",
         desc="Bak berisi air yang dipanaskan pada suhu konstan. Digunakan untuk inkubasi atau pemanasan sampel dengan suhu terkontrol.",
         fungsi="Inkubasi enzim, pemanasan sampel suhu konstan, pencairan bahan beku.",
         specs=[("Suhu","Ruang – 100 °C"),("Kapasitas","2–30 L"),("Kontrol","Termostat digital"),("Keseragaman","±0.5 °C")],
         safety=["Pastikan air cukup sebelum menyalakan","Jangan gunakan wadah plastik yang tidak tahan panas","Bersihkan secara berkala","Matikan saat tidak digunakan"],
         tags=["inkubasi","suhu konstan","enzim"]),
    dict(emoji="♨️", nama="Oven Laboratorium", cat="pemanas", cat_lbl="Pemanas",
         desc="Oven dengan suhu terkontrol untuk mengeringkan peralatan kaca, sampel, atau mensterilkan alat non-plastik.",
         fungsi="Pengeringan alat kaca, sterilisasi kering, penentuan kadar air (moisture content).",
         specs=[("Suhu","40–300 °C"),("Volume","20–100 L"),("Akurasi","±2–5 °C"),("Sirkulasi","Forced convection")],
         safety=["Jangan memasukkan bahan mudah terbakar","Gunakan sarung tangan tahan panas","Biarkan mendingin sebelum dibuka penuh","Jangan memanaskan bahan higroskopis tanpa wadah tertutup"],
         tags=["pengeringan","sterilisasi","kadar air"]),
    dict(emoji="🏭", nama="Tanur (Furnace)", cat="pemanas", cat_lbl="Pemanas",
         desc="Pemanas suhu sangat tinggi (muffle furnace) untuk pengabuan sampel organik dan penentuan kadar abu.",
         fungsi="Pengabuan bahan organik, penentuan kadar abu, sintesis keramik/oksida logam.",
         specs=[("Suhu maks","1000–1200 °C"),("Volume","2–20 L"),("Waktu pemanasan","30–60 menit ke suhu maks"),("Bahan ruang","Firebrick/Alumina")],
         safety=["Gun"]
