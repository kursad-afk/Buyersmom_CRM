import streamlit as st
import pandas as pd
import os
from datetime import datetime
import time

# 🔒 GÜVENLİK: Giriş Bilgileri
KULLANICI_ADI = "admin"
SIFRE = "Buyersmom2026!" 

# Veritabanı Dosyaları
VERI_DOSYASI = "crm_verileri.csv"
GOREV_DOSYASI = "yapilacaklar.csv"
LOGO_URL = "https://i.imgur.com/izyotIw.png"

# Kolon Yapıları (Şirket ID En Başa Eklendi)
KOLONLAR = [
    "Şirket ID", "Şirket Markası", "Ülke", "Yetkili Adı Soyadı", "Şirket Adı", 
    "Web Sitesi", "Telefon", "E-posta", "Müşteri Türü", "Süreç Durumu", "Not Geçmişi"
]

GOREV_KOLONLARI = ["ID", "Gövde", "Tamamlandi", "TamamlanmaTarihi"]

# Dosya Kontrolleri
if not os.path.exists(VERI_DOSYASI):
    pd.DataFrame(columns=KOLONLAR).to_csv(VERI_DOSYASI, index=False)

if not os.path.exists(GOREV_DOSYASI):
    pd.DataFrame(columns=GOREV_KOLONLARI).to_csv(GOREV_DOSYASI, index=False)

st.set_page_config(page_title="Buyersmom CRM", page_icon="💼", layout="wide")

# --- 🎯 YAZI BOYUTUNU BÜYÜTME (DINAMIK CSS) ---
st.markdown("""
    <style>
    html, body, [data-testid="stWidgetLabel"], p, label, .stSelectbox, .stMultiSelect {
        font-size: 16px !important;
    }
    div.stDataFrame div[data-testid="stTable"] td, div.stDataFrame div[data-testid="stTable"] th {
        font-size: 15px !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 18px !important;
        font-weight: 500 !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 42px !important;
    }
    .todo-konteyner {
        max-height: 450px;
        overflow-y: auto;
        padding: 15px;
        border: 1px solid rgba(128, 128, 128, 0.2);
        border-radius: 8px;
    }
    </style>
    """, unsafe_allow_html=True)

# Giriş Kontrolü
if "giris_yapildi" not in st.session_state:
    st.session_state["giris_yapildi"] = False

if not st.session_state["giris_yapildi"]:
    c_logo1, c_logo2, c_logo3 = st.columns([2, 1, 2])
    with c_logo2:
        st.image(LOGO_URL, use_container_width=True)
    st.subheader("🔑 Buyersmom CRM Giriş Paneli")
    
    col_login1, col_login2, col_login3 = st.columns([1.5, 1, 1.5])
    with col_login2:
        username = st.text_input("Kullanıcı Adı")
        password = st.text_input("Şifre", type="password")
        if st.button("Giriş Yap", use_container_width=True):
            if username == KULLANICI_ADI and password == SIFRE:
                st.session_state["giris_yapildi"] = True
                st.success("Giriş başarılı!")
                st.rerun()
            else:
                st.error("Hatalı kullanıcı adı veya şifre!")
    st.write("---")
    st.caption("Developed by Kürşad Konat")
    st.stop()

# Güvenli Veri Yükleme
df_crm = pd.read_csv(VERI_DOSYASI).astype(str).replace("nan", "")
df_gorev = pd.read_csv(GOREV_DOSYASI)
df_gorev["Tamamlandi"] = df_gorev["Tamamlandi"].astype(bool)
df_gorev["TamamlanmaTarihi"] = df_gorev["TamamlanmaTarihi"].astype(str).replace("nan", "")

ULKELER = ["Türkiye", "ABD", "Almanya", "İngiltere", "Fransa", "İtalya", "Hollanda", "BAE", "Katar", "Suudi Arabistan", "Azerbaycan", "Rusya", "Çin", "Diğer"]
surec_secenekleri = ["Mail atıldı", "Teklif Verildi", "Katalog Gönderildi", "Ödeme Yapması Bekleniyor", "Bizden cevap bekliyor"]

# --- 🎯 OTOMATİK AKILLI ID ÜRETME FONKSİYONU ---
def yeni_sirket_id_goster():
    simdi = datetime.now()
    yil_ay_prefix = simdi.strftime("%Y%m") # Örn: "202607"
    
    if df_crm.empty or "Şirket ID" not in df_crm.columns:
        return f"{yil_ay_prefix}001"
    
    # Mevcut ID'lerden ilgili aya ait olanları filtrele
    aylik_id_listesi = df_crm[df_crm["Şirket ID"].str.startswith(yil_ay_prefix)]["Şirket ID"]
    
    if aylik_id_listesi.empty:
        return f"{yil_ay_prefix}001"
    
    # En yüksek ID'yi bul ve 1 artır
    en_yuksek_id = aylik_id_listesi.astype(int).max()
    return str(en_yuksek_id + 1)

# --- YAN MENÜ ---
st.sidebar.image(LOGO_URL, use_container_width=True)
st.sidebar.write("---")
st.sidebar.header("➕ Yeni Müşteri Ekle")

# Bir sonraki ID'yi canlı olarak gösterelim
o_anki_id = yeni_sirket_id_goster()
st.sidebar.info(f"🆔 Gelecek Kayıt ID: **{o_anki_id}**")

secilen_marka = st.sidebar.selectbox("Hangi Şirket Müşterisi?", ["BuyersMom", "Diavene"])
secilen_ulke = st.sidebar.selectbox("Ülke Seçin", ULKELER)
yeni_yetkili = st.sidebar.text_input("Yetkili Adı Soyadı")
yeni_sirket = st.sidebar.text_input("Şirket Adı")
yeni_web = st.sidebar.text_input("Web Sitesi")
yeni_tel = st.sidebar.text_input("Telefon")
yeni_eposta = st.sidebar.text_input("E-posta")
yeni_tur = st.sidebar.selectbox("Müşteri Türü", ["Potansiyel Müşteri", "Mevcut Müşteri"])
secilen_surecler = st.sidebar.multiselect("Müşteri ile ne durumdayız?", surec_secenekleri)
ilk_not = st.sidebar.text_area("İlk Görüşme Notu")

if st.sidebar.button("Müşteriyi Kaydet", use_container_width=True):
    if yeni_yetkili and yeni_sirket:
        urec_str = ", ".join(secilen_surecler) if secilen_surecler else "Belirtilmedi"
        not_gecmisi_str = f"[{datetime.now().strftime('%d.%m.%Y %H:%M')}] {ilk_not}" if ilk_not else ""
        
        # Akıllı üretilen ID ile kaydetme
        yeni_satir = pd.DataFrame([[o_anki_id, secilen_marka, secilen_ulke, yeni_yetkili, yeni_sirket, yeni_web, yeni_tel, yeni_eposta, yeni_tur, urec_str, not_gecmisi_str]], columns=KOLONLAR).astype(str)
        df_crm = pd.concat([df_crm, yeni_satir], ignore_index=True)
        df_crm.to_csv(VERI_DOSYASI, index=False)
        st.sidebar.success(f"{yeni_sirket} kaydedildi!")
        st.rerun()
    else:
        st.sidebar.error("Lütfen Yetkili ve Şirket Adını doldurun.")

st.sidebar.write("---")
if st.sidebar.button("🚪 Güvenli Çıkış", use_container_width=True):
    st.session_state["giris_yapildi"] = False
    st.rerun()

# --- ANA EKRAN ---
st.title("💼 Buyersmom CRM Takip Programı")

toplam_sirket_sayisi = len(df_crm[df_crm["Şirket ID"].str.strip() != ""]) if not df_crm.empty else 0

sayac = {s: 0 for s in surec_secenekleri}
for index, row in df_crm.iterrows():
    val = str(row["Süreç Durumu"])
    for s in surec_secenekleri:
        if s in val: sayac[s] += 1

st.subheader("📊 Genel Durum Panosu")
m0, m1, m2, m3 = st.columns(4)
with m0: st.metric(label="🏢 Toplam Kayıtlı Şirket", value=toplam_sirket_sayisi)
with m1: st.metric(label="📧 Toplam Mail Atılan Şirket", value=sayac["Mail atıldı"])
with m2: st.metric(label="📄 Toplam Teklif Verilen Şirket", value=sayac["Teklif Verildi"])
with m3: st.metric(label="📖 Toplam Katalog Gönderilen", value=sayac["Katalog Gönderildi"])

st.write("---")

sekme1, sekme2, sekme3 = st.tabs(["📊 Müşteri Listesi & Yönetim", "📈 Detaylı Grafikler", "📝 Yapılacaklar (To-Do)"])

with sekme1:
    st.subheader("Mevcut Şirketleriniz")
    if df_crm.empty or toplam_sirket_sayisi == 0:
        st.info("Henüz eklenmiş bir şirket bulunmuyor.")
    else:
        col_f1, col_f2, col_f3 = st.columns(3)
        with col_f1: filtre_marka = st.multiselect("Markaya Göre:", ["BuyersMom", "Diavene"], default=["BuyersMom", "Diavene"])
        with col_f2: filtre_tur = st.multiselect("Müşteri Türüne Göre:", ["Potansiyel Müşteri", "Mevcut Müşteri"], default=["Potansiyel Müşteri", "Mevcut Müşteri"])
        with col_f3: filtre_surec = st.multiselect("Müşteri Süreç Durumuna Göre:", surec_secenekleri, default=surec_secenekleri)
            
        df_filtreli = df_crm[df_crm["Şirket Markası"].isin(filtre_marka) & df_crm["Müşteri Türü"].isin(filtre_tur)]
        if len(filtre_surec) < len(surec_secenekleri):
            df_filtreli = df_filtreli[df_filtreli["Süreç Durumu"].apply(lambda x: any(s in str(x) for s in filtre_surec))]
            
        st.dataframe(df_filtreli, use_container_width=True, hide_index=True)
        
    st.write("---")
    
    st.subheader("🔄 Şirket Güncelleme, Not Ekleme ve Silme")
    if toplam_sirket_sayisi > 0:
        # Arama kutusunda hem ID hem şirket adını göstererek kolay seçim sağlıyoruz
        sirket_secenekleri_listesi = [f"{row['Şirket ID']} - {row['Şirket Adı']}" for _, row in df_crm.iterrows() if row['Şirket ID'].strip() != ""]
        secilen_sirket_girdi = st.selectbox("İşlem yapılacak Şirketi Seçin (ID - Şirket Adı):", sirket_secenekleri_listesi)
        
        secilen_id = secilen_sirket_girdi.split(" - ")[0]
        secilen_df = df_crm[df_crm["Şirket ID"] == secilen_id]
        
        if not secilen_df.empty:
            sirket_verisi = secilen_df.iloc[0]
            c1, c2 = st.columns(2)
            with c1:
                st.write(f"**Mevcut Süreç Durumu:** {sirket_verisi['Süreç Durumu']}")
                yeni_guncel_surecler = st.multiselect("Süreç Durumunu Güncelle:", surec_secenekleri, default=[x.strip() for x in str(sirket_verisi['Süreç Durumu']).split(",") if x.strip() in surec_secenekleri])
                yeni_guncel_tur = st.selectbox("Müşteri Türünü Güncelle:", ["Potansiyel Müşteri", "Mevcut Müşteri"], index=0 if sirket_verisi["Müşteri Türü"] == "Potansiyel Müşteri" else 1)
                
                st.write("**📝 Yeni Not Ekle**")
                eklenecek_not = st.text_area("Notunuzu buraya yazın:", key="yeni_not_alani")
                
                if st.button("Değişiklikleri ve Notu Kaydet", use_container_width=True):
                    guncel_surec_str = ", ".join(yeni_guncel_surecler) if yeni_guncel_surecler else "Belirtilmedi"
                    df_crm.loc[df_crm["Şirket ID"] == secilen_id, "Süreç Durumu"] = guncel_surec_str
                    df_crm.loc[df_crm["Şirket ID"] == secilen_id, "Müşteri Türü"] = yeni_guncel_tur
                    
                    eski_notlar = str(sirket_verisi["Not Geçmişi"]) if pd.notna(sirket_verisi["Not Geçmişi"]) else ""
                    if eklenecek_not.strip():
                        tüm_notlar = f"[{datetime.now().strftime('%d.%m.%Y %H:%M')}] {eklenecek_not.strip()} \n| {eski_notlar}" if eski_notlar else f"[{datetime.now().strftime('%d.%m.%Y %H:%M')}] {eklenecek_not.strip()}"
                        df_crm.loc[df_crm["Şirket ID"] == secilen_id, "Not Geçmişi"] = tüm_notlar
                    
                    df_crm.to_csv(VERI_DOSYASI, index=False)
                    st.success("Bilgiler güncellendi!")
                    st.rerun()
                    
            with c2:
                st.write("**📑 Şirket Not Geçmişi:**")
                if sirket_verisi["Not Geçmişi"]:
                    for n in str(sirket_verisi["Not Geçmişi"]).split(" \n| "):
                        if n.strip(): st.info(n)
                else: st.caption("Henüz bir not yok.")
                
                st.write("---")
                
                with st.popover("🚨 Şirketi Sistemden Tamamen Sil", use_container_width=True):
                    st.write(f"**{sirket_verisi['Şirket Adı']}** şirketini silme işlemini onaylıyor musunuz?")
                    if st.button("Evet, Kesinlikle Sil", key="btn_sirket_sil", use_container_width=True):
                        df_crm = df_crm[df_crm["Şirket ID"] != secilen_id]
                        df_crm.to_csv(VERI_DOSYASI, index=False)
                        st.success("Hayırlısı Olsun Başarı İle Silindi")
                        time.sleep(1)
                        st.rerun()

with sekme2:
    st.subheader("📊 Süreç Aşamalarına Göre Şirket Dağılımı")
    if toplam_sirket_sayisi > 0:
        st.bar_chart(data=pd.DataFrame(list(sayac.items()), columns=["Süreç", "Şirket Sayısı"]), x="Süreç", y="Şirket Sayısı")
    else: st.info("Grafik için kayıtlı şirket olmalıdır.")

# --- 📝 YAPILACAKLAR (TO-DO) SEKME YÖNETİMİ ---
with sekme3:
    st.subheader("📝 Yapılacak İşler Listesi")
    
    c_g1, c_g2 = st.columns([4, 1])
    with c_g1:
        yeni_gorev_metni = st.text_input("Yapılacak yeni bir iş/görev yazın:", placeholder="Örn: X şirketi aranacak, katalog istenecek...")
    with c_g2:
        st.write("<br>", unsafe_allow_html=True)
        if st.button("➕ Görevi Ekle", use_container_width=True) and yeni_gorev_metni.strip():
            yeni_id = int(df_gorev["ID"].max() + 1) if not df_gorev.empty else 1
            yeni_satir = pd.DataFrame([[yeni_id, yeni_gorev_metni.strip(), False, ""]], columns=GOREV_KOLONLARI)
            df_gorev = pd.concat([df_gorev, yeni_satir], ignore_index=True)
            df_gorev.to_csv(GOREV_DOSYASI, index=False)
            st.rerun()

    st.write("---")
    
    filtre_durumu = st.radio("Görevleri Filtrele:", ["Hepsi", "Tamamlanmayanlar", "Tamamlananlar"], horizontal=True)
    
    if filtre_durumu == "Tamamlanmayanlar":
        gosterilecek_gorevler = df_gorev[df_gorev["Tamamlandi"] == False]
    elif filtre_durumu == "Tamamlananlar":
        gosterilecek_gorevler = df_gorev[df_gorev["Tamamlandi"] == True]
    else:
        gosterilecek_gorevler = df_gorev

    if gosterilecek_gorevler.empty:
        st.info("Bu filtrelere uygun bir görev bulunmuyor.")
    else:
        st.write("**Görevler listesi (Kaydırılabilir Alan):**")
        
        st.markdown('<div class="todo-konteyner">', unsafe_allow_html=True)
        
        for idx, row in gosterilecek_gorevler.iterrows():
            g_id = row["ID"]
            g_metin = row["Gövde"]
            g_durum = bool(row["Tamamlandi"])
            g_tarih = str(row["TamamlanmaTarihi"])
            
            etiket = g_metin
            if g_durum and g_tarih:
                etiket += f"  🟢 *(Yapıldı: {g_tarih})*"
            
            col_task, col_del = st.columns([4, 1.5])
            
            with col_task:
                onay = st.checkbox(etiket, value=g_durum, key=f"chk_{g_id}")
                if onay != g_durum:
                    df_gorev.loc[df_gorev["ID"] == g_id, "Tamamlandi"] = onay
                    if onay:
                        df_gorev.loc[df_gorev["ID"] == g_id, "TamamlanmaTarihi"] = datetime.now().strftime("%d.%m.%Y %H:%M")
                    else:
                        df_gorev.loc[df_gorev["ID"] == g_id, "TamamlanmaTarihi"] = ""
                    df_gorev.to_csv(GOREV_DOSYASI, index=False)
                    st.rerun()
            
            with col_del:
                with st.popover("🗑️ Sil", use_container_width=True):
                    st.write("Silme işlemini onaylıyor musunuz?")
                    if st.button("Evet, Sil", key=f"btn_del_real_{g_id}", use_container_width=True):
                        df_gorev = df_gorev[df_gorev["ID"] != g_id]
                        df_gorev.to_csv(GOREV_DOSYASI, index=False)
                        st.success("Hayırlısı Olsun Başarı İle Silindi")
                        time.sleep(1)
                        st.rerun()
            
            st.write("<hr style='margin: 4px 0px; rgba(128, 128, 128, 0.2);'>", unsafe_allow_html=True)
                
        st.markdown('</div>', unsafe_allow_html=True)

st.write("---")
st.caption("Developed by Kürşad Konat")