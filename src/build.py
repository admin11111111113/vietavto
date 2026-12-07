# Builds / (RU), /en/ (EN) and /vi/ (VI) from src/template.html + cars.json.  Run: python src/build.py
import io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vi as VI

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: io.open(os.path.join(ROOT, p), encoding='utf-8').read()

LOGO = ('<svg viewBox="0 0 32 32" fill="none" stroke="#E8622C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M4 21v-4l3-6.5A2 2 0 0 1 8.8 9.4h14.4a2 2 0 0 1 1.8 1.1L28 17v4a1 1 0 0 1-1 1h-2M7 22H5a1 1 0 0 1-1-1M4 17h24M11 22h10"/>'
        '<circle cx="9" cy="22" r="2.2"/><circle cx="23" cy="22" r="2.2"/></svg>')

S = {
 'about_p4': ('Где снять автомобиль в Нячанге? Авто в аренду можно взять у агрегаторов, в прокатных конторах у пляжа или напрямую у владельца парка. ВьетАвто (VietAvto) — это прямая аренда автомобиля в Нячанге: без комиссии посредника, с реальными фото каждой машины и ответом в WhatsApp или Telegram. Машину напрокат передаём в отеле или в аэропорту Камрань.', 'Where to rent a car in Nha Trang? You can book through aggregators, walk into a rental shop near the beach, or rent directly from a fleet owner. VietAvto is a direct car hire in Nha Trang: no middleman commission, real photos of every car and replies on WhatsApp or Telegram. We deliver your rental car to your hotel or Cam Ranh airport.'),
 'q9': ('Где снять автомобиль в аренду в Нячанге?', 'Where can I rent a car in Nha Trang?'),
 'a9': ('Прямо здесь: выберите машину и даты в форме вверху — это аренда напрямую у владельца, без посредников. Передадим авто в отеле, по адресу в Нячанге или в аэропорту Камрань.', 'Right here: pick a car and dates in the form above — you rent directly from the owner, no middlemen. We hand over the car at your hotel, an address in Nha Trang or Cam Ranh airport.'),
 'q10': ('Можно взять авто в аренду без депозита?', 'Can I rent a car without a deposit?'),
 'a10': ('Депозит обязателен: $200 для поездок по провинции Кхань Хоа и $400 по всему Вьетнаму. Он возвращается, если на машине нет повреждений и нет штрафов.', 'A deposit is required: $200 for trips within Khanh Hoa province and $400 across Vietnam. It is refunded if the car has no damage and there are no fines.'),
 'title': ('Аренда авто в Нячанге 2026 — без водителя от 700 000 ₫/сутки | ВьетАвто (VietAvto)', 'Cheap Car Rental in Nha Trang — Self-Drive from 700,000 ₫/day | VietAvto'),
 'meta_desc': ('Аренда авто в Нячанге недорого и без водителя: VinFast, Toyota, Mitsubishi, Hyundai, Kia. От 700 000 ₫ в сутки, скидка на месяц, депозит от $200, доставка в отель или аэропорт Камрань. Заявка онлайн, ответ в WhatsApp и Telegram.', 'Cheap self-drive car rental in Nha Trang: VinFast, Toyota, Mitsubishi, Hyundai, Kia. From 700,000 ₫ per day, monthly discounts, deposit from $200, delivery to your hotel or Cam Ranh airport. Book online, reply on WhatsApp or Telegram.'),
 'meta_kw': ('аренда авто Нячанг, аренда машины Нячанг, прокат авто Нячанг, аренда авто Нячанг недорого, прокат машин Нячанг дешево, аренда авто Нячанг цены, аренда авто без водителя Нячанг, аренда авто посуточно Нячанг, аренда авто на месяц Нячанг, долгосрочная аренда авто Вьетнам, аренда авто аэропорт Камрань, аренда машины Камрань, аренда авто Вьетнам, прокат машин Вьетнам, аренда авто Кхань Хоа, аренда электромобиля VinFast Нячанг, аренда минивэна Нячанг, аренда 7-местного авто Нячанг, аренда авто для поездки в Далат, взять машину напрокат Нячанг, авто в аренду Нячанг, автомобиль в аренду Нячанг, где снять автомобиль в Нячанге, снять машину в Нячанге, взять авто в аренду Нячанг, арендовать машину в Нячанге, машина напрокат Нячанг, прокат автомобилей Нячанг, аренда автомобиля Нячанг, авто напрокат Вьетнам',
             'car rental Nha Trang, cheap car rental Nha Trang, rent a car Nha Trang, self-drive car hire Nha Trang, Nha Trang car hire prices, car rental Nha Trang without driver, Cam Ranh airport car rental, CXR airport car hire, monthly car rental Nha Trang, long-term car rental Vietnam, rent a car in Vietnam, Vietnam self-drive car rental, VinFast rental Nha Trang, electric car rental Nha Trang, 7-seater rental Nha Trang, minivan rental Nha Trang, SUV rental Nha Trang, car rental Nha Trang to Da Lat, Khanh Hoa car rental, car for rent Nha Trang, rent car Nha Trang, where to rent a car in Nha Trang, Nha Trang car hire, hire a car Nha Trang, rental cars Nha Trang, auto rental Nha Trang, car rental in Vietnam Nha Trang, rent a vehicle Nha Trang'),
 'about_p3': ('Ищете, где арендовать авто в Нячанге дешево? Самые доступные варианты — электромобиль VinFast VF3 за 700 000 ₫ в сутки и седан Kia Soluto за 900 000 ₫. При аренде на месяц и дольше действует отдельная, более выгодная ставка. Для семьи и компании подойдут 7-местные Toyota Rush, Veloz и Mitsubishi Xpander, а самый просторный — минивэн Kia Carnival на 7 мест.', 'Looking for cheap car hire in Nha Trang? The most affordable options are the VinFast VF3 electric car at 700,000 ₫ a day and the Kia Soluto sedan at 900,000 ₫. Rentals of a month or longer get a separate, better rate. Families and groups can take a 7-seat Toyota Rush, Veloz or Mitsubishi Xpander, and the roomiest option is the 7-seat Kia Carnival minivan.'),
 'q7': ('Сколько стоит аренда авто в Нячанге?', 'How much does it cost to rent a car in Nha Trang?'),
 'a7': ('От 700 000 ₫ в сутки за VinFast VF3 до 2 100 000 ₫ за Kia Carnival. Седаны — от 900 000 ₫, 7-местные авто — от 1 000 000 ₫. Цены указаны в карточках машин выше.', 'From 700,000 ₫ a day for the VinFast VF3 to 2,100,000 ₫ for the Kia Carnival. Sedans start at 900,000 ₫ and 7-seaters at 1,000,000 ₫. Prices are shown on each car above.'),
 'q8': ('Можно арендовать машину на месяц дешевле?', 'Is a monthly rental cheaper?'),
 'a8': ('Да. При аренде на месяц и дольше цена за сутки заметно ниже посуточной — пришлите даты и машину через форму или в WhatsApp/Telegram, и мы назовём ставку.', 'Yes. For a month or longer the daily price is noticeably lower — send us your dates and the car via the form or WhatsApp/Telegram and we will quote the rate.'),
 'og_locale': ('ru_RU', 'en_US'),
 'about_h': ('Аренда авто в Нячанге', 'Car rental in Nha Trang'),
 'about_p1': ('Аренда машины в Нячанге — удобный способ увидеть побережье Кхань Хоа в своём темпе: пляжи и острова, водопады, горная дорога на Далат. VietAvto сдаёт автомобили без водителя из собственного парка — от электромобилей VinFast VF3 и VF5 до 7-местных Toyota Veloz, Mitsubishi Xpander и минивэна Kia Carnival.', 'Renting a car in Nha Trang is the easiest way to see the Khanh Hoa coast at your own pace: beaches and islands, waterfalls and the mountain road to Da Lat. VietAvto rents self-drive cars from its own fleet — from VinFast VF3 and VF5 electric cars to 7-seat Toyota Veloz, Mitsubishi Xpander and the Kia Carnival minivan.'),
 'about_p2': ('Цены на прокат авто в Нячанге — от 700 000 ₫ в сутки, депозит $200 по провинции и $400 для поездок по всему Вьетнаму. Машину передаём в отеле, по адресу в Нячанге или в аэропорту Камрань (CXR). Для аренды нужны паспорт, международное и национальное водительское удостоверение.', 'Car hire prices in Nha Trang start at 700,000 ₫ per day, with a $200 deposit within the province and $400 for trips across Vietnam. We hand over the car at your hotel, an address in Nha Trang or Cam Ranh airport (CXR). You need a passport, an International Driving Permit and your national licence.'),
 'nav_fleet': ('Автопарк', 'Fleet'), 'nav_terms': ('Условия', 'Terms'), 'nav_faq': ('Вопросы', 'FAQ'), 'nav_contact': ('Контакты', 'Contacts'),
 'nav_book': ('Забронировать', 'Book now'),
 'nav_bikes': ('Байки', 'Bikes'),
 'bikes_href': ('/bikes/', '/en/bikes/'),
 'bikes_banner': ('Нужен байк? Электробайки VinFast в аренду — от 200 000 ₫ в день, можно без прав', 'Need a scooter? VinFast e-bikes for rent — from 200,000 ₫ a day, no licence needed'),
 'bikes_more': ('Смотреть байки и цены', 'See bikes & prices'),
 'pill': ('Свой автопарк в Нячанге', 'Our own fleet in Nha Trang'),
 'h1': ('Аренда авто в Нячанге', 'Car rental in Nha Trang'),
 'lede': ('Реальные машины из нашего парка — от городского электромобиля VinFast до 7-местного минивэна. Без посредников, с понятным депозитом и возвратом «бак в бак».',
          'Real cars from our own fleet — from a compact VinFast EV to a 7-seat minivan. No middlemen, a clear deposit and a same-fuel-level return.'),
 'perk1': ('10+ машин<br>в наличии', '10+ cars<br>available'),
 'perk2': ('Без<br>посредников', 'No<br>middlemen'),
 'perk3': ('Ответ в WhatsApp<br>или Telegram', 'Reply on WhatsApp<br>or Telegram'),
 'f_car': ('Машина', 'Car'), 'f_car_any': ('Любая — подберите мне', 'Any — help me choose'),
 'f_from': ('Дата получения', 'Pick-up date'), 'f_to': ('Дата возврата', 'Return date'),
 'b_send': ('Оставить заявку', 'Send request'),
 'f_contact': ('Ваш WhatsApp или Telegram', 'Your WhatsApp or Telegram'),
 'f_contact_ph': ('+84 912 345 678 или @username', '+84 912 345 678 or @username'),
 'f_name': ('Ваше имя', 'Your name'), 'f_name_ph': ('Как к вам обращаться', 'What should we call you'),
 'f_place': ('Где забрать (необязательно)', 'Pick-up location (optional)'),
 'f_place_ph': ('Отель, адрес или аэропорт Камрань', 'Hotel, address or Cam Ranh airport'),
 'or_chat': ('или напишите нам:', 'or message us:'),
 'book_hint': ('«Оставить заявку» — мы сами напишем вам. WhatsApp и Telegram открывают чат с нами, текст заявки подставится сам.',
               '“Send request” — we will message you. WhatsApp and Telegram open a chat with us with your request filled in.'),
 'fleet_h': ('Автопарк', 'Our fleet'),
 'fleet_p': ('Цены — за сутки аренды без водителя. На месяц и дольше — отдельная ставка, уточняйте при бронировании.',
             'Prices are per day, self-drive. Monthly and longer rentals get a separate rate — ask when booking.'),
 'per_day': ('/ сутки', '/ day'),
 'ft1_h': ('Реальные машины', 'Real cars'), 'ft1_p': ('На фото — автомобили из нашего парка, а не картинки из интернета.', 'The photos show cars from our own fleet, not stock images.'),
 'ft2_h': ('Прозрачные условия', 'Clear terms'), 'ft2_p': ('Депозит, пробег и топливо — всё расписано ниже, без мелкого шрифта.', 'Deposit, mileage and fuel are all spelled out below — no fine print.'),
 'ft3_h': ('Доставка в любое место', 'Delivery anywhere'), 'ft3_p': ('При необходимости привезём машину куда нужно — в отель, по адресу или в аэропорт. Детское кресло — тоже.', 'If needed, we bring the car wherever you are — hotel, address or airport. A child seat too.'),
 'ft4_h': ('Связь напрямую', 'Direct contact'), 'ft4_p': ('Пишете владельцу в WhatsApp или Telegram — без колл-центров.', 'You message the owner on WhatsApp or Telegram — no call centres.'),
 'terms_h': ('Условия аренды', 'Rental terms'),
 'ctr_k': ('Договор аренды', 'Rental agreement'),
 'ctr_v': ('Посмотрите договор заранее: депозит, пробег, сроки и акт приёма-передачи. Распечатайте или подпишем при передаче машины.', 'Read the agreement in advance: deposit, mileage, times and the handover report. Print it, or we sign it when handing over the car.'),
 'ctr_ruvi': ('Скачать договор RU + VI (PDF)', 'Download agreement RU + VI (PDF)'),
 'ctr_ruen': ('Скачать договор RU + EN (PDF)', 'Download agreement RU + EN (PDF)'),
 'road_k': ('Правила дороги', 'On the road'),
 'road_v': ('Соблюдайте ПДД<small>Паркуйтесь только там, где разрешено, не проезжайте на красный, не садитесь за руль выпившим. Скорость: на платных трассах 90–120 км/ч, в городе 40–60 км/ч — смотрите на знаки. По платным дорогам ездить можно: стоимость проезда по итогу вычитаем из депозита. Штрафы с камер приходят владельцу и удерживаются из депозита.</small>',
            'Follow the traffic rules<small>Park only where allowed, don’t run red lights, never drink and drive. Speed: 90–120 km/h on toll expressways, 40–60 km/h in town — follow the signs. Toll roads are allowed: the tolls are deducted from the deposit at the end. Camera fines reach the owner and are taken from the deposit.</small>'),
 'faq_h': ('Вопросы и ответы', 'Questions & answers'),
 'q1': ('Нужны ли международные права?', 'Do I need an international licence?'),
 'a1': ('Да. Для договора нужны паспорт, международное водительское удостоверение (МВУ) и ваши национальные права.',
        'Yes. For the rental agreement you need your passport, an International Driving Permit (IDP) and your national driving licence.'),
 'q2': ('Какой депозит?', 'How much is the deposit?'),
 'a2': ('$200 для поездок по провинции Кхань Хоа и $400 — по всему Вьетнаму. Депозит возвращается, если на машине нет повреждений и нет штрафов; иначе удерживается соразмерно. При депозите $400: $200 возвращаем сразу при сдаче машины, остальные $200 — через месяц: штрафы с камер из других провинций приходят с задержкой. Если вы к тому времени уедете — ничего страшного, переведём деньги рублями.',
        '$200 for trips within Khanh Hoa province and $400 for all of Vietnam. It is refunded if the car has no damage and there are no fines; otherwise the matching amount is withheld. With the $400 deposit: $200 back when you return the car, the other $200 after a month — camera fines from other provinces arrive late. If you have already left by then, no problem: we will transfer it in rubles.'),
 'q3': ('Можно поехать в Далат или дальше?', 'Can I drive to Da Lat or further?'),
 'a3': ('Да, с депозитом $400: $200 возвращаем сразу при сдаче машины, остальные $200 — через месяц: штрафы с камер из других провинций приходят с задержкой. Если вы к тому времени уедете — ничего страшного, переведём деньги рублями. Лимит — 250 км в сутки и суммируется за весь срок: за 3 суток — 750 км. Каждый км сверх лимита — 5 000 ₫.',
        'Yes, with the $400 deposit: $200 back when you return the car, the other $200 after a month — camera fines from other provinces arrive late. If you have already left by then, no problem: we will transfer it in rubles. The limit is 250 km per day, added up over the whole rental: 3 days = 750 km. Each km over the limit is 5,000 ₫.'),
 'q4': ('Где забрать машину?', 'Where do I pick up the car?'),
 'a4': ('При необходимости доставим машину в любое место: в отель, по адресу в Нячанге или в аэропорт Камрань. Место согласуем при бронировании.',
        'If needed, we deliver the car anywhere: your hotel, an address in Nha Trang or Cam Ranh airport. We agree on the spot when you book.'),
 'q5': ('Как забронировать?', 'How do I book?'),
 'a5': ('Выберите машину и даты в форме вверху и нажмите «Оставить заявку» — мы напишем вам сами. Или сразу напишите нам в WhatsApp или Telegram.',
        'Pick a car and dates in the form above and press “Send request” — we’ll message you. Or write to us directly on WhatsApp or Telegram.'),
 'q6': ('Во сколько забрать и вернуть машину?', 'What are the pick-up and return times?'),
 'a6': ('Машину выдаём с 7:00. Каждый день аренды заканчивается в 20:00: на 1 день — вернуть до 20:00 того же дня, на 2 дня — до 20:00 следующего дня, на 3 дня — до 20:00 через день и так далее. Пример: взяли в понедельник в 9:00 на 2 дня — вернуть во вторник до 20:00.',
        'Pick-up from 7:00. Each rental day ends at 20:00: 1 day — return by 20:00 the same day, 2 days — by 20:00 the next day, 3 days — by 20:00 the day after, and so on. Example: pick up Monday 9:00 for 2 days — return Tuesday by 20:00.'),
 'q11': ('Есть ли детское кресло?', 'Do you have a child seat?'),
 'a11': ('Да, детское автомобильное кресло предоставляем. Напишите в заявке, что оно нужно, — поставим его в машину.',
        'Yes, we provide a child car seat. Mention it in your request and we will fit it in the car.'),
 'q12': ('Можно ездить по платным дорогам?', 'Can I drive on toll roads?'),
 'a12': ('Да, на наших машинах можно ездить по платным дорогам. По итогу аренды из депозита вычитаем ровно столько, сколько списали за проезд. На платных трассах ограничение 90–120 км/ч — смотрите на знаки.',
        'Yes, you can drive our cars on toll roads. At the end of the rental we deduct from the deposit exactly what was charged for the tolls. On toll expressways the limit is 90–120 km/h — follow the signs.'),
 'q13': ('Какие ограничения скорости?', 'What are the speed limits?'),
 'a13': ('На платных трассах — 90–120 км/ч, в городе — 40–60 км/ч. Точное ограничение смотрите на знаках: камер много, штрафы с них удерживаются из депозита.',
        'On toll expressways 90–120 km/h, in town 40–60 km/h. Check the signs for the exact limit: there are many cameras, and their fines are taken from the deposit.'),
 'cta_h': ('Готовы забрать машину?', 'Ready to hit the road?'),
 'cta_p': ('Напишите модель и даты — подберём авто из наличия и согласуем встречу в Нячанге.',
           'Send us the model and dates — we’ll match a car from stock and arrange a meeting in Nha Trang.'),
 'cta_book': ('Оставить заявку', 'Send a request'), 'cta_wa': ('Написать в WhatsApp', 'Message on WhatsApp'), 'cta_tg': ('Написать в Telegram', 'Message on Telegram'),
 'footer_l': ('Прокат авто без водителя · Нячанг, Вьетнам', 'Self-drive car rental · Nha Trang, Vietnam'),
 'footer_r': ('18+ · Аренда без водителя', '18+ · Self-drive only'),
 'lb_close': ('Закрыть', 'Close'), 'lb_prev': ('Предыдущее фото', 'Previous photo'), 'lb_next': ('Следующее фото', 'Next photo'),
}

JS = {
 'seats': ('мест', 'seats'), 'gb_auto': ('Автомат', 'Automatic'), 'gb_manual': ('Механика', 'Manual'),
 'fu_petrol': ('Бензин', 'Petrol'), 'fu_electric': ('Электро', 'Electric'), 'fu_diesel': ('Дизель', 'Diesel'), 'fu_hybrid': ('Гибрид', 'Hybrid'),
 'per_day': ('/ сутки', '/ day'), 'per_day_short': ('/сут', '/day'), 'book': ('Забронировать', 'Book'),
 'approx': ('примерно', 'approx.'),
 'disc_from': ('от 5 суток', 'from 5 days'),
 'rate_month': ('месячная цена', 'monthly price'),
 'rate_3m': ('цена 3–6 месяцев', '3–6 month price'),
 'month_from': ('месяц', 'month'),
 'per_month': ('/мес', '/mo'),
 'month_hint': ('· от 30 суток — месячная цена, дешевле', '· from 30 days — cheaper monthly price'),
 'disc_applied': ('скидка от 5 суток', '5+ day discount'),
 'disc_hint': ('· от 5 суток −50 000 ₫/сут', '· from 5 days −50,000 ₫/day'),
 'no_photo': ('Фото скоро', 'Photo coming soon'),
 'err_from': ('Укажите дату получения.', 'Please choose a pick-up date.'),
 'err_to': ('Укажите дату возврата.', 'Please choose a return date.'),
 'err_order': ('Дата возврата должна быть позже даты получения.', 'The return date must be after the pick-up date.'),
 'err_contact': ('Укажите ваш WhatsApp (номер) или Telegram (@username), чтобы мы могли ответить.', 'Please enter your WhatsApp number or Telegram @username so we can reply.'),
 'err_send': ('Не удалось отправить заявку. Напишите нам в WhatsApp или Telegram — кнопки ниже.', 'Could not send the request. Please message us on WhatsApp or Telegram using the buttons below.'),
 'send': ('Оставить заявку', 'Send request'), 'sending': ('Отправляем…', 'Sending…'),
 'ok_prefix': ('Заявка отправлена! Мы напишем вам в ближайшее время: ', 'Request sent! We will contact you shortly at: '),
 'tg_copied': ('Если текст не подставился в Telegram — он скопирован, просто вставьте и отправьте.', 'If the text did not appear in Telegram, it is copied — just paste and send.'),
 'via_form': ('Заявка с сайта', 'Заявка с сайта'),
 'm_hello': ('Здравствуйте! Хочу арендовать авто.', 'Hello! I would like to rent a car.'),
 'm_car': ('Машина: ', 'Car: '), 'm_any': ('любая, подберите вариант', 'any, please suggest one'),
 'm_dates': ('Даты: ', 'Dates: '), 'm_price': ('По сайту: ', 'Website price: '), 'm_total': ('итого ≈ ', 'total ≈ '),
 'm_place': ('Где забрать: ', 'Pick-up: '), 'm_name': ('Имя: ', 'Name: '), 'm_contact': ('Мой контакт: ', 'My contact: '),
}

TERMS = [
 (('Скидка от 5 суток', '5+ day discount'),
  ('−50 000 ₫ в сутки<small>При аренде от 5 суток — скидка 50 000 ₫ за каждые сутки: например, 900 000 ₫ → 850 000 ₫.</small>',
   '−50,000 ₫ per day<small>Rent for 5 days or more and every day is 50,000 ₫ cheaper: e.g. 900,000 ₫ → 850,000 ₫.</small>')),
 (('Пробег', 'Mileage'),
  ('250 км в сутки<small>Лимит суммируется за весь срок: 3 суток — 750 км. Каждый км сверх лимита — 5 000 ₫.</small>',
   '250 km per day<small>The limit adds up over the rental: 3 days = 750 km. Each km over the limit is 5,000 ₫.</small>')),
 (('Время получения и сдачи', 'Pick-up & return'),
  ('Выдача с 7:00, возврат до 20:00<small>1 день — до 20:00 того же дня, 2 дня — до 20:00 следующего дня и так далее.</small>',
   'Pick-up from 7:00, return by 20:00<small>1 day — by 20:00 the same day, 2 days — by 20:00 the next day, and so on.</small>')),
 (('Депозит по Кхань Хоа', 'Deposit — Khanh Hoa'),
  ('$200<small>Нячанг и окрестности. Возвращается при сдаче машины без повреждений.</small>',
   '$200<small>Nha Trang and around. Refunded when the car is returned undamaged.</small>')),
 (('Депозит по Вьетнаму', 'Deposit — all of Vietnam'),
  ('$400<small>$200 возвращаем сразу при сдаче машины, остальные $200 — через месяц: штрафы с камер из других провинций приходят с задержкой. Если вы к тому времени уедете — ничего страшного, переведём деньги рублями.</small>',
   '$400<small>$200 back when you return the car, the other $200 after a month — camera fines from other provinces arrive late. If you have already left by then, no problem: we will transfer it in rubles.</small>')),
 (('Документы', 'Documents'),
  ('Паспорт + МВУ + национальные права<small>Нужны для подписания договора аренды.</small>',
   'Passport + IDP + national licence<small>Required to sign the rental agreement.</small>')),
 (('Оплата', 'Payment'),
  ('После осмотра машины<small>Оплачиваете аренду после подписания договора и проверки кузова и салона.</small>',
   'After inspecting the car<small>You pay after signing the agreement and checking the body and interior.</small>')),
 (('Топливо', 'Fuel'),
  ('Бак в бак<small>Возвращаете с тем же уровнем, что при получении. Если топлива меньше — оплачиваете разницу.</small>',
   'Same level<small>Return it with the fuel level you received. If there is less, you pay the difference.</small>')),
 (('Повреждения и штрафы', 'Damage & fines'),
  ('Из депозита<small>При повреждениях или штрафах за нарушение ПДД депозит удерживается соразмерно.</small>',
   'From the deposit<small>For damage or traffic fines the matching amount is withheld from the deposit.</small>')),
 (('Детское кресло', 'Child seat'),
  ('Предоставляем<small>Детское автомобильное кресло — напишите в заявке, что оно нужно, и мы поставим его в машину.</small>',
   'Provided<small>A child car seat — mention it in your request and we will fit it in the car.</small>')),
 (('Доставка машины', 'Car delivery'),
  ('В любое место<small>При необходимости доставим автомобиль в любое место — например, к вашему отелю или по адресу.</small>',
   'Anywhere<small>If needed, we deliver the car anywhere — for example, to your hotel or an address.</small>')),
 (('Платные дороги', 'Toll roads'),
  ('Можно ездить<small>На наших машинах можно ездить по платным дорогам. По итогу аренды из депозита вычитаем ровно столько, сколько списали за проезд по платным дорогам.</small>',
   'Allowed<small>You can drive our cars on toll roads. At the end of the rental we deduct from the deposit exactly what was charged for the toll roads.</small>')),
 (('Скорость', 'Speed limits'),
  ('Трасса 90–120, город 40–60 км/ч<small>На платных трассах ограничение 90–120 км/ч, в городе — 40–60 км/ч. Точное ограничение — по знакам. Штрафы с камер удерживаются из депозита.</small>',
   'Highway 90–120, city 40–60 km/h<small>On toll expressways the limit is 90–120 km/h, in town 40–60 km/h. Follow the signs for the exact limit. Camera fines are taken from the deposit.</small>')),
 (('Аренда на месяц', 'Monthly rental'),
  ('От 15 000 000 ₫ в месяц<small>Цена за месяц указана в карточке каждой машины, от 3 месяцев — ещё дешевле. Калькулятор в форме считает сам.</small>',
   'From 15,000,000 ₫ a month<small>Each car shows its monthly price; from 3 months it is even cheaper. The booking form calculates it for you.</small>')),
]


# --- no delivery (2026-09-29): cars are picked up from us in Nha Trang ---
_AIR = re.compile(r'аэропорт|Камрань|airport|Cam Ranh|CXR', re.I)
S['meta_kw'] = tuple(', '.join(k for k in v.split(', ') if not _AIR.search(k)) for v in S['meta_kw'])
S.update({
 'meta_desc': ('Аренда авто в Нячанге недорого и без водителя: VinFast, Toyota, Mitsubishi, Hyundai, Kia. От 700 000 ₫ в сутки, скидка от 5 суток и на месяц, депозит от $200. Заявка онлайн, ответ в WhatsApp и Telegram.',
               'Cheap self-drive car rental in Nha Trang: VinFast, Toyota, Mitsubishi, Hyundai, Kia. From 700,000 ₫ per day, discounts from 5 days and monthly, deposit from $200. Book online, reply on WhatsApp or Telegram.'),
 'about_p2': ('Цены на прокат авто в Нячанге — от 700 000 ₫ в сутки, от 5 суток дешевле, на месяц — отдельная цена. Депозит $200 по провинции и $400 для поездок по всему Вьетнаму. Для аренды нужны паспорт, международное и национальное водительское удостоверение.',
              'Car hire prices in Nha Trang start at 700,000 ₫ per day, cheaper from 5 days, with a separate monthly price. The deposit is $200 within the province and $400 for trips across Vietnam. You need a passport, an International Driving Permit and your national licence.'),
 'about_p4': ('Где снять автомобиль в Нячанге? Авто в аренду можно взять у агрегаторов, в прокатных конторах у пляжа или напрямую у владельца парка. VietAvto — это прямая аренда автомобиля в Нячанге: без комиссии посредника, с реальными фото каждой машины и ответом в WhatsApp или Telegram.',
              'Where to rent a car in Nha Trang? You can book through aggregators, walk into a rental shop near the beach, or rent directly from a fleet owner. VietAvto is a direct car hire in Nha Trang: no middleman commission, real photos of every car and replies on WhatsApp or Telegram.'),
 'a9': ('Прямо здесь: выберите машину и даты в форме вверху — это аренда напрямую у владельца, без посредников.',
        'Right here: pick a car and dates in the form above — you rent directly from the owner, no middlemen.'),
 'ft3_h': ('Скидки на долгий срок', 'Long-term discounts'),
 'ft3_p': ('От 5 суток дешевле, на месяц и от 3 месяцев — своя цена.', 'Cheaper from 5 days, with special monthly and 3-month prices.'),
 'q4': ('Можно продлить аренду?', 'Can I extend the rental?'),
 'a4': ('Да, напишите нам заранее, до окончания срока аренды.', 'Yes, just message us before the rental ends.'),
 'cta_p': ('Напишите модель и даты — подберём авто из наличия.', 'Send us the model and dates — we’ll match a car from stock.'),
 'f_place': ('Комментарий (необязательно)', 'Comment (optional)'),
 'f_place_ph': ('Например: нужно детское кресло', 'E.g. I need a child seat'),
})
JS.update({'m_place': ('Комментарий: ', 'Comment: ')})

LANGS = ('ru', 'en', 'vi')
ORIGIN = 'https://vietavto.pro'
# Search-console ownership tags (Yandex Webmaster / Google Search Console); paste codes here.
VERIFY = '<meta name="yandex-verification" content="7a832af37c556278">\n'

def jsonld(lang, cars, vals):
    home = ORIGIN + HOME[lang]
    faq = [{'@type': 'Question', 'name': vals['q%d' % n],
            'acceptedAnswer': {'@type': 'Answer', 'text': vals['a%d' % n]}} for n in range(1, 14)]
    offers = [{'@type': 'Offer', 'name': c['name'], 'price': c['price'], 'priceCurrency': 'VND',
               'unitText': 'DAY'} for c in cars if not c.get('hidden') and c.get('price')]
    data = [
      {'@context': 'https://schema.org', '@type': 'AutoRental', 'name': 'VietAvto', 'alternateName': ['ВьетАвто', 'Вьет Авто', 'VietAvto Nha Trang'], 'url': home,
       'image': ORIGIN + '/images/luxa.jpg', 'logo': ORIGIN + '/apple-touch-icon.png',
       'description': vals['meta_desc'], 'telephone': '+79041188897',
       'address': {'@type': 'PostalAddress', 'addressLocality': 'Nha Trang', 'addressRegion': 'Khanh Hoa', 'addressCountry': 'VN'},
       'areaServed': ['Nha Trang', 'Khanh Hoa', 'Cam Ranh'],
       'openingHours': 'Mo-Su 07:00-20:00', 'priceRange': '700000-2100000 VND',
       'sameAs': ['https://t.me/vietavto', 'https://t.me/workminer', 'https://wa.me/79041188897'],
       'makesOffer': offers},
      {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq},
    ]
    return json.dumps(data, ensure_ascii=False)
HOME = {'ru': '/', 'en': '/en/', 'vi': '/vi/'}

def pick(table, key, lang, vi_table):
    if lang == 'vi':
        return vi_table[key]
    return table[key][0 if lang == 'ru' else 1]

def lang_switch(lang):
    return ''.join('<span>%s</span>' % l.upper() if l == lang else '<a href="%s" hreflang="%s">%s</a>' % (HOME[l], l, l.upper()) for l in LANGS)

def build(lang):
    i = 0 if lang == 'ru' else 1
    html = rd('src/template.html')
    cars = json.loads(rd('cars.json'))
    vals = {k: pick(S, k, lang, VI.S) for k in S}
    vals.update({
        'lang': lang,
        'origin': ORIGIN,
        'verify_tags': VERIFY if lang == 'ru' else '',
        'terms_html': '\n'.join('      <div class="term"><div class="k">%s</div><div class="v">%s</div></div>' % kv
                                 for kv in (VI.TERMS if lang == 'vi' else [(k[i], v[i]) for k, v in TERMS])),
        'home': HOME[lang],
        'fleet_static': '\n'.join(card_html(c, lang) for c in sorted(cars, key=lambda c: c.get('order', 0)) if not c.get('hidden')),
        'guides_html': ('<div class="guides">%s</div>' % guides_html(lang)) if lang in ('ru', 'en') else '',
        'logo_svg': LOGO,
        'lang_switch': lang_switch(lang),
        # </script> can't appear inside the JSON block
        'cars_json': json.dumps(cars, ensure_ascii=False).replace('</', '<\\/'),
        'js_strings': json.dumps({k: pick(JS, k, lang, VI.JS) for k in JS}, ensure_ascii=False),
    })
    vals['jsonld'] = jsonld(lang, cars, vals).replace('</', '<\\/')
    out = re.sub(r'\{\{(\w+)\}\}', lambda m: vals[m.group(1)], html)
    left = re.findall(r'\{\{\w+\}\}', out)
    assert not left, left
    path = os.path.join(ROOT, 'index.html' if lang == 'ru' else lang + '/index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, 'w', encoding='utf-8', newline='\n').write(out)
    return path

# ---------------- SEO landing pages (RU + EN) ----------------
import html as _html
import pages as P

LSTR = {
 'cars_h': ('Подходящие машины', 'Recommended cars'),
 'all_cars': ('Весь автопарк', 'All cars'),
 'faq_h': ('Вопросы и ответы', 'Questions & answers'),
 'more_h': ('Полезное', 'More guides'),
 'cta_book': ('Выбрать машину и даты', 'Choose car & dates'),
}
esc = lambda s: _html.escape(str(s), quote=True)

def landing_url(page, lang):
    return ORIGIN + ('/' if lang == 'ru' else '/en/') + page[lang]['slug'] + '/'

def guides_html(lang, exclude=None):
    if lang not in ('ru', 'en'):
        return ''
    links = ''.join('<a href="%s">%s</a>' % (landing_url(p, lang).replace(ORIGIN, ''), esc(p[lang]['link']))
                    for p in P.PAGES if p['id'] != exclude)
    links += ''.join('<a href="%s">%s</a>' % (car_url(c, lang), esc(('Аренда ' if lang == 'ru' else 'Rent ') + c['name']))
                     for c in sorted(json.loads(rd('cars.json')), key=lambda c: c.get('order', 0))
                     if not c.get('hidden') and 'car-' + c['id'] != exclude)
    return links

def fmt_price(v, lang):
    s = '{:,}'.format(int(v))
    return {'ru': s.replace(',', ' '), 'vi': s.replace(',', '.')}.get(lang, s)

def card_html(c, lang):
    L = lambda k: pick(JS, k, lang, VI.JS)
    cls = c.get('cls') if lang == 'ru' else (c.get('cls_' + lang) or c.get('cls_en') or c.get('cls'))
    desc = c.get('desc') if lang == 'ru' else (c.get('desc_' + lang) or c.get('desc_en') or c.get('desc'))
    meta = []
    if c.get('seats'):
        meta.append('<li>%s %s</li>' % (c['seats'], L('seats')))
    if c.get('gearbox') in ('auto', 'manual'):
        meta.append('<li>%s</li>' % L('gb_' + c['gearbox']))
    if c.get('fuel') in ('petrol', 'electric', 'diesel', 'hybrid'):
        meta.append('<li>%s</li>' % L('fu_' + c['fuel']))
    photos = c.get('photos') or []
    media = ('<img class="gallery-main" src="/%s" alt="%s" loading="lazy">' % (esc(photos[0]), esc(c['name']))
             if photos else '<div class="no-photo">%s</div>' % L('no_photo'))
    home = HOME[lang]
    return ('      <article class="car"><figure class="car-media">%s<span class="car-badge">%s</span></figure>'
            '<div class="car-body"><div class="car-top"><h3>%s</h3><div class="price"><b>%s ₫</b> %s</div></div>'
            '%s<ul class="car-meta">%s</ul><p class="spec">%s</p>'
            '<a class="car-cta" href="%s?car=%s#book">%s →</a></div></article>'
            % (media, esc(cls or ''), ('<a href="%s">%s</a>' % (car_url(c, lang), esc(c['name'])) if lang in ('ru', 'en') else esc(c['name'])), fmt_price(c.get('price', 0), lang), L('per_day'),
               ('<div class="price-disc">%s — %s ₫%s</div>' % (L('disc_from'), fmt_price(int(c.get('price', 0)) - 50000, lang), L('per_day_short'))
                if int(c.get('price') or 0) > 50000 else '')
               + ('<div class="price-disc">%s — %s ₫%s</div>' % (L('month_from'), fmt_price(c['price_month'], lang), L('per_month'))
                  if c.get('price_month') else ''),
               ''.join(meta), esc(desc or ''), home, esc(c['id']), L('book')))

def build_landing(page, lang):
    i = 0 if lang == 'ru' else 1
    d = page[lang]
    tpl = rd('src/template.html')
    style = re.search(r'<style>.*?</style>', tpl, re.S).group(0)
    header = re.search(r'<header class="site-header">.*?</header>', tpl, re.S).group(0).replace('href="#', 'href="{{home}}#')
    footer = re.search(r'<footer>.*?</footer>', tpl, re.S).group(0)
    other = 'en' if lang == 'ru' else 'ru'
    switch = ''.join(
        '<span>%s</span>' % l.upper() if l == lang else
        '<a href="%s" hreflang="%s">%s</a>' % ((landing_url(page, l).replace(ORIGIN, '') if l in ('ru', 'en') else HOME[l]), l, l.upper())
        for l in LANGS)
    cars = {c['id']: c for c in json.loads(rd('cars.json'))}
    url = landing_url(page, lang)
    faq_ld = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in d['faq']]
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'VietAvto', 'item': ORIGIN + HOME[lang]},
              {'@type': 'ListItem', 'position': 2, 'name': d['h1'], 'item': url}]
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq_ld},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs}]
    vals = {k: S[k][i] for k in S}
    vals.update({k: v[i] for k, v in LSTR.items()})
    vals.update({
        'lang': lang, 'origin': ORIGIN, 'home': HOME[lang], 'logo_svg': LOGO, 'lang_switch': switch,
        'title': esc(d['title'].replace('| VietAvto', '| ВьетАвто') if lang == 'ru' else d['title']), 'desc': esc(d['desc']), 'kw': esc(d['kw']), 'h1': esc(d['h1']), 'lead': esc(d['lead']),
        'url': url,
        'alternates': '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % (l, landing_url(page, l)) for l in ('ru', 'en'))
                      + '\n<link rel="alternate" hreflang="x-default" href="%s">' % landing_url(page, 'ru'),
        'cards': '\n'.join(card_html(cars[cid], lang) for cid in page['cars'] if cid in cars and not cars[cid].get('hidden')),
        'sections': '\n'.join('      <h2>%s</h2>\n%s' % (esc(h), '\n'.join('      <p>%s</p>' % esc(p) for p in ps)) for h, ps in d['sections']),
        'faq': '\n'.join('      <div class="qa"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)) for q, a in d['faq']),
        'guides': guides_html(lang, exclude=page['id']),
        'jsonld': json.dumps(ld, ensure_ascii=False).replace('</', '<\\/'),
        'style': style, 'header': header, 'footer': footer,
        'maps': ('<section class="block"><div class="wrap">%s</div></section>' % ''.join(
            '<div class="map-embed"><h2>%s</h2><iframe src="https://www.google.com/maps/embed?origin=mfe&amp;pb=%s!3m1!1s%s!5m1!1s%s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="%s" allowfullscreen></iframe>'
            '<a href="https://www.google.com/maps/search/%s" target="_blank" rel="noopener">%s →</a></div>'
            % (esc(d['map_titles'][key]), pb, lang, lang, esc(d['map_titles'][key]), q, esc(d['open_map']))
            for key, pb, q in page['maps'])) if page.get('maps') else '',
    })
    out = rd('src/landing.html')
    for _ in range(2):  # header/footer carry their own placeholders
        out = re.sub(r'\{\{(\w+)\}\}', lambda m: vals[m.group(1)], out)
    left = re.findall(r'\{\{\w+\}\}', out)
    assert not left, left
    path = os.path.join(ROOT, (page[lang]['slug'] if lang == 'ru' else 'en/' + page[lang]['slug']), 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, 'w', encoding='utf-8', newline='\n').write(out)
    return path

# ---------------- one page per car (RU + EN), generated from cars.json ----------------
def car_slug(c):
    return re.sub(r'[^a-z0-9]+', '-', c['name'].lower()).strip('-') or c['id']

def car_page(c, all_cars):
    name, p = c['name'], int(c.get('price') or 0)
    s = car_slug(c)
    fp = lambda v, l: fmt_price(v, l)
    def specs(lang):
        i = 0 if lang == 'ru' else 1
        out = []
        if c.get('seats'):
            out.append('%s %s' % (c['seats'], JS['seats'][i]))
        if c.get('gearbox') in ('auto', 'manual'):
            out.append(JS['gb_' + c['gearbox']][i].lower())
        if c.get('fuel') in ('petrol', 'electric', 'diesel', 'hybrid'):
            out.append(JS['fu_' + c['fuel']][i].lower())
        return ', '.join(out)
    ev = c.get('fuel') == 'electric'
    live = [x for x in all_cars if x['id'] != c['id'] and not x.get('hidden')]
    related = [x['id'] for x in sorted(live, key=lambda x: abs(int(x.get('price') or 0) - p))[:3]]
    cls_ru, cls_en = c.get('cls') or '', c.get('cls_en') or c.get('cls') or ''
    sp_ru, sp_en = specs('ru'), specs('en')
    ru = {
      'slug': 'arenda-%s-nyachang' % s,
      'link': 'Аренда ' + name,
      'title': 'Аренда %s в Нячанге — %s ₫/сутки без водителя | VietAvto' % (name, fp(p, 'ru')),
      'desc': 'Аренда %s в Нячанге без водителя: %s ₫ в сутки, депозит от $200. Фото, характеристики, условия и онлайн-заявка.' % (name, fp(p, 'ru')),
      'kw': 'аренда %s Нячанг, прокат %s Нячанг, %s напрокат Вьетнам, аренда %s посуточно, %s цена аренды' % (name, name, name, name, name),
      'h1': 'Аренда %s в Нячанге' % name,
      'lead': c.get('desc') or '',
      'sections': [
        ('Характеристики %s' % name, ['%s — %s%s.%s' % (name, cls_ru.lower() or 'автомобиль', (': ' + sp_ru) if sp_ru else '',
                                     ' На фото — реальный автомобиль из нашего парка.' if c.get('photos') else '')]),
        ('Цена аренды %s' % name, ['%s ₫ в сутки, а при аренде от 5 суток — %s ₫ в сутки. Например, 3 суток — %s ₫, неделя — %s ₫. На месяц и дольше — отдельная, более выгодная ставка. Лимит пробега 250 км в сутки суммируется за весь срок: за неделю — 1 750 км, каждый км сверх лимита — 5 000 ₫.'
                                   % (fp(p, 'ru'), fp(p - 50000, 'ru'), fp(3 * p, 'ru'), fp(7 * (p - 50000), 'ru'))]),
        ('Аренда %s на месяц' % name, [('Месяц — %s ₫%s. Выходит примерно %s ₫ в сутки — заметно дешевле посуточной цены.'
                                         % (fp(c['price_month'], 'ru'), (', от 3 месяцев — %s ₫ в месяц' % fp(c['price_3m'], 'ru')) if c.get('price_3m') else '',
                                            fp(round(c['price_month'] / 30 / 1000) * 1000, 'ru')))
                                        if c.get('price_month') else 'Цену на месяц и дольше назовём по вашим датам — напишите нам в WhatsApp или Telegram.']),
        ('Условия аренды', ['Депозит $200 для поездок по провинции Кхань Хоа или $400 — по всему Вьетнаму: $200 возвращаем сразу при сдаче машины, остальные $200 — через месяц: штрафы с камер из других провинций приходят с задержкой. Если вы к тому времени уедете — ничего страшного, переведём деньги рублями. Документы: паспорт, международное водительское удостоверение (МВУ) и национальные права. Оплата — после осмотра машины, возврат — с тем же уровнем топлива. На Выдача с 7:00, каждый день аренды — до 20:00: на 1 день вернуть до 20:00 того же дня, на 2 дня — до 20:00 следующего.']),
      ],
      'faq': [
        ('Сколько стоит аренда %s в Нячанге?' % name, '%s ₫ в сутки, от 5 суток — %s ₫ в сутки, неделя — %s ₫. На месяц — отдельная ставка.' % (fp(p, 'ru'), fp(p - 50000, 'ru'), fp(7 * (p - 50000), 'ru'))),
        ('Можно поехать на %s в Далат?' % name, 'Да, с депозитом $400 для поездок по всему Вьетнаму.' + (' Электромобиль лучше подзарядить в дороге.' if ev else '')),
        ('Какие документы нужны для аренды?', 'Паспорт, международное водительское удостоверение (МВУ) и национальные права.'),
      ] + ([('Нужно ли платить за зарядку?', 'Нет, зарядка на станциях VinFast бесплатная — вы платите только за аренду.')] if ev else []),
    }
    en = {
      'slug': 'rent-%s-nha-trang' % s,
      'link': 'Rent ' + name,
      'title': 'Rent %s in Nha Trang — %s ₫/day, Self-Drive | VietAvto' % (name, fp(p, 'en')),
      'desc': 'Rent a %s in Nha Trang, self-drive: %s ₫ a day, deposit from $200. Photos, specs, terms and online booking.' % (name, fp(p, 'en')),
      'kw': '%s rental Nha Trang, rent %s Nha Trang, %s hire Vietnam, %s daily rental, %s rental price' % (name, name, name, name, name),
      'h1': 'Rent %s in Nha Trang' % name,
      'lead': c.get('desc_en') or c.get('desc') or '',
      'sections': [
        ('%s specs' % name, ['The %s is a %s%s.%s' % (name, cls_en.lower() or 'car', (': ' + sp_en) if sp_en else '',
                              ' The photos show the real car from our fleet.' if c.get('photos') else '')]),
        ('%s rental price' % name, ['%s ₫ per day, or %s ₫ per day when you rent for 5 days or more. For example, 3 days — %s ₫, a week — %s ₫. A month or longer gets a separate, better rate. The 250 km per day limit adds up over the rental: 1,750 km for a week, each extra km is 5,000 ₫.'
                                    % (fp(p, 'en'), fp(p - 50000, 'en'), fp(3 * p, 'en'), fp(7 * (p - 50000), 'en'))]),
        ('Monthly %s rental' % name, [('One month — %s ₫%s. That is about %s ₫ a day — much cheaper than the daily rate.'
                                        % (fp(c['price_month'], 'en'), (', from 3 months — %s ₫ a month' % fp(c['price_3m'], 'en')) if c.get('price_3m') else '',
                                           fp(round(c['price_month'] / 30 / 1000) * 1000, 'en')))
                                       if c.get('price_month') else 'For a month or longer we quote a price for your dates — message us on WhatsApp or Telegram.']),
        ('Rental terms', ['Deposit $200 for trips within Khanh Hoa province or $400 across Vietnam: $200 back when you return the car, the other $200 after a month — camera fines from other provinces arrive late. If you have already left by then, no problem: we will transfer it in rubles. Documents: passport, International Driving Permit (1968 Convention) and national licence. You pay after inspecting the car and return it with the same fuel level. Pick-up from 7:00; each rental day ends at 20:00: 1 day — return by 20:00 the same day, 2 days — by 20:00 the next day.']),
      ],
      'faq': [
        ('How much is a %s rental in Nha Trang?' % name, '%s ₫ per day, %s ₫ per day from 5 days, %s ₫ for a week. Monthly rentals get a separate rate.' % (fp(p, 'en'), fp(p - 50000, 'en'), fp(7 * (p - 50000), 'en'))),
        ('Can I drive the %s to Da Lat?' % name, 'Yes, with the $400 deposit for trips across Vietnam.' + (' Plan a charging stop for the EV.' if ev else '')),
        ('What documents do I need?', 'Your passport, an International Driving Permit (1968 Convention) and your national licence.'),
      ] + ([('Do I pay for charging?', 'No, charging at VinFast stations is free — you only pay for the rental.')] if ev else []),
    }
    return {'id': 'car-' + c['id'], 'cars': [c['id']] + related, 'ru': ru, 'en': en}

def car_pages():
    cars = json.loads(rd('cars.json'))
    return [car_page(c, cars) for c in sorted(cars, key=lambda c: c.get('order', 0)) if not c.get('hidden')]

def car_url(c, lang):
    return {'ru': '/arenda-%s-nyachang/', 'en': '/en/rent-%s-nha-trang/'}[lang] % car_slug(c) if lang in ('ru', 'en') else ''

def sitemap():
    import datetime
    today = datetime.date.today().isoformat()
    alts = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>\n' % (l, ORIGIN, HOME[l]) for l in LANGS)
    urls = ''.join('  <url>\n    <loc>%s%s</loc>\n%s    <lastmod>%s</lastmod>\n    <changefreq>weekly</changefreq>\n'
                   '    <priority>%s</priority>\n  </url>\n' % (ORIGIN, HOME[l], alts, today, '1.0' if l == 'ru' else '0.9')
                   for l in LANGS)
    for p in P.PAGES + car_pages():
        palts = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (l, landing_url(p, l)) for l in ('ru', 'en'))
        for l in ('ru', 'en'):
            urls += ('  <url>\n    <loc>%s</loc>\n%s    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n'
                     '    <priority>0.8</priority>\n  </url>\n' % (landing_url(p, l), palts, today))
    balts = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>\n' % (l, ORIGIN, p) for l, p in (('ru', '/bikes/'), ('en', '/en/bikes/')))
    for p in ('/bikes/', '/en/bikes/'):
        urls += ('  <url>\n    <loc>%s%s</loc>\n%s    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n'
                 '    <priority>0.8</priority>\n  </url>\n' % (ORIGIN, p, balts, today))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + urls + '</urlset>\n')
    io.open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(xml)

if __name__ == '__main__':
    for l in LANGS:
        print('built', build(l))
    for p in P.PAGES + car_pages():
        for l in ('ru', 'en'):
            print('built', build_landing(p, l))
    import bikes; bikes.build_bikes(ROOT)
    sitemap()
