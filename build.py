"""Build the zero-base bilingual, dependency-free æmeth site for GitHub Pages.

python3 build.py                  -> public/  (English at /, Japanese at /ja/)
WORDMARK=Æmeth python3 build.py   -> same, with the capital ligature wordmark
"""
from pathlib import Path
from html import escape
import os
import shutil

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
BASE = (os.environ.get('SITE_URL') or 'https://aemeth.fi').rstrip('/')
WORDMARK = os.environ.get('WORDMARK', 'æmeth')
ZK = 'https://zkfmi.com/'
AETHEL = 'https://aethel.fi/'
GITHUB = 'https://github.com/zkFMI'
PLAUSIBLE = '''<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://plausible.io/js/pa-wR0UNT6uwXVW4gCa_o6hy.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>'''
GLYPH_HERO = (ROOT / 'brand' / ('ae-upper-italic.path' if WORDMARK[0] == 'Æ' else 'ae-lower-italic.path')).read_text().strip()


def wm(cls=''):
    lig, rest = WORDMARK[0], WORDMARK[1:]
    uc = ' uc' if lig == 'Æ' else ''
    return f'<span class="wm{uc}{(" " + cls) if cls else ""}"><span class="ae">{lig}</span>{rest}</span>'


COPY = {
 'en': {
  'title': f'{WORDMARK} · Financial Infrastructure Studio',
  'description': f'{WORDMARK} builds modular financial market infrastructure (zkFMI) and recurring receivables financing software (Aethel). Open-source, post-quantum, and built so we never hold your funds.',
  'nav': [('pillars', 'Products'), ('principle', 'Why æmeth'), ('engage', 'Pilots')],
  'nav_ext': [('zkFMI', ZK), ('Aethel', AETHEL)],
  'eyebrow': f'{WORDMARK} · Financial Infrastructure Studio · aemeth.fi',
  'h1': 'Settlement moves only when the proof holds.',
  'lede': f'{WORDMARK} builds open-source financial infrastructure for private trading, clearing, settlement, and receivables financing. Assets and signing keys stay in your own vaults.',
  'cta': 'Explore zkFMI', 'cta_href': ZK,
  'cta2': 'Pilot with us', 'cta2_href': '#engage',
  'hero_note': ['Never Holds Funds', 'Post-Quantum Ready', 'Open Source', 'No Token'],
  'glyph_cap': f'{WORDMARK[0]} · the letter that must stay',

  'pil_eb': 'Two Products',
  'pil_h2': 'Two core systems for private market infrastructure and receivables.',
  'pil_p': 'Use standalone or together. Funds always stay in your own banks and vaults.',
  'pillars': [
   ('01 · Modular Financial Market Infrastructure', 'zkFMI', 'Composable open-source modules for private RFQ and order-book trading, central clearing, atomic DvP settlement, policy DSL, and liquidity-saving netting.', 'Explore zkfmi.com', ZK, ''),
   ('02 · Recurring Receivables Financing', 'Aethel', 'Turns B2B, payroll, and B2C recurring payment contracts into financeable receivables across independent credit, guarantee, funding, and servicing roles.', 'Explore aethel.fi', AETHEL, 'aleph'),
  ],

  'pr_eb': 'Why "æmeth"',
  'pr_h2': 'One letter separates truth from a full stop.',
  'quote': 'In Prague folklore, אמת (emeth, "truth") awakens the golem; erase the first letter and מת remains: still clay.',
  'name_p': f'In {WORDMARK} (historically Aemeth), mathematical proof is that first letter. When every rule verifies, settlement runs; if any proof fails, it halts automatically.',
  'laws': [
   ('Zero custody', 'Assets and signing keys stay in your bank or regulated vault.'),
   ('Zero hardware enclaves', 'Distributed cryptography replaces single-vendor server chips.'),
   ('Post-quantum by default', 'Classical cryptography paired with NIST post-quantum standards throughout.'),
  ],
  'src': [('Golem legend, Jewish Museum Berlin', 'https://www.jmberlin.de/en/golem-from-mysticism-to-minecraft'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': 'Erase the first letter', 'restore': 'Restore the letter',
  'state_on': 'Proof verified · Ready to settle', 'state_off': 'No proof · Settlement halted',

  'eng_eb': 'Work With Us',
  'eng_h2': 'Start with a practical pilot on test data.',
  'eng_p': 'For banks, corporate treasuries, PSPs, insurers, and custodians.',
  'tracks': [
   ('Pilot 01 · Market Infrastructure', 'zkFMI Infrastructure Pilot', 'Test private trading, central clearing and DvP, or a 60-day USDC/EURC netting dry run on testnets.', 'View Pilots on zkfmi.com', ZK + '#pilot'),
   ('Pilot 02 · Recurring Receivables', 'Aethel Receivables Pilot', 'Test B2B, payroll, or B2C receivable workflows with separate role keys on sandbox rails.', 'View Pilot on aethel.fi', AETHEL + '#pilot'),
  ],
  'gate_h3': 'Open Source & Pre-Audit Transparency',
  'gate_p': 'Open-source Rust and Solidity with no token and zero custody. Pilots use anonymized data and testnets; third-party security audits precede live funds.',
  'eng_a': 'Explore zkFMI Pilots', 'eng_b': 'View on GitHub',

  'f_tag': f'{WORDMARK} (Aemeth) · Financial Infrastructure Studio',
  'f_note': f'{WORDMARK} builds zkFMI and Aethel. Open-source, no token, zero custody.',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': f'{WORDMARK} · 次世代の金融インフラ開発スタジオ',
  'description': f'{WORDMARK}（エメス）は、モジュール型の秘匿金融インフラ「zkFMI」と、B2B・給与・B2C の継続的な支払契約を資金化する「Aethel」を開発する金融ソフトウェアスタジオです。',
  'nav': [('pillars', 'プロダクト'), ('principle', '名前の由来'), ('engage', 'パイロット導入')],
  'nav_ext': [('zkFMI', ZK + 'ja/'), ('Aethel', AETHEL + 'ja/')],
  'eyebrow': f'{WORDMARK} · 金融インフラ開発スタジオ · aemeth.fi',
  'h1': '証明が成立したときだけ、決済が動く。',
  'lede': f'{WORDMARK}（エメス）は、秘匿取引・清算・決済と継続支払の債権化を行うオープンソース金融基盤を開発しています。資金と秘密鍵は常に自社口座にとどまります。',
  'cta': 'zkFMI を見る', 'cta_href': ZK + 'ja/',
  'cta2': 'パイロット導入', 'cta2_href': '#engage',
  'hero_note': ['顧客資金の不保持', '耐量子セキュリティ', 'オープンソース', '独自トークンなし'],
  'glyph_cap': f'{WORDMARK[0]} · 消してはいけない先頭の一文字',

  'pil_eb': '2つのプロダクト',
  'pil_h2': '金融市場インフラと債権を支える、2つの基盤。',
  'pil_p': '単体でも連携でも導入でき、資金は常に自社の銀行・カストディ口座にとどまります。',
  'pillars': [
   ('01 · モジュール型金融市場インフラ', 'zkFMI', '秘匿 RFQ・板取引、中央清算・証拠金、多資産 DvP、業務ルール DSL、流動性節約型ネッティングをモジュール提供します。', 'zkfmi.com を見る', ZK + 'ja/', ''),
   ('02 · 継続支払・債権ファイナンス', 'Aethel', 'B2B 取引、給与支払い、B2C 定期支払を資金化できる債権へ転換。審査・保証・資金供給・回収を独立分担します。', 'aethel.fi を見る', AETHEL + 'ja/', 'aleph'),
  ],

  'pr_eb': '「æmeth」の由来',
  'pr_h2': '一文字の証明が、決済を動かし、暴走を止める。',
  'quote': 'プラハの伝承では「אמת（真理）」と刻むと動き出し、先頭の一文字を消すと「מת（停止）」となって止まります。',
  'name_p': 'Aemeth の先頭を合字「æ」で表した社名はこの原則に由来します。数学的証明が揃うときだけ決済が進み、欠ければ自動で停止します。',
  'laws': [
   ('資金も秘密鍵も預からない', '資産と署名鍵は常に自社の銀行・カストディ口座にあります。'),
   ('特定チップに頼らない秘匿保護', '分散暗号とゼロ知識証明で取引の機密を守ります。'),
   ('耐量子暗号を標準採用', '現行暗号と米国 NIST 標準の耐量子暗号を全領域で併用します。'),
  ],
  'src': [('ゴーレム伝説（ベルリン・ユダヤ博物館）', 'https://www.jmberlin.de/en/golem-from-mysticism-to-minecraft'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': '先頭の一文字を消す', 'restore': '一文字を戻す',
  'state_on': '証明を確認 · 決済可能', 'state_off': '証明なし · 決済停止',

  'eng_eb': 'パイロット導入',
  'eng_h2': 'テストデータと検証環境から始める、2つのパイロット。',
  'eng_p': '銀行、事業会社財務、PSP、信用保険・保証会社、カストディアン向け。',
  'tracks': [
   ('Pilot 01 · 金融市場インフラ', 'zkFMI インフラ検証パイロット', '秘匿取引・清算・DvP サンドボックス、または既存カストディ口座での 60 日ネッティング検証を選べます。', 'zkfmi.com でパイロットを見る', ZK + 'ja/#pilot'),
   ('Pilot 02 · 継続支払・債権ファイナンス', 'Aethel 債権ファイナンス検証', 'B2B・給与・B2C 契約をモデルに、役割ごとの鍵分離とテスト決済を一通り検証します。', 'aethel.fi でパイロットを見る', AETHEL + 'ja/#pilot'),
  ],
  'gate_h3': 'オープンソース公開と第三者監査',
  'gate_p': '独自トークンなし・資金不保持のオープンソース（Rust / Solidity）。検証は匿名データとテストネット限定で、本番前に第三者監査を実施します。',
  'eng_a': 'zkFMI パイロット案内', 'eng_b': 'GitHub を見る',

  'f_tag': f'{WORDMARK}（エメス）· 金融インフラ開発スタジオ',
  'f_note': f'{WORDMARK} は zkFMI と Aethel を開発しています。オープンソース・独自トークンなし・資金不保持。',
  'skip': '本文へ移動', 'lang': 'EN', 'lang_href': '../', 'lang_code': 'en', 'navlabel': 'メイン',
 },
}


def render(lang):
    d = COPY[lang]
    ja = lang == 'ja'
    p = '../' if ja else './'
    path = '/ja/' if ja else '/'
    nav = ''.join(f'<a href="#{k}">{escape(v)}</a>' for k, v in d['nav'])
    nav += ''.join(f'<a class="ext" href="{href}">{escape(lbl)} ↗</a>' for lbl, href in d['nav_ext'])
    hero_note = ''.join(f'<span>{escape(s)}</span>' for s in d['hero_note'])
    pillars = ''.join(
        f'<div class="col {cls}"><span class="kicker">{escape(k)}</span><h3>{escape(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(more)} <span class="arr">↗</span></a></div>'
        for k, t, b, more, href, cls in d['pillars'])
    laws = ''.join(f'<li><b>{escape(t)}</b><span>{escape(b)}</span></li>' for t, b in d['laws'])
    tracks = ''.join(
        f'<div class="track"><span class="kicker">{escape(k)}</span><h3>{escape(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(more)} <span class="arr">↗</span></a></div>'
        for k, t, b, more, href in d['tracks'])
    src = ' · '.join(f'<a href="{href}">{escape(t)}</a>' for t, href in d['src'])
    zk = ZK + ('ja/' if ja else '')
    aethel = AETHEL + ('ja/' if ja else '')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(d['title'])}</title>
<meta name="description" content="{escape(d['description'])}">
<link rel="canonical" href="{BASE}{path}">
<link rel="alternate" hreflang="en" href="{BASE}/">
<link rel="alternate" hreflang="ja" href="{BASE}/ja/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:title" content="{escape(d['title'])}">
<meta property="og:description" content="{escape(d['description'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f2ea">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css">
{PLAUSIBLE}
</head>
<body>
<a class="skip" href="#main">{escape(d['skip'])}</a>
<header class="top"><div class="wrap">
<a href="{p}" aria-label="{WORDMARK} home">{wm()}</a>
<nav aria-label="{escape(d['navlabel'])}">{nav}</nav>
<a class="lang" lang="{d['lang_code']}" hreflang="{d['lang_code']}" href="{d['lang_href']}">{escape(d['lang'])}</a>
</div></header>

<main id="main">
<section class="hero"><div class="wrap">
<div>
<p class="eyebrow">{escape(d['eyebrow'])}</p>
<h1>{escape(d['h1'])}</h1>
<p class="lede">{escape(d['lede'])}</p>
<div class="actions"><a class="btn primary" href="{d['cta_href']}">{escape(d['cta'])} <span class="arr">↗</span></a><a class="btn" href="{d['cta2_href']}">{escape(d['cta2'])} <span class="arr">↓</span></a></div>
<p class="hero-note">{hero_note}</p>
</div>
<figure class="glyph" aria-hidden="true"><svg viewBox="-10 -10 120 120"><circle class="ring" cx="50" cy="50" r="58"/><path d="{GLYPH_HERO}"/></svg><figcaption>{escape(d['glyph_cap'])}</figcaption></figure>
</div></section>

<section class="section" id="pillars"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pil_eb'])}</p><div><h2>{escape(d['pil_h2'])}</h2><p>{escape(d['pil_p'])}</p></div></div>
<div class="cols">{pillars}</div>
</div></section>

<section class="section night" id="principle"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pr_eb'])}</p><div><h2>{escape(d['pr_h2'])}</h2></div></div>
<div class="name">
<div class="name-demo" id="letter-demo">
{wm()}
<div class="hebrew" aria-hidden="true"><span class="ae">א</span>מת</div>
<div class="state"><span class="dot"></span><span class="state-text">{escape(d['state_on'])}</span></div>
<div><button type="button" aria-pressed="false" data-erase="{escape(d['erase'])}" data-restore="{escape(d['restore'])}" data-on="{escape(d['state_on'])}" data-off="{escape(d['state_off'])}">{escape(d['erase'])}</button></div>
</div>
<div>
<p class="quote">{escape(d['quote'])}</p>
<p class="pr-copy">{escape(d['name_p'])}</p>
<ul class="laws">{laws}</ul>
<p class="src">{src}</p>
</div>
</div>
</div></section>

<section class="section" id="engage"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['eng_eb'])}</p><div><h2>{escape(d['eng_h2'])}</h2><p>{escape(d['eng_p'])}</p></div></div>
<div class="tracks">{tracks}</div>
<div class="gate">
<h3>{escape(d['gate_h3'])}</h3>
<div>
<p>{escape(d['gate_p'])}</p>
<div class="actions"><a class="btn primary" href="{zk}#pilot">{escape(d['eng_a'])} <span class="arr">↗</span></a><a class="btn" href="{GITHUB}">{escape(d['eng_b'])} <span class="arr">↗</span></a></div>
</div>
</div>
</div></section>
</main>

<footer><div class="wrap">
<div><a href="{p}" aria-label="{WORDMARK} home">{wm()}</a><p class="tag">{escape(d['f_tag'])}</p></div>
<p class="note">{escape(d['f_note'])}</p>
<div class="end"><span>© 2026 {WORDMARK}</span><a href="{zk}">zkfmi.com</a><a href="{aethel}">aethel.fi</a><a href="{GITHUB}">GitHub</a></div>
</div></footer>
<script src="{p}site.js" defer></script>
</body>
</html>
'''


def favicon():
    lig = (ROOT / 'brand' / ('ae-upper.path' if WORDMARK[0] == 'Æ' else 'ae-lower.path')).read_text().strip()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#a1301f"/>'
            f'<g transform="translate(9 9) scale(0.46)"><path d="{lig}" fill="#f6f2ea"/></g></svg>')


if __name__ == '__main__':
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'ja').mkdir(parents=True)
    (OUT / 'index.html').write_text(render('en'))
    (OUT / 'ja' / 'index.html').write_text(render('ja'))
    shutil.copytree(ROOT / 'static', OUT, dirs_exist_ok=True)
    (OUT / 'favicon.svg').write_text(favicon())
    (OUT / '.nojekyll').touch()
    (OUT / 'version.txt').write_text(os.environ.get('GITHUB_SHA', 'local-preview') + '\n')
    (OUT / '404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found — æmeth</title><link rel="stylesheet" href="' + BASE + '/style.css">' + PLAUSIBLE + '<main class="wrap" style="padding:6rem 0"><h1>Page not found</h1><p><a class="btn" href="' + BASE + '/">Return to æmeth</a></p></main></html>')
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + BASE + '/sitemap.xml\n')
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>' + BASE + q + '</loc></url>' for q in ('/', '/ja/')) + '</urlset>')
    print('Built æmeth zero-base (wordmark: %s) → public/' % WORDMARK)
