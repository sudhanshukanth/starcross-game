"""Builds the Starcross website. Edit BASE when the custom domain is ready, then run: python3 tools/build.py"""
import os, datetime
BASE = os.environ.get("SITE_BASE", "https://sudhanshukanth.github.io/starcross-game")
EMAIL = "sud_kan2004@yahoo.com"
PLAY = "https://play.google.com/store/apps/details?id=com.starcross.puzzle"
UPDATED = "17 December 2026"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV = [("index.html", "Home"), ("how-to-play.html", "How to play"), ("support.html", "Support"), ("privacy.html", "Privacy")]

def page(name, title, desc, body, extra_head=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == name else ""}{" class=keep" if h == "index.html" else ""}>{t}</a>' for h, t in NAV if h != "index.html")
    url = f"{BASE}/" if name == "index.html" else f"{BASE}/{name}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#10163f">
<link rel="icon" type="image/png" href="assets/icon-512.png">
<link rel="apple-touch-icon" href="assets/icon-512.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Starcross">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="assets/site.css">
{extra_head}</head>
<body>
<div class="wrap">
<header class="top"><a class="brand" href="index.html"><img src="assets/icon-512.png" alt="" width="36" height="36">STARCROSS</a><nav>{nav}</nav></header>
</div>
<main>
{body}
</main>
<footer><div class="wrap"><div><a href="index.html">Home</a><a href="how-to-play.html">How to play</a><a href="support.html">Support</a><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms</a></div><div>© 2026 Sudhanshu Kanth · <a href="mailto:{EMAIL}">{EMAIL}</a></div></div></footer>
</body>
</html>
"""

def write(name, html):
    open(os.path.join(ROOT, name), "w").write(html)

ld_app = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":["VideoGame","MobileApplication"],"name":"Starcross","alternateName":"Starcross: Star Logic Puzzle","description":"A calm logic puzzle under the stars. Place one star in every row, every column and every coloured constellation, without letting any two stars touch.","applicationCategory":"GameApplication","genre":["Puzzle","Logic"],"operatingSystem":"Android 8.0 or later","gamePlatform":"Android","inLanguage":"en","url":"{BASE}/","image":"{BASE}/assets/icon-512.png","screenshot":"{BASE}/assets/shot-1.png","installUrl":"{PLAY}","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"author":{{"@type":"Person","name":"Sudhanshu Kanth"}}}}
</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
{{"@type":"Question","name":"Is Starcross free?","acceptedAnswer":{{"@type":"Answer","text":"Yes. Starcross is free to play. It shows occasional ads between puzzles, never during one, and a single purchase removes them."}}}},
{{"@type":"Question","name":"Does Starcross work offline?","acceptedAnswer":{{"@type":"Answer","text":"Yes. Every puzzle is built on your phone, so you can play without a connection. Ads and purchases need a connection."}}}},
{{"@type":"Question","name":"Is every puzzle solvable without guessing?","acceptedAnswer":{{"@type":"Answer","text":"Yes. Every sky has exactly one solution, and it can always be reached by logic alone."}}}},
{{"@type":"Question","name":"How is Starcross different from other star battle puzzles?","acceptedAnswer":{{"@type":"Answer","text":"Starcross wraps the classic one-star star battle rules in a calm night sky: solved boards become constellations in your atlas, and there are daily, zen, rush and hardcore modes, a gentle tutorial, and a light dawn theme."}}}}
]}}
</script>
"""

index = f"""<div class="wrap">
<div class="hero">
<div>
<h1>Starcross<br><em>a calm logic puzzle under the stars</em></h1>
<p class="lead">Place one star in every row, every column and every coloured constellation. Stars may never touch, not even at the corners. Simple rules, deep logic, and a night sky that fills with constellations as you play.</p>
<div class="cta"><a class="btn" href="{PLAY}">★ Get it on Google Play</a><a class="btn ghost" href="how-to-play.html">How to play</a></div>
<p class="note">Free for Android · Plays offline · No account needed</p>
</div>
<div class="phone"><img src="assets/shot-1.png" alt="The Starcross home screen with the Journey level card" width="540" height="1170"></div>
</div>
</div>
<section><div class="wrap">
<h2>A logic puzzle that feels like stargazing</h2>
<p class="lead">Starcross is a star battle puzzle game made to be calm. No timers you can't turn off, no lives, no pressure: just a clean grid, a soft soundtrack and the quiet click of a solution falling into place.</p>
<div class="grid">
<div class="card"><span class="ico">✦</span><h3>Hundreds of handcrafted-feeling skies</h3><p>Every puzzle has exactly one solution and can be solved by pure logic, from gentle 4×4 starters to fiendish 10×10 boards.</p></div>
<div class="card"><span class="ico">☾</span><h3>Daily Sky</h3><p>One new sky each day, the same for everyone. Keep your streak going and compare times with friends.</p></div>
<div class="card"><span class="ico">❀</span><h3>Zen mode</h3><p>No clock, no rush. Pick an easy, medium or hard pace and solve endless skies at your own speed.</p></div>
<div class="card"><span class="ico">⚡</span><h3>Rush and Hardcore</h3><p>Race through small skies against three minutes, or play with no marks and only one mistake allowed.</p></div>
<div class="card"><span class="ico">✧</span><h3>Your own star atlas</h3><p>Every solved board becomes a named constellation you can revisit, replay and share.</p></div>
<div class="card"><span class="ico">☀</span><h3>Night and dawn</h3><p>A deep night sky, or unlock a bright dawn theme with vivid tiles. A colour-blind friendly mode adds patterns too.</p></div>
</div>
</div></section>
<section><div class="wrap">
<h2>Screenshots</h2>
<div class="shots">
<img src="assets/shot-2.png" alt="A Starcross puzzle in progress" loading="lazy" width="540" height="1170">
<img src="assets/shot-3.png" alt="The constellation complete card after solving a sky" loading="lazy" width="540" height="1170">
<img src="assets/shot-4.png" alt="A solved sky turning into a constellation" loading="lazy" width="540" height="1170">
<img src="assets/shot-5.png" alt="The quick tutorial" loading="lazy" width="540" height="1170">
</div>
</div></section>
<section><div class="wrap">
<h2>Questions</h2>
<details><summary>Is Starcross free?</summary><p>Yes. It shows an occasional ad between puzzles, never during one. A single purchase removes them, and you can buy extra hints if you want them.</p></details>
<details><summary>Does it work offline?</summary><p>Yes. Every puzzle is built on your phone, so you can play anywhere. Ads and purchases need a connection.</p></details>
<details><summary>Will I ever need to guess?</summary><p>Never. Each sky has exactly one solution that logic alone can reach. If you get stuck, a hint shows you the next deduction and explains why.</p></details>
<details><summary>What are the rules again?</summary><p>One star in every row, every column and every coloured constellation, and no two stars may touch, even diagonally. <a href="how-to-play.html">Full guide and strategy tips</a>.</p></details>
</div></section>
"""
write("index.html", page("index.html", "Starcross: a calm star logic puzzle for Android", "Starcross is a free, calm logic puzzle for Android. Place one star in every row, column and constellation without letting stars touch. Daily skies, zen mode and more.", index, ld_app))

howto = f"""<div class="wrap doc">
<h1>How to play Starcross</h1>
<p class="lead">Starcross is a star battle puzzle: a grid split into coloured constellations, and a handful of simple rules. Here is everything you need, plus the tricks experienced players use.</p>
<h2>The rules</h2>
<ol class="rules">
<li><strong>One star in every row.</strong> Each horizontal line of the grid holds exactly one star.</li>
<li><strong>One star in every column.</strong> Each vertical line holds exactly one star too.</li>
<li><strong>One star in every constellation.</strong> Each coloured region gets exactly one star.</li>
<li><strong>Stars never touch.</strong> Not side by side, and not at the corners either.</li>
</ol>
<h2>Controls</h2>
<ul>
<li>Tap a cell once to cross it out: you're saying "no star can go here".</li>
<li>Tap again to place a star. Tap a third time to clear the cell.</li>
<li>Drag your finger across cells to cross out several at once.</li>
<li>With auto-mark on, the game crosses out cells a new star rules out, so you can focus on the thinking.</li>
</ul>
<h2>Strategy tips</h2>
<h3>1. Start with the smallest constellation</h3>
<p>A constellation of one cell must hold a star. A constellation of two or three cells has few choices, and often every choice rules out the same neighbours, which you can cross out straight away.</p>
<h3>2. Look for constellations trapped in one row or column</h3>
<p>If a whole constellation sits inside a single row, that row's star belongs to the constellation, so every other cell in the row can be crossed out. The same is true for columns.</p>
<h3>3. Count blocks of rows</h3>
<p>If two constellations sit entirely inside the same two rows, those two rows' stars are used up by them. Cross out every other cell in those rows. This works for any number: three constellations in three columns, and so on.</p>
<h3>4. Use the touching rule</h3>
<p>Some cells would knock out every option for a neighbouring constellation if a star went there. Those cells can never hold a star.</p>
<h3>5. Stuck? Ask for a hint</h3>
<p>A hint doesn't just place a star: it highlights the cells involved and tells you which rule leads there, so you learn the pattern for next time.</p>
<h2>Modes</h2>
<table>
<tr><th>Journey</th><td>The main path, from 4×4 skies up to 10×10, getting gently harder as you go. Every solved sky joins your atlas.</td></tr>
<tr><th>Daily Sky</th><td>One sky a day, the same for everyone. Keep a streak.</td></tr>
<tr><th>Zen</th><td>No clock. Choose an easy, medium or hard pace and play endless skies.</td></tr>
<tr><th>Rush</th><td>Solve as many small skies as you can in three minutes.</td></tr>
<tr><th>Hardcore</th><td>No crosses allowed and only one mistake. For confident solvers.</td></tr>
</table>
<p><a class="btn" href="{PLAY}">★ Get Starcross on Google Play</a></p>
</div>
"""
ld_howto = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"HowTo","name":"How to play Starcross","step":[
{"@type":"HowToStep","text":"Place exactly one star in every row."},
{"@type":"HowToStep","text":"Place exactly one star in every column."},
{"@type":"HowToStep","text":"Place exactly one star in every coloured constellation."},
{"@type":"HowToStep","text":"Make sure no two stars touch, not even diagonally."}]}
</script>
"""
write("how-to-play.html", page("how-to-play.html", "How to play Starcross: rules and star battle strategy tips", "Learn the four rules of Starcross, the star battle logic puzzle, plus strategy tips for solving every sky without guessing.", howto, ld_howto))

support = f"""<div class="wrap doc">
<h1>Support</h1>
<p class="lead">Something not working, an idea, or a puzzle you think is wrong? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. I read every message.</p>
<h2>Sending a problem report</h2>
<p>In the game, open <strong>Settings → Report a problem</strong>. It opens a message with your phone model, Android version and a short log of recent game events (no personal details), which helps me find the cause quickly. You can read it and choose whether to send it.</p>
<h2>Common questions</h2>
<details><summary>I bought "Remove ads" but still see ads</summary><p>Purchases are restored automatically each time the game opens while connected to the internet, as long as your phone uses the same Google account you bought with. Close and reopen the game once. If ads still show, email me with the order number from your Google Play receipt.</p></details>
<details><summary>I got a new phone. Can I keep my progress?</summary><p>Progress is stored on your phone and is included in Android's own device backup, which restores it when you set up a new phone from that backup. Purchases are tied to your Google account and can always be restored.</p></details>
<details><summary>How do I unlock the dawn theme?</summary><p>Dawn opens once you've earned 100 stardust in total, by solving skies. Spending stardust doesn't count against it.</p></details>
<details><summary>How do I get a refund?</summary><p>Purchases are handled by Google Play. You can request a refund through Google Play's order history, or email me and I'll help.</p></details>
<details><summary>How do I delete my data?</summary><p>See <a href="privacy.html#delete">how to delete your data</a> in the privacy policy. Uninstalling the game removes everything it keeps on your phone.</p></details>
</div>
"""
write("support.html", page("support.html", "Starcross support and contact", "Get help with Starcross, the star logic puzzle for Android: contact, problem reports, purchases and progress.", support))

privacy = f"""<div class="wrap doc">
<h1>Privacy policy</h1>
<p class="meta">Starcross (Android app com.starcross.puzzle) · Last updated {UPDATED}</p>
<p>Starcross is a puzzle game made by Sudhanshu Kanth ("I", "me"). This policy explains what information the game handles, why, and the choices you have. The short version: the game itself has no accounts and sends nothing about you to me. Your progress stays on your phone. The ads, purchases and optional Google Play Games sign-in are provided by Google, which handles some data as described below.</p>

<h2>Information kept on your phone</h2>
<p>The game stores your progress, settings, best times, stardust, hints, puzzle atlas and a short rolling log of game events (for example "level 12 solved in 83 seconds") and any crash report, only on your device. This information is not uploaded to me or to any server I run. It may be included in Android's own device backup if you have backups turned on, which is handled by Google under your Google account settings.</p>

<h2>Information handled by Google services</h2>
<table>
<tr><th>Service</th><th>What it does</th><th>Data involved</th></tr>
<tr><td>Google AdMob</td><td>Shows ads between puzzles and optional rewarded ads for free hints.</td><td>Device and advertising identifiers, IP address, approximate location derived from it, device and app information, and ad interactions. Used for showing ads, measuring them, preventing fraud and, where you allow it, personalising ads.</td></tr>
<tr><td>Google Play Billing</td><td>Processes in-app purchases (removing ads, hint packs).</td><td>Purchase details are handled by Google Play. I receive no payment card details; the game only learns which items you own.</td></tr>
<tr><td>Google Play Games Services (optional)</td><td>Lets you sign in to Play Games for your player profile.</td><td>Your Play Games player ID and display name, handled by Google.</td></tr>
</table>
<p>These services are governed by Google's own policies: <a href="https://policies.google.com/privacy">Google Privacy Policy</a> and <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a>.</p>

<h2>Ad consent and your choices</h2>
<ul>
<li>If you are in the European Economic Area, the UK or Switzerland, the game asks for your consent through Google's consent form before ads can use personal data. You can change your choice at any time from <strong>Settings → Privacy choices</strong> in the game.</li>
<li>On any Android phone you can reset or delete your advertising ID, or opt out of ad personalisation, in your phone's <strong>Settings → Privacy → Ads</strong>.</li>
<li>Buying "Remove ads" stops ads between puzzles. Rewarded ads only play when you choose to watch one.</li>
</ul>

<h2>Problem reports and email</h2>
<p>If you choose <strong>Report a problem</strong>, the game prepares a message containing your app version, Android version, phone model, the recent game event log and any crash report. Nothing is sent unless you send it yourself, with the app you choose. If you email me, I receive your email address and whatever you write, and use it only to reply and fix problems. I don't sell it or share it, and I delete support emails when they are no longer needed.</p>

<h2>Notifications and permissions</h2>
<p>The game asks for permission to show notifications only if you turn on the daily reminder, and it uses vibration for light feedback, which you can turn off. It does not access your contacts, photos, files, camera, microphone or precise location.</p>

<h2>Children</h2>
<p>Starcross is not directed at children under 13, and I do not knowingly collect personal information from children. If you believe a child has sent me personal information, email me and I will delete it.</p>

<h2>Security and retention</h2>
<p>Data on your phone stays until you clear the app's data or uninstall it. Data handled by Google is kept according to Google's policies. Connections made by Google's services are encrypted in transit.</p>

<h2 id="delete">Deleting your data</h2>
<ul>
<li>To delete everything the game keeps on your phone, clear the app's storage (<strong>Android Settings → Apps → Starcross → Storage → Clear storage</strong>) or uninstall it.</li>
<li>To delete your Play Games profile data, use your Google account's Play Games settings.</li>
<li>To delete any emails you have sent me, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</li>
</ul>

<h2>Your rights</h2>
<p>Depending on where you live (for example under the GDPR or the CCPA) you may have the right to access, correct or delete personal information, and to object to its use. Because the game keeps your data on your own phone, you control it directly. For anything else, email me and I will respond within 30 days. I do not sell personal information.</p>

<h2>Changes</h2>
<p>If this policy changes, the new version will be posted on this page with a new date.</p>

<h2>Contact</h2>
<p>Sudhanshu Kanth · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
"""
write("privacy.html", page("privacy.html", "Starcross privacy policy", "How the Starcross puzzle game handles your information: progress stays on your phone; ads, purchases and Play Games are provided by Google.", privacy))

terms = f"""<div class="wrap doc">
<h1>Terms of use</h1>
<p class="meta">Last updated {UPDATED}</p>
<p>By downloading or playing Starcross you agree to these terms. If you don't agree, please don't use the game.</p>
<h2>Using the game</h2>
<p>I grant you a personal, non-exclusive, non-transferable licence to use Starcross on devices you own or control, for your own non-commercial entertainment. Please don't copy, modify, resell or reverse-engineer the game, or use it in a way that breaks the law or Google Play's terms.</p>
<h2>Purchases</h2>
<p>In-app purchases are sold through Google Play and are subject to the Google Play Terms of Service and refund policies. "Remove ads", skies, star styles and the supporter pack are one-time purchases you keep. Hint packs are used up as you play. Virtual items have no cash value and can't be exchanged for money, and aren't refundable except where the law or Google Play's policy requires it.</p>
<h2>Ads</h2>
<p>The free game is supported by ads served by Google AdMob. I'm not responsible for the content of third-party ads or the websites they link to.</p>
<h2>Your content</h2>
<p>Challenge codes and share images you create are yours to share however you like.</p>
<h2>No warranty</h2>
<p>The game is provided "as is". I work hard to keep it fun and bug-free, but I can't promise it will always be available, uninterrupted or error-free, or that progress can never be lost.</p>
<h2>Limitation of liability</h2>
<p>To the fullest extent the law allows, I'm not liable for any indirect or consequential loss arising from your use of the game. Nothing in these terms limits rights you have under consumer law that can't be excluded.</p>
<h2>Changes and ending</h2>
<p>I may update the game or these terms. If the terms change, the new version will be posted here. You can stop using the game at any time by uninstalling it.</p>
<h2>Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
"""
write("terms.html", page("terms.html", "Starcross terms of use", "The terms of use for Starcross, the star logic puzzle game for Android.", terms))

notfound = """<div class="wrap doc" style="text-align:center;padding-top:80px"><h1>Lost among the stars</h1><p class="lead" style="margin:0 auto">This page isn't on the map.</p><p style="margin-top:28px"><a class="btn" href="index.html">Back to Starcross</a></p></div>"""
write("404.html", page("404.html", "Page not found · Starcross", "This page could not be found.", notfound).replace('href="assets/', f'href="{BASE}/assets/').replace('src="assets/', f'src="{BASE}/assets/').replace('href="index.html"', f'href="{BASE}/"'))

today = datetime.date.today().isoformat()
urls = ["", "how-to-play.html", "support.html", "privacy.html", "terms.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}/{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print("built for", BASE)
