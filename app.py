import html
import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Sana Bir Mektubum Var",
    page_icon="✉️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:wght@400;500;600&display=swap');

:root {
  --bg: #111013;
  --panel: #1a171c;
  --panel-2: #211b22;
  --text: #f1e9e5;
  --muted: #b6a8ad;
  --accent: #a85b70;
  --accent-light: #d49aaa;
  --line: rgba(225, 195, 204, .15);
}
.stApp {
  background:
    radial-gradient(ellipse at 50% 0%, rgba(111, 43, 66, .20), transparent 45%),
    var(--bg);
  color: var(--text);
  font-family: 'DM Sans', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
footer {visibility: hidden;}
.block-container {max-width: 820px; padding-top: 3rem; padding-bottom: 4rem;}
h1, h2, h3, .serif {font-family: 'Playfair Display', serif !important;}
.eyebrow {
  color: var(--accent-light); text-transform: uppercase; letter-spacing: .22em;
  font-size: .72rem; text-align: center; margin-bottom: 1.1rem;
}
.hero-title {
  font-family: 'Playfair Display', serif; font-size: clamp(2.3rem, 7vw, 4rem);
  line-height: 1.12; text-align: center; color: #f4e9e8; font-weight: 400;
  margin: 0 0 1rem 0;
}
.hero-subtitle {
  color: var(--muted); text-align: center; line-height: 1.9;
  max-width: 590px; margin: 0 auto;
}
.letter-card {
  background: linear-gradient(145deg, rgba(39,31,39,.96), rgba(25,22,27,.98));
  border: 1px solid var(--line); border-radius: 22px;
  padding: clamp(1.5rem, 5vw, 3rem); box-shadow: 0 24px 80px rgba(0,0,0,.25);
}
.letter-text {
  font-family: 'Playfair Display', serif; color: #e9dcdd;
  font-size: 1.22rem; line-height: 2; white-space: normal;
}
.small-note {color: var(--muted); font-size: .86rem; line-height: 1.7;}
div.stButton > button {
  border: 1px solid rgba(212,154,170,.55); border-radius: 999px;
  background: linear-gradient(135deg, #8e455c, #6e3549);
  color: #fff4f3; padding: .72rem 2rem; min-height: 3rem;
  font-family: 'DM Sans', sans-serif; transition: .2s ease;
}
div.stButton > button:hover {
  border-color: #e2adbb; background: #9c5269; color: white;
  transform: translateY(-1px);
}
div[data-testid="stTextInput"] input {
  background: #211b22; color: #f1e9e5; border: 1px solid var(--line);
  border-radius: 12px;
}
hr {border-color: var(--line);}
[data-testid="stMarkdownContainer"] p {line-height: 1.8;}
.video-frame {
  background: #080708; border: 1px solid var(--line); border-radius: 18px;
  padding: 10px; overflow: hidden;
}
.footer-note {text-align:center; color:#8f8188; font-size:.78rem; margin-top:2.5rem;}
</style>
""", unsafe_allow_html=True)

# ---------- Session state ----------
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "nickname" not in st.session_state:
    st.session_state.nickname = ""

def go(page):
    st.session_state.page = page
    st.rerun()

def top_mark():
    st.markdown('<div class="eyebrow">küçük bir not</div>', unsafe_allow_html=True)

# ---------- Welcome ----------
if st.session_state.page == "welcome":
    top_mark()
    st.markdown('<div class="hero-title">Sana bir mektubum var.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="hero-subtitle">Bunu yüz yüze söyleyemediğim için, içimden geçenleri '
        'biraz farklı bir yolla anlatmak istedim.</p>',
        unsafe_allow_html=True
    )
    st.write("")
    st.write("")
    st.markdown("""
    <div class="letter-card">
      <div class="letter-text">
        Engelimi kaldırmayacağını biliyorum. O yüzden bu sürede konuşabilmek için
        böyle bir şey yapmak istedim. Umarım buradan da engelleyemiyor olmak seni
        üzmez. Ama öncelikle uzun ve sıkıcı bir mesaj var, dinlemen gereken...
      </div>
      <p class="small-note" style="margin-top:1.5rem">
        Hazır olduğunda devam edebilirsin. Acele etmen gerekmiyor.
      </p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    left, center, right = st.columns([1, 1.2, 1])
    with center:
        if st.button("Geç  →", use_container_width=True):
            go("video")

# ---------- Video ----------
elif st.session_state.page == "video":
    top_mark()
    st.markdown('<div class="hero-title">Önce beni dinle.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="hero-subtitle">Söylemek istediklerimi kendi sesimle anlatmak istedim.</p>',
        unsafe_allow_html=True
    )
    st.write("")
    video_url = st.secrets.get("VIDEO_EMBED_URL", "")
    if video_url:
        safe_url = html.escape(video_url, quote=True)
        st.markdown(
            f'<div class="video-frame"><div style="position:relative;padding-bottom:56.25%;height:0;'
            f'overflow:hidden;border-radius:12px"><iframe src="{safe_url}" '
            'title="Sana bir mesajım var" style="position:absolute;inset:0;width:100%;height:100%;'
            'border:0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; '
            'picture-in-picture; web-share" allowfullscreen></iframe></div></div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown("""
        <div class="letter-card" style="text-align:center">
          <div style="font-size:2rem">▶</div>
          <p class="serif" style="font-size:1.25rem;color:#eadbdd">Video bağlantısı henüz eklenmedi.</p>
          <p class="small-note">YouTube video yerleştirme bağlantısını daha sonra secrets.toml dosyasına ekleyeceğiz.</p>
        </div>
        """, unsafe_allow_html=True)
    st.write("")
    st.markdown(
        '<p class="hero-subtitle">Konuşmak istersen, burada birbirimizi dinleyebileceğimiz '
        'küçük bir alan bıraktım.</p>',
        unsafe_allow_html=True
    )
    st.write("")
    left, center, right = st.columns([.35, 2.3, .35])
    with center:
        if st.button("Engelimi kaldırmayacaksan, buraya tıklar mısın?  →", use_container_width=True):
            go("chat")

# ---------- Chat ----------
elif st.session_state.page == "chat":
    top_mark()
    st.markdown('<div class="hero-title">Birbirimizi dinleyelim.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="hero-subtitle">Buraya yazılanlar, ikimiz için ayrılmış bu sohbet alanında '
        'görünecek.</p>',
        unsafe_allow_html=True
    )
    st.write("")
    if not st.session_state.nickname:
        st.markdown('<div class="letter-card"><p class="serif" style="font-size:1.2rem">Bu mektupta sana nasıl hitap edeyim?</p></div>', unsafe_allow_html=True)
        nickname = st.text_input("Takma adın", placeholder="Örneğin: papatyam", max_chars=24)
        if st.button("Devam et", use_container_width=True):
            cleaned = nickname.strip()
            if cleaned:
                st.session_state.nickname = cleaned
                st.rerun()
            else:
                st.warning("Devam etmek için bir takma ad yaz.")
    else:
        st.caption(f"Sohbete **{st.session_state.nickname}** olarak katılıyorsun.")
        supabase_url = st.secrets.get("SUPABASE_URL", "")
        supabase_key = st.secrets.get("SUPABASE_ANON_KEY", "")
        room_id = st.secrets.get("ROOM_ID", "ilk-mektup")
        if not supabase_url or not supabase_key:
            st.error("Supabase ayarları henüz eklenmedi. Kurulum tamamlandığında sohbet burada açılacak.")
            st.code('SUPABASE_URL = "https://....supabase.co"\nSUPABASE_ANON_KEY = "...public anon key..."\nROOM_ID = "ilk-mektup"')
        else:
            # The chat UI and Supabase Realtime subscription run in the browser iframe.
            chat_html = f"""
            <!doctype html><html><head><meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <style>
              *{{box-sizing:border-box}}
              body{{margin:0;background:transparent;color:#f1e9e5;font-family:Arial,sans-serif}}
              .wrap{{background:linear-gradient(145deg,#211b22,#18151a);border:1px solid rgba(225,195,204,.15);
                border-radius:18px;padding:16px;}}
              .status{{font-size:12px;color:#c69aaa;margin:0 0 12px 3px}}
              #messages{{height:390px;overflow-y:auto;padding:8px 3px;display:flex;flex-direction:column;gap:12px}}
              .msg{{max-width:86%;padding:12px 15px;border-radius:15px;line-height:1.55;word-break:break-word}}
              .mine{{align-self:flex-end;background:#713c50;color:#fff1f2;border-bottom-right-radius:4px}}
              .theirs{{align-self:flex-start;background:#302832;color:#f0e4e6;border-bottom-left-radius:4px}}
              .who{{font-size:11px;opacity:.72;margin-bottom:4px}}
              .time{{font-size:10px;opacity:.58;margin-top:5px;text-align:right}}
              .empty{{color:#a99aa2;text-align:center;font-family:Georgia,serif;margin:auto;line-height:1.8}}
              .compose{{display:flex;gap:8px;margin-top:12px}}
              input{{flex:1;min-width:0;background:#120f13;color:#f5e9eb;border:1px solid #59414c;
                border-radius:12px;padding:13px;font-size:14px;outline:none}}
              button{{background:#914c64;color:white;border:0;border-radius:12px;padding:0 18px;font-weight:600;cursor:pointer}}
              button:disabled{{opacity:.5;cursor:wait}}
              .hint{{font-size:11px;color:#998b92;margin:9px 2px 0;line-height:1.5}}
            </style></head><body>
            <div class="wrap">
              <div class="status" id="status">Sohbet bağlantısı kuruluyor…</div>
              <div id="messages"><div class="empty">Burada henüz bir mektup yok.<br>İlk satırı yazmak istersen, buradayım.</div></div>
              <form class="compose" id="form">
                <input id="message" maxlength="1500" autocomplete="off" placeholder="İçinden geçenleri yaz…">
                <button id="send" type="submit">Gönder</button>
              </form>
              <div class="hint">Bu sohbet bağlantıya sahip kişiler tarafından görüntülenebilir. Lütfen özel veya hassas bilgilerini burada paylaşma.</div>
            </div>
            <script type="module">
              import {{ createClient }} from 'https://esm.sh/@supabase/supabase-js@2';
              const supabase = createClient({json.dumps(supabase_url)}, {json.dumps(supabase_key)});
              const roomId = {json.dumps(room_id)};
              const nickname = {json.dumps(st.session_state.nickname)};
              const box = document.getElementById('messages');
              const status = document.getElementById('status');
              const form = document.getElementById('form');
              const input = document.getElementById('message');
              const send = document.getElementById('send');
              const seen = new Set();

              function renderMessage(m) {{
                if (seen.has(m.id)) return;
                seen.add(m.id);
                const empty = box.querySelector('.empty'); if (empty) empty.remove();
                const outer = document.createElement('div');
                outer.className = 'msg ' + (m.sender === nickname ? 'mine' : 'theirs');
                const who = document.createElement('div'); who.className = 'who';
                who.textContent = m.sender;
                const body = document.createElement('div'); body.textContent = m.message;
                const time = document.createElement('div'); time.className = 'time';
                time.textContent = new Date(m.created_at).toLocaleString('tr-TR', {{hour:'2-digit', minute:'2-digit', day:'2-digit', month:'short'}});
                outer.append(who, body, time); box.appendChild(outer); box.scrollTop = box.scrollHeight;
              }}

              async function loadMessages() {{
                const {{ data, error }} = await supabase.from('messages').select('id,sender,message,created_at')
                  .eq('room_id', roomId).order('created_at', {{ascending:true}}).limit(200);
                if (error) {{ status.textContent = 'Mesajlar yüklenemedi. Veritabanı ayarlarını kontrol edin.'; return; }}
                box.innerHTML = '';
                seen.clear();
                if (!data.length) box.innerHTML = '<div class="empty">Burada henüz bir mektup yok.<br>İlk satırı yazmak istersen, buradayım.</div>';
                data.forEach(renderMessage);
              }}

              await loadMessages();
              const channel = supabase.channel('room-' + roomId)
                .on('postgres_changes', {{event:'INSERT', schema:'public', table:'messages', filter:'room_id=eq.' + roomId}},
                  payload => renderMessage(payload.new))
                .subscribe((state) => {{
                  status.textContent = state === 'SUBSCRIBED' ? '● Bağlantı kuruldu · şimdi birbirinizi dinleyebilirsiniz' : 'Sohbete bağlanılıyor…';
                }});

              form.addEventListener('submit', async (e) => {{
                e.preventDefault();
                const message = input.value.trim();
                if (!message || message.length > 1500) return;
                send.disabled = true;
                const {{ error }} = await supabase.from('messages').insert({{
                  room_id: roomId, sender: nickname, message
                }});
                if (error) status.textContent = 'Mesaj gönderilemedi. Biraz sonra tekrar dene.';
                else input.value = '';
                send.disabled = false;
              }});
            </script></body></html>
            """
            components.html(chat_html, height=560, scrolling=False)
        if st.button("Takma adımı değiştir", type="secondary"):
            st.session_state.nickname = ""
            st.rerun()

st.markdown('<div class="footer-note">Bir şeyleri düzeltmek bazen önce birbirimizi dinlemekle başlar.</div>', unsafe_allow_html=True)
