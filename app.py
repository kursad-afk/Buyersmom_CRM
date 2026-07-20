import streamlit as st
import pandas as pd
from datetime import datetime
import time
import gspread
from google.oauth2.service_account import Credentials

# 🔒 GÜVENLİK: Giriş Bilgileri
KULLANICI_ADI = "admin"
SIFRE = "Buyersmom2026!" 
LOGO_URL = "https://i.imgur.com/izyotIw.png"

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

@st.cache_resource
def get_gspread_client():
    # Google'ın tam olarak istediği kusursuz yeni satır düzeniyle anahtarı buraya gömüyoruz
    private_key_clean = (
        "-----BEGIN PRIVATE KEY-----\n"
        "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQC27a5mAaS8rLO0\n"
        "tgmDqj7GYzSzJBuR53XKc8isZUh+stwsk5oKMXXeOYMTaIAeYH25Tlad2/L8EXu6\n"
        "2FRJ8WT7ktiS5ZOj2MZkkQ/UVdj+kwls5gv1Hs6X0y2uOMCNSeCDgAr5SESw4RVL\n"
        "4vjRJpVs4TEZfDjaHmlBS+F93aKd5jBfpmbXoZO882KQkEaCrYgp82bcxg10x+pp\n"
        "JvuHoekaBdwAVAb/rDwx/1AuEREQDkIcKodoSB6qZo8/c9sgEb3UG7cz8LwgYKTT\n"
        "kYq4W/izuX2dKkuUiwTJAAZAABX7RKxK2p2SqcDs1O3RxQatYEVHt4hkSI1/o4hH\n"
        "9pCuDLb1AgMBAAECggEAB+swEoBdtkEvolIDBW0YPJRM0rhsbRt88N+kPzo/MiTh\n"
        "/RgCohBUDuOkdfGfIjGBH8VxYHIGCb1kAsmclHrbqTxJHcrMYlpe9DmHWuTAePy6\n"
        "erlWqSzFOrNMle8k/rjE/ExNrU7gklucBWX06XDnJQh2jKjg+Sg53DbBsyYmBPnA\n"
        "OnW7ar1e9qomJidRaM5nySp4A28nvo4ZJa22lEagzqwyCnocTp8wI9/MPA4KYxsd\n"
        "AnZr1byXvBmGx+YY0PzwPMVLV3xCnb8K9uH552P6Ct6RURRrySZ4m0wL8OqhbQOx\n"
        "PSinmyDl4jGBRSlL21DJTUbXNypA/ziRzDtcgv9TIQKBgQDjCwfkRnYu6DFn7B1q\n"
        "iAsfDYAZriHnDn2/I9RlfAl27MtSwMylTpHDFeyt/ABTSKQlj62drr2qqW6O8v/u\n"
        "a0JL5oFAE/P+B7S9Gkn3g1cihbo0zTy4UeaIaV0xdsObxq1Q5bePF+tM68iw3yw5\n"
        "cAZAO7v3kUARsrUz/XDkznDEWQKBgQDOQk4HzaWZtM3RGz9ftm69+Mi9LIzxdQMu\n"
        "FpfGJGRIMJEwTgsOP1x1Cx0ub5TlvYiZ1biIQWXdbWi3h6il9BaH4bwF5gBXxJon\n"
        "nh+1vAXhYgInujRsOgwCNviIuGaWNe8iSfxGt1ZRy90XzOrTI9jWBy/y0f+JHNQ/\n"
        "005KHYaj/QKBgC5IoWM3uf/19Zxp1dVRxnKeHe8eQGsJ2TiN5U6K6qMDwq8r/ov0\n"
        "aGKMpaMSLD7OIChIEeyDIscXoyIhB2tjEjDG3LJjXun6SC4Ene+HJswy1rLM5APv\n"
        "Lj/Auu7KdzXaWpqTOchB6AXWSyNDW5CZ9axCgR8GzTjOZYIjuE/shbCBAoGBAK08\n"
        "O1WKf8Atf4BVplC5ZSHhxpg8xtQ2N0mKaEdfYWrQf+FWayq4ROt5PjU2OpULL6Ql\n"
        "QSwP4YKs1frv0dIwxIu0KLu7hiYxVlhYEsIM/dNjAfRkDIup5VQm32/VkTQwcH0Y\n"
        "Lu8mJTXmR/gpgEF+Jiz9NGR5xGpg8FP7IhJV4jPxAoGBANUdqKoEBLZ1bGU9veAc\n"
        "2gRL7wLmt/VF1yP31HDbmfnNmQ4JQuM+vFRU03pKJBtx7g8qcdQNIoj5GoOIZzvw\n"
        "LXp94NN/x3/8Kc03FaLAlPg9u5/ohi9J0pTVA2X9DlapZgssCUhTHpeC9DSm31ZH\n"
        "B5Q6isHEWLKn4YHJEBC9HhBH\n"
        "-----END PRIVATE KEY-----\n"
    )
    
    creds_dict = {
        "type": "service_account",
        "project_id": "buyersmom-crm-kisisel",
        "private_key_id": "ba89809f4b0b3d09df48350ffd2080bb90c3f208",
        "private_key": private_key_clean,
        "client_email": "crm-servis@buyersmom-crm-kisisel.iam.gserviceaccount.com",
        "client_id": "117496837039010457755",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/crm-servis%40buyersmom-crm-kisisel.iam.gserviceaccount.com",
        "universe_domain": "googleapis.com"
    }
    creds = Credentials.from_service_account_info(creds_dict, scopes=SCOPES)
    return gspread.authorize(creds)

try:
    gc = get_gspread_client()
except Exception as e:
    st.error(f"Google bağlantı hatası: {e}")
    st.stop()

# Google Sheets Tablo Bağlantıları
SHEET_CRM_URL = "https://docs.google.com/spreadsheets/d/1SQrOrAudWh-a9TeTFWENI5k803lh-F1il3e22NSGMr8/edit"
SHEET_GOREV_URL = "https://docs.google.com/spreadsheets/d/1H8kLMGaqA4eYj_T1Y6Ts6IfCkF0AsC8JCBk7feYMQcg/edit"

# Kolon Düzenleri
KOLONLAR = [
    "Şirket ID", "Şirket Markası", "Ülke", "Yetkili Adı Soyadı", "Şirket Adı", 
    "Web Sitesi", "Telefon", "E-posta", "Müşteri Türü", "Süreç Durumu", "Not Geçmişi"
]
GOREV_KOLONLARI = ["ID", "Gövde", "Tamamlandi", "TamamlanmaTarihi"]

# Canlı Veri Çekme Fonksiyonları
def veri_yukle_crm():
    try:
        sh = gc.open_by_url(SHEET_CRM_URL).sheet1
        data = sh.get_all_records()
        if not data:
            return pd.DataFrame(columns=KOLONLAR)
        return pd.DataFrame(data).astype(str).replace("nan", "")
    except Exception:
        return pd.DataFrame(columns=KOLONLAR)

def veri_yukle_gorev():
    try:
        sh = gc.open_by_url(SHEET_GOREV_URL).sheet1
        data = sh.get_all_records()
        if not data:
            return pd.DataFrame(columns=GOREV_KOLONLARI)
        df = pd.DataFrame(data)
        df["Tamamlandi"] = df["Tamamlandi"].apply(lambda x: str(x).upper() == "TRUE" or x is True)
        df["ID"] = pd.to_numeric(df["ID"], errors='coerce').fillna(0).astype(int)
        return df
    except Exception:
        return pd.DataFrame(columns=GOREV_KOLONLARI)

st.set_page_config(page_title="Buyersmom CRM", page_icon="💼", layout="wide")

st.markdown("""
    <style>
    html, body, [data-testid="stWidgetLabel"], p, label, .stSelectbox, .stMultiSelect { font-size: 16px !important; }
    div.stDataFrame div[data-testid="stTable"] td, div.stDataFrame div[data-testid="stTable"] th { font-size: 15px !important; }
    [data-testid="stMetricLabel"] { font-size: 18px !important; font-weight: 500 !important; }
    [data-testid="stMetricValue"] { font-size: 42px !important; }
    .todo-konteyner { max-height: 450px; overflow-y: auto; padding: 15px; border: 1px solid rgba(128, 128, 128, 0.2); border-radius: 8px; }
    </style>
    """, unsafe_allow_html=True)

if "giris_yapildi" not in st.session_state:
    st.session_state["giris_yapildi"] = False

if not st.session_state["giris_yapildi"]:
    c_logo1, c_logo2, c_logo3 = st.columns([2, 1, 2])
    with c_logo2: st.image(LOGO_URL, use_container_width=True)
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
            else: st.error("Hatalı kullanıcı adı veya şifre!")
    st.write("---")
    st.caption("Developed by Kürşad Konat")
    st.stop()

df_crm = veri_yukle_crm()
df_gorev = veri_yukle_gorev()

ULKELER = ["Türkiye", "ABD", "Almanya", "İngiltere", "Fransa", "İtalya", "Hollanda", "BAE", "Katar", "Suudi Arabistan", "Azerbaycan", "Rusya", "Çin", "Diğer"]
surec_secenekleri = ["Mail atıldı", "Teklif Verildi", "Katalog Gönderildi", "Ödeme Yapması Bekleniyor", "Bizden cevap bekliyor"]

def yeni_sirket_id_goster():
    simdi = datetime.now()
    yil_ay_prefix = simdi.strftime("%Y%m")
    if df_crm.empty or "Şirket ID" not in df_crm.columns: return f"{yil_ay_prefix}001"
    aylik_id_listesi = df_crm[df_crm["Şirket ID"].str.startswith(yil_ay_prefix)]["Şirket ID"]
    if aylik_id_listesi.empty: return f"{yil_ay_prefix}001"
    en_yuksek_id = aylik_id_listesi.astype(int).max()
    return str(en_yuksek_id + 1)

st.sidebar.image(LOGO_URL, use_container_width=True)
st.sidebar.write("---")
st.sidebar.header("➕ Yeni Müşteri Ekle")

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
        sh_crm = gc.open_by_url(SHEET_CRM_URL).sheet1
        sh_crm.append_row([o_anki_id, secilen_marka, secilen_ulke, yeni_yetkili, yeni_sirket, yeni_web, yeni_tel, yeni_eposta, yeni_tur, urec_str, not_gecmisi_str])
        st.sidebar.success(f"{yeni_sirket} Kaydedildi!")
        time.sleep(1)
        st.rerun()
    else: st.sidebar.error("Lütfen Yetkili ve Şirket Adını doldurun.")

st.sidebar.write("---")
if st.sidebar.button("🚪 Güvenli Çıkış", use_container_width=True):
    st.session_state["giris_yapildi"] = False
    st.rerun()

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
with m3: st.metric(label="📖 Toplam Katalog Gönderilen", value=sayac["Katalog Gönderilen"])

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
        sirket_secenekleri_listesi = [f"{row['Şirket ID']} - {row['Şirket Adı']}" for _, row in df_crm.iterrows() if str(row['Şirket ID']).strip() != ""]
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
                    sh_crm = gc.open_by_url(SHEET_CRM_URL).sheet1
                    hücre = sh_crm.find(secilen_id)
                    guncel_surec_str = ", ".join(yeni_guncel_surecler) if yeni_guncel_surecler else "Belirtilmedi"
                    eski_notlar = str(sirket_verisi["Not Geçmişi"]) if pd.notna(sirket_verisi["Not Geçmişi"]) else ""
                    tüm_notlar = eski_notlar
                    if eklenecek_not.strip():
                        tüm_notlar = f"[{datetime.now().strftime('%d.%m.%Y %H:%M')}] {eklenecek_not.strip()} \n| {eski_notlar}" if eski_notlar else f"[{datetime.now().strftime('%d.%m.%Y %H:%M')}] {eklenecek_not.strip()}"
                    
                    sh_crm.update_cell(hücre.row, 9, yeni_guncel_tur)
                    sh_crm.update_cell(hücre.row, 10, guncel_surec_str)
                    sh_crm.update_cell(hücre.row, 11, tüm_notlar)
                    st.success("Google Sheets güncellendi!")
                    time.sleep(1)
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
                        sh_crm = gc.open_by_url(SHEET_CRM_URL).sheet1
                        hücre = sh_crm.find(secilen_id)
                        sh_crm.delete_rows(hücre.row)
                        st.success("Başarı İle Silindi")
                        time.sleep(1)
                        st.rerun()

with sekme2:
    st.subheader("📊 Süreç Aşamalarına Göre Şirket Dağılımı")
    if toplam_sirket_sayisi > 0:
        st.bar_chart(data=pd.DataFrame(list(sayac.items()), columns=["Süreç", "Şirket Sayısı"]), x="Süreç", y="Şirket Sayısı")
    else: st.info("Grafik için kayıtlı şirket olmalıdır.")

with sekme3:
    st.subheader("📝 Yapılacak İşler Listesi")
    c_g1, c_g2 = st.columns([4, 1])
    with c_g1: yeni_gorev_metni = st.text_input("Yapılacak yeni bir iş/görev yazın:", placeholder="Örn: X şirketi aranacak...")
    with c_g2:
        st.write("<br>", unsafe_allow_html=True)
        if st.button("➕ Görevi Ekle", use_container_width=True) and yeni_gorev_metni.strip():
            yeni_id = int(df_gorev["ID"].max() + 1) if not df_gorev.empty else 1
            sh_gorev = gc.open_by_url(SHEET_GOREV_URL).sheet1
            sh_gorev.append_row([yeni_id, yeni_gorev_metni.strip(), "FALSE", ""])
            st.rerun()

    st.write("---")
    filtre_durumu = st.radio("Görevleri Filtrele:", ["Hepsi", "Tamamlanmayanlar", "Tamamlananlar"], horizontal=True)
    if filtre_durumu == "Tamamlanmayanlar": gosterilecek_gorevler = df_gorev[df_gorev["Tamamlandi"] == False]
    elif filtre_durumu == "Tamamlananlar": gosterilecek_gorevler = df_gorev[df_gorev["Tamamlandi"] == True]
    else: gosterilecek_gorevler = df_gorev

    if gosterilecek_gorevler.empty: st.info("Görev bulunmuyor.")
    else:
        st.markdown('<div class="todo-konteyner">', unsafe_allow_html=True)
        for idx, row in gosterilecek_gorevler.iterrows():
            g_id = int(row["ID"])
            g_metin = row["Gövde"]
            g_durum = bool(row["Tamamlandi"])
            g_tarih = str(row["TamamlanmaTarihi"])
            etiket = g_metin
            if g_durum and g_tarih: etiket += f"  🟢 *(Yapıldı: {g_tarih})*"
            
            col_task, col_del = st.columns([4, 1.5])
            with col_task:
                onay = st.checkbox(etiket, value=g_durum, key=f"chk_{g_id}")
                if onay != g_durum:
                    sh_gorev = gc.open_by_url(SHEET_GOREV_URL).sheet1
                    hücre = sh_gorev.find(str(g_id))
                    sh_gorev.update_cell(hücre.row, 3, "TRUE" if onay else "FALSE")
                    sh_gorev.update_cell(hücre.row, 4, datetime.now().strftime("%d.%m.%Y %H:%M") if onay else "")
                    st.rerun()
            with col_del:
                with st.popover("🗑️ Sil", use_container_width=True):
                    if st.button("Evet, Sil", key=f"btn_del_real_{g_id}", use_container_width=True):
                        sh_gorev = gc.open_by_url(SHEET_GOREV_URL).sheet1
                        hücre = sh_gorev.find(str(g_id))
                        sh_gorev.delete_rows(hücre.row)
                        st.success("Silindi")
                        time.sleep(0.5)
                        st.rerun()
            st.write("<hr style='margin: 4px 0px; rgba(128, 128, 128, 0.2);'>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

st.write("---")
st.caption("Developed by Kürşad Konat")