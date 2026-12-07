# 07.12.2026: страница «Байки» (RU /bikes/, EN /en/bikes/) — электробайки VinFast от партнёра VINMOTO (t.me/VINMOTO).
# Цены и условия — как в их канале (пост 04.12.2026). Шапка/подвал/стили берутся из уже собранной главной.
import io, os, re, html

ORIGIN = 'https://vietavto.pro'
PHOTOS = ['lineup.jpg', 'red.jpg', 'blue.jpg', 'white.jpg', 'black.jpg', 'mint.jpg', 'beige.jpg', 'basket.jpg']
TG = 'https://t.me/portugalskiy_korablik'   # 07.12 владелец: писать по мото ему
CH = 'https://t.me/VINMOTO'

T = {
 'ru': {
  'path': '/bikes/', 'lang': 'ru', 'home': '/',
  'title': 'Аренда электробайков VinFast в Нячанге — без прав, с доставкой | ВьетАвто',
  'desc': 'Электробайки VinFast Evo 200 и Evo Lite в аренду в Нячанге: от 200 000 ₫ в день, без водительских прав, бесплатная доставка в отель, 2 шлема и дождевики в комплекте.',
  'h1': 'Аренда электробайков в Нячанге',
  'lead': 'VinFast Evo 200 и Evo Lite — тихие, экономичные, можно без водительских прав. Доставим к отелю, на виллу или на пляж.',
  'models_h': 'Модели',
  'models': [
   ('VinFast Evo 200', ['Скорость до 70 км/ч', 'Запас хода до 100–120 км', 'Мощный и комфортный — для города и поездок за город']),
   ('VinFast Evo Lite', ['Скорость до 50 км/ч', 'Запас хода: 1 батарея — до 50 км, 2 батареи — до 100 км', 'Подходит тем, у кого нет водительских прав', 'Батареи меняются на заряженные в пунктах VinFast по QR-коду — не нужна розетка в отеле']),
  ],
  'price_h': 'Цены (Evo 200 и Evo Lite)',
  'prices': [('1 день', '200 000 ₫'), ('1 неделя', '1 100 000 ₫'), ('2 недели', '1 800 000 ₫'), ('1 месяц', '2 800 000 ₫ — 20 замен батарей включены')],
  'inc_h': 'В комплекте бесплатно',
  'inc': ['2 шлема', '2 дождевика', 'Держатель для телефона', 'Зарядное устройство'],
  'cond_h': 'Условия',
  'cond': ['Копия или фото паспорта', 'Возвратный депозит $200', 'Оплата: донги, доллары, евро или криптовалюта', 'Доставка в отель Нячанга бесплатно при аренде от 2 дней', 'Доставка в Камрань — по договорённости'],
  'photos_h': 'Фото байков',
  'book_h': 'Забронировать байк',
  'book_p': 'Напишите в Telegram даты и адрес отеля — ответим и привезём байк.',
  'btn_tg': 'Написать в Telegram',
  'btn_ch': 'Канал VINMOTO',
  'cars': 'Нужна машина? Смотрите наш автопарк →',
  'crumb': 'Байки',
 },
 'en': {
  'path': '/en/bikes/', 'lang': 'en', 'home': '/en/',
  'title': 'VinFast E-Scooter Rental in Nha Trang — No Licence Needed, Hotel Delivery | VietAvto',
  'desc': 'Rent a VinFast Evo 200 or Evo Lite electric scooter in Nha Trang: from 200,000 ₫ a day, no driving licence needed for Evo Lite, free hotel delivery, 2 helmets and raincoats included.',
  'h1': 'Electric Scooter Rental in Nha Trang',
  'lead': 'VinFast Evo 200 and Evo Lite — quiet, cheap to run, no licence needed for the Lite. Delivered to your hotel, villa or the beach.',
  'models_h': 'Models',
  'models': [
   ('VinFast Evo 200', ['Top speed up to 70 km/h', 'Range up to 100–120 km', 'Powerful and comfortable — city and out-of-town trips']),
   ('VinFast Evo Lite', ['Top speed up to 50 km/h', 'Range: 1 battery up to 50 km, 2 batteries up to 100 km', 'A good choice if you have no driving licence', 'Swap batteries for charged ones at VinFast stations via QR code — no socket needed at the hotel']),
  ],
  'price_h': 'Prices (Evo 200 & Evo Lite)',
  'prices': [('1 day', '200,000 ₫'), ('1 week', '1,100,000 ₫'), ('2 weeks', '1,800,000 ₫'), ('1 month', '2,800,000 ₫ — 20 battery swaps included')],
  'inc_h': 'Included free',
  'inc': ['2 helmets', '2 raincoats', 'Phone holder', 'Charger'],
  'cond_h': 'Terms',
  'cond': ['Copy or photo of your passport', 'Refundable deposit $200', 'Pay in VND, USD, EUR or crypto', 'Free delivery to Nha Trang hotels for rentals of 2+ days', 'Delivery to Cam Ranh — by arrangement'],
  'photos_h': 'Photos',
  'book_h': 'Book a scooter',
  'book_p': 'Message us on Telegram with your dates and hotel — we will reply and bring the scooter.',
  'btn_tg': 'Message on Telegram',
  'btn_ch': 'VINMOTO channel',
  'cars': 'Need a car? See our fleet →',
  'crumb': 'Bikes',
 },
}

CSS = '''<style>
.bk-hero h1{font-size:clamp(34px,5vw,60px);max-width:18ch;}
.crumbs{font-size:14px;color:var(--muted);margin-bottom:18px;}
.crumbs a{color:var(--muted);text-decoration:none;}
.bk-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;}
.bk-card{background:rgba(22,23,26,.86);border:1px solid var(--line);border-radius:20px;padding:24px;}
.bk-card h2,.bk-card h3{margin:0 0 12px;font-weight:800;}
.bk-card ul{margin:0;padding-left:20px;color:#c3c5c9;}
.bk-card li{margin:6px 0;}
.bk-price{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);}
.bk-price:last-child{border-bottom:0;}
.bk-price b{color:var(--accent-2);text-align:right;}
.bk-photos{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;}
.bk-photos img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:16px;border:1px solid var(--line);}
.bk-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:14px;}
.bk-sec{margin-top:26px;}
.page-bg img{object-position:center 60%;}
@media (max-width:760px){ .page-bg img{object-fit:contain;object-position:center 120px;} }
.bk-hero-img{display:block;width:100%;max-width:760px;margin-top:22px;border-radius:20px;border:1px solid var(--line);}
.bk-poster{display:block;width:100%;max-width:640px;margin:0 auto;border-radius:20px;border:1px solid var(--line);}
</style>'''


def build_bikes(ROOT):
    esc = lambda s: html.escape(str(s), quote=True)
    for lang, d in T.items():
        home = io.open(os.path.join(ROOT, 'index.html' if lang == 'ru' else 'en/index.html'), encoding='utf-8').read()
        style = re.search(r'<style>.*?</style>', home, re.S).group(0)
        header = re.search(r'<header class="site-header">.*?</header>', home, re.S).group(0)
        header = re.sub(r'href="#', 'href="%s#' % d['home'], header)
        header = re.sub(r'<div class="lang"[^>]*>.*?</div>', '<div class="lang" onclick="this.classList.toggle(\'open\')">%s</div>' % ''.join(
            '<span>%s</span>' % l.upper() if l == lang else '<a href="%s" hreflang="%s">%s</a>' % (T[l]['path'], l, l.upper()) for l in ('ru', 'en')), header, flags=re.S)
        footer = re.search(r'<footer>.*?</footer>', home, re.S).group(0)
        url = ORIGIN + d['path']
        models = ''.join('<div class="bk-card"><h3>%s</h3><ul>%s</ul></div>' % (esc(n), ''.join('<li>%s</li>' % esc(x) for x in xs)) for n, xs in d['models'])
        prices = ''.join('<div class="bk-price"><span>%s</span><b>%s</b></div>' % (esc(a), esc(b)) for a, b in d['prices'])
        lst = lambda xs: '<ul>%s</ul>' % ''.join('<li>%s</li>' % esc(x) for x in xs)
        photos = ''.join('<img src="/images/bikes/%s" alt="VinFast Evo — %s" loading="lazy">' % (p, esc(d['h1'])) for p in PHOTOS)
        out = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(d['title'])}</title>
<meta name="description" content="{esc(d['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{ORIGIN}/bikes/">
<link rel="alternate" hreflang="en" href="{ORIGIN}/en/bikes/">
<meta property="og:title" content="{esc(d['title'])}">
<meta property="og:description" content="{esc(d['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ORIGIN}/images/bikes/lineup.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0E0F11">
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{style}
{CSS}
</head>
<body>
<div class="page-bg" aria-hidden="true"><img src="/images/bikes/lineup_wide.jpg" alt=""><div class="shade"></div></div>
{header}
<main>
<section class="hero bk-hero"><div class="wrap">
  <nav class="crumbs"><a href="{d['home']}">VietAvto</a> / {esc(d['crumb'])}</nav>
  <h1>{esc(d['h1'])}</h1>
  <p class="lede">{esc(d['lead'])}</p>
  <div class="bk-cta"><a class="btn btn-accent" href="{TG}" target="_blank" rel="noopener nofollow">{esc(d['btn_tg'])}</a></div>
</div></section>
<section class="block"><div class="wrap">
  <h2>{esc(d['models_h'])}</h2>
  <div class="bk-grid">{models}</div>
  <div class="bk-grid bk-sec">
    <div class="bk-card"><h3>{esc(d['price_h'])}</h3>{prices}</div>
    <div class="bk-card"><h3>{esc(d['inc_h'])}</h3>{lst(d['inc'])}<h3 class="bk-sec">{esc(d['cond_h'])}</h3>{lst(d['cond'])}</div>
  </div>
</div></section>
<section class="block"><div class="wrap">
  <a href="/images/bikes/poster.jpg" target="_blank"><img class="bk-poster" src="/images/bikes/poster.jpg" alt="VIN moto — {esc(d['price_h'])}" loading="lazy"></a>
</div></section>
<section class="block"><div class="wrap">
  <h2>{esc(d['photos_h'])}</h2>
  <div class="bk-photos">{photos}</div>
</div></section>
<div class="wrap"><section class="contact" id="contact"><div>
  <h2>{esc(d['book_h'])}</h2><p>{esc(d['book_p'])}</p>
  <div class="contact-list"><a href="{TG}" target="_blank" rel="noopener nofollow">Telegram: @portugalskiy_korablik</a>
  <a href="{CH}" target="_blank" rel="noopener nofollow">{esc(d['btn_ch'])}: t.me/VINMOTO</a></div>
</div><div class="contact-actions">
  <a class="btn btn-accent" href="{TG}" target="_blank" rel="noopener nofollow">{esc(d['btn_tg'])}</a>
  <a class="btn" href="{d['home']}#fleet">{esc(d['cars'])}</a>
</div></section></div>
</main>
{footer}
</body>
</html>
'''
        path = os.path.join(ROOT, d['path'].strip('/'), 'index.html')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, 'w', encoding='utf-8', newline='\n').write(out)
        print('built', path)
