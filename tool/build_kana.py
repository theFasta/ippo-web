#!/usr/bin/env python3
"""Builds the four kana chart pages and sitemap.xml. Run: python3 tool/build_kana.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://learnippo.com/'
STORE = 'https://play.google.com/store/apps/details?id=com.learnippo.app'

BASIC = [
    ('', 'あ a|い i|う u|え e|お o'), ('k', 'か ka|き ki|く ku|け ke|こ ko'),
    ('s', 'さ sa|し shi|す su|せ se|そ so'), ('t', 'た ta|ち chi|つ tsu|て te|と to'),
    ('n', 'な na|に ni|ぬ nu|ね ne|の no'), ('h', 'は ha|ひ hi|ふ fu|へ he|ほ ho'),
    ('m', 'ま ma|み mi|む mu|め me|も mo'), ('y', 'や ya||ゆ yu||よ yo'),
    ('r', 'ら ra|り ri|る ru|れ re|ろ ro'), ('w', 'わ wa||||を wo'), ('n', 'ん n||||'),
]
VOICED = [
    ('g', 'が ga|ぎ gi|ぐ gu|げ ge|ご go'), ('z', 'ざ za|じ ji|ず zu|ぜ ze|ぞ zo'),
    ('d', 'だ da|ぢ ji|づ zu|で de|ど do'), ('b', 'ば ba|び bi|ぶ bu|べ be|ぼ bo'),
    ('p', 'ぱ pa|ぴ pi|ぷ pu|ぺ pe|ぽ po'),
]
COMBOS = [(r, f'{k}ゃ {r}a|{k}ゅ {r}u|{k}ょ {r}o') for k, r in [
    ('き', 'ky'), ('し', 'sh'), ('ち', 'ch'), ('に', 'ny'), ('ひ', 'hy'), ('み', 'my'),
    ('り', 'ry'), ('ぎ', 'gy'), ('じ', 'j'), ('び', 'by'), ('ぴ', 'py')]]
FOREIGN = [
    ('', 'ファ fa|フィ fi|フェ fe'), ('', 'フォ fo|ティ ti|ディ di'),
    ('', 'シェ she|ジェ je|チェ che'), ('', 'ウィ wi|ウェ we|ウォ wo'),
    ('', 'トゥ tu|ドゥ du|ヴ vu'),
]

# kana, romaji, English, Italian
WORDS = {
    'hiragana': [
        ('ねこ', 'neko', 'cat', 'gatto'), ('いぬ', 'inu', 'dog', 'cane'),
        ('みず', 'mizu', 'water', 'acqua'), ('おちゃ', 'ocha', 'tea', 'tè'),
        ('ともだち', 'tomodachi', 'friend', 'amico, amica'), ('きょう', 'kyou', 'today', 'oggi'),
        ('がっこう', 'gakkou', 'school', 'scuola'), ('ありがとう', 'arigatou', 'thank you', 'grazie'),
    ],
    'katakana': [
        ('コーヒー', 'koohii', 'coffee', 'caffè'), ('パン', 'pan', 'bread', 'pane'),
        ('テレビ', 'terebi', 'TV', 'televisione'), ('カメラ', 'kamera', 'camera', 'macchina fotografica'),
        ('シャワー', 'shawaa', 'shower', 'doccia'), ('ホテル', 'hoteru', 'hotel', 'albergo'),
        ('レストラン', 'resutoran', 'restaurant', 'ristorante'), ('イタリア', 'itaria', 'Italy', 'Italia'),
    ],
}

PATHS = {
    ('hiragana', 'en'): 'hiragana-chart/', ('hiragana', 'it'): 'it/tabella-hiragana/',
    ('katakana', 'en'): 'katakana-chart/', ('katakana', 'it'): 'it/tabella-katakana/',
}


def j(text):
    return f'<span lang="ja">{text}</span>'


UI = {
    'en': dict(
        basic='Basic characters', voiced='Dakuten and handakuten', combos='Combinations', foreign='Sounds for foreign words',
        print='Print or save as PDF', words='Words to practise', tips='Good to know', alike='Easy to mix up',
        cta='Keep this chart on your phone',
        cta_text='Ippo is a free Android app with both kana charts, flashcards and a cheat sheet of beginner grammar. Tap a word to hear it, and add your own notes.',
        badge='Get it on Google Play', mistake='Spotted a mistake? Write to',
        trademark='Google Play and the Google Play logo are trademarks of Google LLC.'),
    'it': dict(
        basic='Caratteri base', voiced='Dakuten e handakuten', combos='Combinazioni', foreign='Suoni per le parole straniere',
        print='Stampa o salva in PDF', words='Parole per esercitarsi', tips='Da sapere', alike='Facili da confondere',
        cta='Tieni la tabella sul telefono',
        cta_text="Ippo è un'app Android gratuita con le due tabelle dei kana, le flashcard e un cheatsheet di grammatica per chi inizia. Tocca una parola per ascoltarla e aggiungi i tuoi appunti.",
        badge='Disponibile su Google Play', mistake='Hai trovato un errore? Scrivi a',
        trademark='Google Play e il logo di Google Play sono marchi di Google LLC.'),
}

TEXT = {
    ('hiragana', 'en'): dict(
        title='Hiragana Chart with Romaji, Printable (All 104) | Ippo',
        desc='Complete hiragana chart with romaji: 46 basic characters, dakuten, handakuten and combinations on one printable page. Free, no sign-up.',
        h1='Hiragana chart',
        intro='All 104 hiragana with romaji: the 46 basic characters, dakuten and handakuten, and the combinations. It prints on one page.',
        other='Katakana chart',
        tips=[
            f'{j("は")} is read <b>wa</b>, {j("へ")} is read <b>e</b> and {j("を")} is read <b>o</b> when they are particles.',
            f'A small {j("っ")} doubles the consonant that follows: {j("がっこう")} is ga<b>kk</b>ou.',
            f'A small {j("ゃ ゅ ょ")} joins the character before it: {j("きょ")} is <b>kyo</b>, one beat, while {j("きよ")} is <b>kiyo</b>, two.',
            f'{j("う")} after an <b>o</b> sound usually makes it longer: {j("ありがとう")} ends with a long o.',
            f'{j("じ")} and {j("ぢ")} sound the same, and so do {j("ず")} and {j("づ")}. {j("じ")} and {j("ず")} are far more common.',
        ]),
    ('hiragana', 'it'): dict(
        title='Tabella hiragana completa da stampare, con romaji | Ippo',
        desc='Tabella hiragana completa con romaji: 46 caratteri base, dakuten, handakuten e combinazioni in un foglio A4 da stampare. Gratis, senza registrazione.',
        h1='Tabella hiragana',
        intro='Tutti i 104 hiragana con il romaji: i 46 caratteri base, dakuten e handakuten, e le combinazioni. Si stampa su un foglio solo.',
        other='Tabella katakana',
        tips=[
            f'{j("は")} si legge <b>wa</b>, {j("へ")} si legge <b>e</b> e {j("を")} si legge <b>o</b> quando sono particelle.',
            f'{j("っ")} piccolo raddoppia la consonante che segue: {j("がっこう")} è ga<b>kk</b>ou.',
            f'{j("ゃ ゅ ょ")} piccoli si uniscono al carattere che precede: {j("きょ")} è <b>kyo</b>, un tempo solo, mentre {j("きよ")} è <b>kiyo</b>, due.',
            f'{j("う")} dopo un suono in <b>o</b> di solito lo allunga: {j("ありがとう")} finisce con una o lunga.',
            f'{j("じ")} e {j("ぢ")} hanno lo stesso suono, e così {j("ず")} e {j("づ")}. {j("じ")} e {j("ず")} sono molto più comuni.',
        ]),
    ('katakana', 'en'): dict(
        title='Katakana Chart with Romaji, Printable (All Sounds) | Ippo',
        desc='Complete katakana chart with romaji: basic characters, dakuten, combinations and the sounds used for foreign words, on one printable page. Free.',
        h1='Katakana chart',
        intro='All 104 katakana with romaji, plus the combinations used to write foreign words. It prints on one page.',
        other='Hiragana chart',
        tips=[
            'Katakana has the same sounds as hiragana. You will mostly see it in foreign words, foreign names and sound effects.',
            f'{j("ー")} makes the vowel before it longer: {j("コーヒー")} is k<b>oo</b>h<b>ii</b>.',
            f'A small {j("ッ")} doubles the consonant that follows: {j("ベッド")} (bed) is be<b>dd</b>o.',
            f'{j("シ")} and {j("ツ")}: the long stroke of {j("シ")} (shi) goes up, the one of {j("ツ")} (tsu) goes down.',
            f'{j("ン")} and {j("ソ")}: same trick, {j("ン")} (n) goes up, {j("ソ")} (so) goes down.',
        ]),
    ('katakana', 'it'): dict(
        title='Tabella katakana completa da stampare, con romaji | Ippo',
        desc='Tabella katakana completa con romaji: caratteri base, dakuten, combinazioni e suoni per le parole straniere in un foglio A4 da stampare. Gratis.',
        h1='Tabella katakana',
        intro='Tutti i 104 katakana con il romaji, più le combinazioni usate per scrivere le parole straniere. Si stampa su un foglio solo.',
        other='Tabella hiragana',
        tips=[
            "Il katakana ha gli stessi suoni dell'hiragana. Lo trovi soprattutto nelle parole straniere, nei nomi stranieri e nelle onomatopee.",
            f'{j("ー")} allunga la vocale che precede: {j("コーヒー")} è k<b>oo</b>h<b>ii</b>.',
            f'{j("ッ")} piccolo raddoppia la consonante che segue: {j("ベッド")} (letto) è be<b>dd</b>o.',
            f'{j("シ")} e {j("ツ")}: il tratto lungo di {j("シ")} (shi) sale, quello di {j("ツ")} (tsu) scende.',
            f'{j("ン")} e {j("ソ")}: stesso trucco, {j("ン")} (n) sale, {j("ソ")} (so) scende.',
        ]),
}

ALIKE = {
    'hiragana': ['さ sa|き ki|ち chi', 'ぬ nu|め me', 'ね ne|れ re|わ wa', 'る ru|ろ ro', 'は ha|ほ ho', 'い i|り ri', 'あ a|お o'],
    'katakana': ['シ shi|ツ tsu', 'ソ so|ン n', 'ク ku|ケ ke|タ ta', 'ウ u|ワ wa|フ fu', 'ス su|ヌ nu', 'コ ko|ユ yu', 'チ chi|テ te'],
}


def to_katakana(text):
    return ''.join(chr(ord(c) + 0x60) if 'ぁ' <= c <= 'ゖ' else c for c in text)


def cell(item):
    if not item:
        return '<td></td>'
    kana, romaji = item.split()
    return f'<td><b lang="ja">{kana}</b><i>{romaji}</i></td>'


def table(title, rows, kana, columns):
    rows = [(head, to_katakana(r) if kana == 'katakana' else r) for head, r in rows]
    head = ''
    if columns:
        head = '<thead><tr><td></td>' + ''.join(f'<th scope="col">{c}</th>' for c in columns) + '</tr></thead>\n'
    body = '\n'.join(
        '<tr>' + (f'<th scope="row">{h}</th>' if columns else '')
        + ''.join(cell(i) for i in r.split('|')) + '</tr>' for h, r in rows)
    return f'<h2>{title}</h2>\n<table class="kana">\n{head}<tbody>\n{body}\n</tbody>\n</table>'


def page(kana, lang):
    ui, t = UI[lang], TEXT[kana, lang]
    path = PATHS[kana, lang]
    up = '../' * path.count('/')
    home = up if lang == 'en' else up + 'it/'
    other = 'katakana' if kana == 'hiragana' else 'hiragana'
    store = (f'{STORE}&amp;referrer=utm_source%3Dlearnippo.com%26utm_medium%3Dweb'
             f'%26utm_campaign%3D{kana}-{lang}')
    right = table(ui['combos'], COMBOS, kana, ['ya', 'yu', 'yo'])
    if kana == 'katakana':
        right += '\n' + table(ui['foreign'], FOREIGN, kana, None)
    switch = ''.join(
        f'<a href="{up}{PATHS[kana, l]}"{" class=" + chr(34) + "active" + chr(34) if l == lang else ""}>{l.upper()}</a>'
        for l in ('en', 'it'))
    alike = '\n'.join(
        '<li>' + ' '.join(f'<span><b lang="ja">{i.split()[0]}</b> {i.split()[1]}</span>' for i in g.split('|')) + '</li>'
        for g in ALIKE[kana])
    words = '\n'.join(
        f'<li><b lang="ja">{w}</b> {r}<br>{en if lang == "en" else it}</li>' for w, r, en, it in WORDS[kana])
    tips = '\n'.join(f'<li>{x}</li>' for x in t['tips'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}{PATHS[kana, 'en']}">
<link rel="alternate" hreflang="it" href="{SITE}{PATHS[kana, 'it']}">
<link rel="alternate" hreflang="x-default" href="{SITE}{PATHS[kana, 'en']}">
<link rel="icon" href="{up}assets/icon.png">
<link rel="stylesheet" href="{up}assets/style.css">
<script src="{up}assets/visits.js" defer></script>
</head>
<body class="chart-page">

<header class="site">
  <div class="wrap">
    <a class="brand" href="{home}"><img src="{up}assets/icon.png" alt="">Ippo 一歩</a>
    <nav class="lang-switch">{switch}</nav>
  </div>
</header>

<main class="wrap">
<h1>{t['h1']}</h1>
<p class="intro">{t['intro']}</p>
<p class="actions"><button type="button" onclick="window.print()">{ui['print']}</button> <a href="{up}{PATHS[other, lang]}">{t['other']}</a></p>

<div class="charts">
<div>
{table(ui['basic'], BASIC, kana, 'aiueo')}
{table(ui['voiced'], VOICED, kana, 'aiueo')}
</div>
<div>
{right}
</div>
</div>
<p class="print-only">learnippo.com</p>

<div class="after">
<aside class="card cta">
<h2>{ui['cta']}</h2>
<p>{ui['cta_text']}</p>
<a class="store-badge" href="{store}"><img src="{up}assets/google_play_{lang}.png" alt="{ui['badge']}"></a>
</aside>

<h2>{ui['tips']}</h2>
<ul class="tips">
{tips}
</ul>

<h2>{ui['alike']}</h2>
<ul class="alike">
{alike}
</ul>

<h2>{ui['words']}</h2>
<ul class="words">
{words}
</ul>

<p class="intro">{ui['mistake']} <a href="mailto:feedback@learnippo.com">feedback@learnippo.com</a>.</p>
</div>
</main>

<footer class="site">
  <div class="wrap">
    <div>
      <a href="{up}privacy/{'#it' if lang == 'it' else ''}">Privacy</a>
      <a href="mailto:support@learnippo.com">support@learnippo.com</a>
    </div>
    <div>© 2026 Ippo · {ui['trademark']}</div>
  </div>
</footer>

</body>
</html>
'''


for (kana, lang), path in PATHS.items():
    out = ROOT / path / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(kana, lang), encoding='utf-8')

urls = ['', 'it/', *PATHS.values()]
(ROOT / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
