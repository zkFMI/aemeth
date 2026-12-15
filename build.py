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
  'lede': f'{WORDMARK} builds modular financial infrastructure that lets banks, corporates, and payment providers trade, clear, settle, and finance recurring payment contracts while keeping funds in their own vaults. Every operation runs strictly on mathematical proof, keeping counterparties private and eliminating custodian lock-in.',
  'cta': 'Explore zkFMI', 'cta_href': ZK,
  'cta2': 'Pilot with us', 'cta2_href': '#engage',
  'hero_note': ['Never Holds Funds', 'Post-Quantum Ready', 'Open Source', 'No Token'],
  'glyph_cap': f'{WORDMARK[0]} · the letter that must stay',

  'pil_eb': 'Two Products',
  'pil_h2': 'Two core systems for private market infrastructure and receivables.',
  'pil_p': 'Use each product on its own or connect them together. Client funds always stay in your own vaults and bank accounts.',
  'pillars': [
   ('01 · Modular Financial Market Infrastructure', 'zkFMI', 'Packages the core functions of systemic market infrastructure into composable open-source modules: private RFQ and order-book trading, central clearing and margin, atomic multi-asset DvP settlement, configurable policy DSL, and liquidity-saving netting across existing custody vaults.', 'Explore zkfmi.com', ZK, ''),
   ('02 · Recurring Receivables Financing', 'Aethel', 'Turns recurring payment contracts across B2B invoices, payroll streams, and B2C obligations (rent, subscriptions, installments) into financeable receivables. Independent specialists handle credit checks, guarantees, funding, and collections while all cash moves directly between chosen accounts.', 'Explore aethel.fi', AETHEL, 'aleph'),
  ],

  'pr_eb': 'Why "æmeth"',
  'pr_h2': 'One letter separates truth from a full stop.',
  'quote': 'In Prague folklore, inscribing אמת (emeth, "truth") awakens the clay guardian. Erase the first letter and מת remains: still clay, unable to move.',
  'name_p': f'We named {WORDMARK} (historically spelled Aemeth, written with the single ligature æ) after that rule. In our software, mathematical proof is that first letter. When every rule and approval verifies, trades clear and payments settle. If a proof is missing or altered, settlement stops automatically, regardless of who operates the network.',
  'laws': [
   ('We never hold your money or keys', 'Funds stay in your bank or regulated custodian. Our smart contracts hold zero pooled balances, and we never touch client signing keys.'),
   ('Privacy without trusting a single chipmaker', 'Sensitive positions and pricing stay confidential through distributed cryptography rather than a single vendor’s server chip.'),
   ('Built for the post-quantum era', 'Every signature, key exchange, and proof combines proven classical cryptography with NIST-standardized post-quantum protection.'),
  ],
  'src': [('Golem legend, Jewish Museum Berlin', 'https://www.jmberlin.de/en/golem-from-mysticism-to-minecraft'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': 'Erase the first letter', 'restore': 'Restore the letter',
  'state_on': 'Proof verified · Ready to settle', 'state_off': 'No proof · Settlement halted',

  'eng_eb': 'Work With Us',
  'eng_h2': 'Start with a practical pilot on test data.',
  'eng_p': 'Designed for corporate treasuries, payment service providers, credit insurers, and regulated custodians.',
  'tracks': [
   ('Pilot 01 · Modular Market Infrastructure', 'zkFMI Infrastructure Pilot', 'Test the module that matches your priority: private RFQ/CLOB trading, central clearing and DvP settlement, or a 60-day liquidity-saving netting pilot across Taurus, Sygnum, Fireblocks, or Safe test vaults.', 'View Pilots on zkfmi.com', ZK + '#pilot'),
   ('Pilot 02 · Recurring Receivables', 'Aethel Receivables Pilot', 'Test a complete receivable workflow across B2B contracts, payroll schedules, or B2C recurring payments using separate keys for credit approval, guarantees, funding, and sandbox settlement.', 'View Pilot on aethel.fi', AETHEL + '#pilot'),
  ],
  'gate_h3': 'Open Source & Pre-Audit Transparency',
  'gate_p': 'Our Rust and Solidity software is open-source, has no token, and never holds client funds or signing keys. All pilots run exclusively on anonymized data and testnets, and independent third-party security audits will be completed before any live funds move.',
  'eng_a': 'Explore zkFMI Pilots', 'eng_b': 'View on GitHub',

  'f_tag': f'{WORDMARK} (Aemeth) · Financial Infrastructure Studio',
  'f_note': f'{WORDMARK} builds zkFMI for modular financial market infrastructure and Aethel for recurring receivables financing. Open-source software with no token; client funds stay in your own vaults.',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': f'{WORDMARK} · 次世代の金融インフラ開発スタジオ',
  'description': f'{WORDMARK}（エメス）は、モジュール型の秘匿金融インフラ「zkFMI」と、B2B・給与・B2C の継続的な支払契約を資金化する「Aethel」を開発する金融ソフトウェアスタジオです。',
  'nav': [('pillars', 'プロダクト'), ('principle', '名前の由来'), ('engage', 'パイロット導入')],
  'nav_ext': [('zkFMI', ZK + 'ja/'), ('Aethel', AETHEL + 'ja/')],
  'eyebrow': f'{WORDMARK} · 金融インフラ開発スタジオ · aemeth.fi',
  'h1': '証明が成立したときだけ、決済が動く。',
  'lede': f'{WORDMARK}（エメス）は、銀行・事業会社・決済事業者が自社の口座やカストディに資金を置いたまま、秘匿取引・中央清算・同時受渡決済や、継続的な支払契約の債権化を行えるソフトウェアを開発しています。第三者に資金や秘密鍵を預けることなく、数学的な証明だけで安全に決済を完了させます。',
  'cta': 'zkFMI を見る', 'cta_href': ZK + 'ja/',
  'cta2': 'パイロット導入', 'cta2_href': '#engage',
  'hero_note': ['顧客資金の不保持', '耐量子セキュリティ', 'オープンソース', '独自トークンなし'],
  'glyph_cap': f'{WORDMARK[0]} · 消してはいけない先頭の一文字',

  'pil_eb': '2つのプロダクト',
  'pil_h2': '金融市場インフラと債権を支える、2つの基盤。',
  'pil_p': '単独でも組み合わせても導入でき、いずれの場合も資金は常に自社の口座やカストディにとどまります。',
  'pillars': [
   ('01 · モジュール型金融市場インフラ', 'zkFMI', '秘匿 RFQ・板取引、中央清算・証拠金管理、多資産の同時受渡（DvP）、業務ルール DSL、流動性節約型ネッティングという基幹金融インフラの機能をモジュールとして提供します。必要な機能だけを導入でき、資金と鍵は常に自社の口座やカストディにとどまります。', 'zkfmi.com を見る', ZK + 'ja/', ''),
   ('02 · 継続支払・債権ファイナンス', 'Aethel', 'B2B の取引先契約だけでなく、給与支払い・前払いや、家賃・サブスク・分割払いなどの B2C 定期支払契約まで、あらゆる継続支払を資金調達できる債権に変えます。審査・保証・資金供給・回収を別々の専門機関が分担し、既存の銀行口座やステーブルコイン口座間で直接決済します。', 'aethel.fi を見る', AETHEL + 'ja/', 'aleph'),
  ],

  'pr_eb': '「æmeth」の由来',
  'pr_h2': '一文字の証明が、決済を動かし、暴走を止める。',
  'quote': 'プラハの伝承では、粘土の守護者に「אמת（エメス＝真理）」と刻むと動き出し、先頭の一文字を消すと「מת（停止）」となってその場で動かなくなると語られます。',
  'name_p': '歴史的な綴りである Aemeth の先頭を合字「æ」で表した私たちの社名は、この原則に由来します。私たちのソフトウェアにおいて、先頭の一文字にあたるのが数学的な証明です。すべての条件と承認の証明が揃っているときだけ決済が進み、一つでも欠ければ運営者の判断に関わらず決済は自動的に止まります。',
  'laws': [
   ('資金も秘密鍵も、一切預かりません', '資金は常に自社の銀行口座やカストディアンにあります。共用口座への資金プールも秘密鍵の預託も不要です。'),
   ('特定の半導体メーカーに頼らない機密保護', '特定メーカー製サーバーチップの安全神話に依存せず、分散暗号とゼロ知識証明によって取引金額や条件の機密を守ります。'),
   ('量子コンピュータ時代を見据えた暗号設計', 'すべての署名・通信・証明に、実績ある現行暗号と米国 NIST 標準の耐量子暗号を組み合わせた保護を採用しています。'),
  ],
  'src': [('ゴーレム伝説（ベルリン・ユダヤ博物館）', 'https://www.jmberlin.de/en/golem-from-mysticism-to-minecraft'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': '先頭の一文字を消す', 'restore': '一文字を戻す',
  'state_on': '証明を確認 · 決済可能', 'state_off': '証明なし · 決済停止',

  'eng_eb': 'パイロット導入',
  'eng_h2': 'テストデータと検証環境から始める、2つのパイロット。',
  'eng_p': '事業会社・商社の財務部門、決済事業者（PSP）、取引信用保険・保証会社、カストディアンとの共同検証を受け付けています。',
  'tracks': [
   ('Pilot 01 · モジュール型金融市場インフラ', 'zkFMI インフラ検証パイロット', '秘匿取引・中央清算・DvP 決済のサンドボックス検証から、既存カストディ口座（Taurus・Sygnum・Fireblocks・Safe）を用いた 60 日間ネッティング検証まで、目的に応じて選択できます。', 'zkfmi.com でパイロットを見る', ZK + 'ja/#pilot'),
   ('Pilot 02 · 継続支払・債権ファイナンス', 'Aethel 債権ファイナンス検証', 'B2B 支払契約、給与支払い、B2C 定期支払をモデルに、与信審査・保証・資金供給・回収それぞれの担当鍵を分けてテスト環境で一連の決済を検証します。', 'aethel.fi でパイロットを見る', AETHEL + 'ja/#pilot'),
  ],
  'gate_h3': 'オープンソース公開と本番稼働前の第三者監査について',
  'gate_p': '当社のソフトウェアはオープンソース（Rust / Solidity）として公開されており、独自トークンを発行せず、顧客の資金や秘密鍵を預かることもありません。すべてのパイロットは匿名化データとテストネット上でのみ実施し、実際の資金を扱う本番稼働は独立した第三者機関によるセキュリティ監査の完了後に行います。',
  'eng_a': 'zkFMI パイロット案内', 'eng_b': 'GitHub を見る',

  'f_tag': f'{WORDMARK}（エメス）· 金融インフラ開発スタジオ',
  'f_note': f'{WORDMARK} はモジュール型金融市場インフラ zkFMI と継続支払・債権ファイナンス基盤 Aethel を開発しています。オープンソース・独自トークンなし・顧客資金の不保持を徹底しています。',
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
