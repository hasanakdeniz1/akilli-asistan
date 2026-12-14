
# Akıllı Asistan 🤖

Akıllı Asistan, OpenAI API kullanarak çalışan, Türkçe ve İngilizce soruları yanıtlayabilen açık kaynaklı bir yapay zekâ sohbet uygulamasıdır.

## Özellikler

- Türkçe ve İngilizce sohbet
- Yapay zekâ destekli yanıtlar
- Streamlit tabanlı kullanıcı arayüzü
- Açık kaynak MIT lisansı

## Gereksinimler

- Python 3.10 veya üzeri
- OpenAI API anahtarı

## Kurulum

Depoyu bilgisayarına indir:

```bash
git clone https://github.com/hasanakdeniz1/akilli-asistan.git
cd akilli-asistan
```

Gerekli paketleri yükle:

```bash
pip install -r requirements.txt
```

Proje ana dizininde `.env` isimli dosya oluştur ve içine şunu ekle:

```text
OPENAI_API_KEY=buraya_api_anahtarini_yaz
```

Uygulamayı başlat:

```bash
streamlit run app.py
```

## Güvenlik

API anahtarını asla GitHub'a yükleme veya başkalarıyla paylaşma.

## Lisans

MIT License
