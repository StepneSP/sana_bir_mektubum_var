# Sana Bir Mektubum Var

Streamlit tabanlı kişisel bir karşılama, video ve mesajlaşma sitesi.

## Yerel çalıştırma

1. Python 3.10+ kurulu olsun.
2. Terminalde proje klasörüne gir:
   `pip install -r requirements.txt`
3. `.streamlit/secrets.toml.example` dosyasını `.streamlit/secrets.toml` olarak kopyala.
4. Supabase projesi oluştur ve `supabase/schema.sql` içeriğini SQL Editor'de çalıştır.
5. `secrets.toml` içine Supabase URL ve public anon key bilgilerini ekle.
6. YouTube bağlantısını `https://www.youtube.com/embed/VIDEO_ID` biçiminde ekle.
7. Çalıştır:
   `streamlit run app.py`

## Güvenlik ve gizlilik

Bu ilk sürümde sohbet odası açık erişimlidir. RLS politikaları anonim okuma ve yazmaya izin verir.
Bu nedenle bağlantıya/proje istemci anahtarına erişebilen kişiler mesajları okuyabilir ve yazabilir.
Bu sürümü hassas veya özel bilgiler için kullanmayın. Daha kapalı bir sohbet istenirse kullanıcı
doğrulaması, oda davet anahtarı ve sunucu tarafı hız sınırı eklenmelidir.

Supabase anon/public key tarayıcıda kullanılmak üzere tasarlanmıştır; `service_role` anahtarını
asla Streamlit secrets içine koymayın veya tarayıcıya göndermeyin.
