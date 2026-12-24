# "Saan magre-report" directory (Taglish + English).
# Style rule: no "mga" before an English word that is already plural.
# Contacts checked December 11, 2026. Keep in step with CONTACTS in help.py.

def card(anchor, icon, name, what, rows):
    lis = "".join(f"<li>{r}</li>" for r in rows)
    return (f'<section class="dcard" id="{anchor}"><h3><span aria-hidden="true">{icon}</span> {name}</h3>'
            f'<p class="what">{what}</p><ul class="contacts">{lis}</ul></section>')

def tel(num, label=None):
    digits = "".join(c for c in num if c.isdigit() or c == "+")
    if digits.startswith("0") and len(digits) > 6:
        digits = "+63" + digits[1:]
    return f'<a class="tel" href="tel:{digits}">📞 {label or num}</a>'

def mail(addr):
    return f'<a href="mailto:{addr}">✉️ {addr}</a>'

def web(url, label):
    return f'<a href="{url}" rel="noopener">🌐 {label}</a>'

def build(lang):
    F = lang == "fil"
    t = (lambda fil, en: fil if F else en)
    police = "pulis" if F else "police"
    help_url = "/na-scam-ako" if F else "/en/scammed"

    cicc = f"""
<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><strong>CICC Inter-Agency Response Center</strong><br>
  <span class="note">{t("Ang national anti-scam hotline. Libre, 24/7, kasama ang weekends at holidays. Para sa text scam, phishing, investment scam, love scam, hacked account, online selling, at iba pa.",
                      "The national anti-scam hotline. Free, 24/7, weekends and holidays included. For text scams, phishing, investment scams, romance scams, hacked accounts, online selling and more.")}</span>
  <ul class="contacts tight" id="cicc">
    <li>{t("Kung hindi makatawag sa 1326:", "If 1326 won't connect:")} {tel("0947-714-7105")} (Smart) · {tel("0966-976-5971")} (Globe) · {tel("0991-481-4225")} (DITO)</li>
    <li>{web("https://cicc.gov.ph/report/", "cicc.gov.ph/report")} · {t("e-Report sa eGovPH app", "e-Report in the eGovPH app")}</li>
  </ul></div>
</div>"""

    money = [
        card("gcash", "🟦", "GCash",
             t("Nagpadala ng pera, na-hack, o nawala ang SIM o phone.", "Sent money, hacked account, or lost SIM or phone."),
             [t('Sa app: Help Center → i-chat si Gigi → "I want to report a scam"', 'In the app: Help Center → chat with Gigi → "I want to report a scam"'),
              tel("2882") + t(" (libre sa Globe at TM; 24/7 para sa scam, fraud, nawalang phone at unauthorized transaction)",
                              " (free from Globe and TM; 24/7 for scams, fraud, lost phones and unauthorized transactions)"),
              web("https://help.gcash.com", "help.gcash.com")]),
        card("maya", "🟩", "Maya",
             t("Nagpadala ng pera, na-hack, o nawala ang phone.", "Sent money, hacked account, or lost phone."),
             [t("Sa app: Help Center → Raise a ticket o Chat with an agent", "In the app: Help Center → Raise a ticket or Chat with an agent"),
              tel("(02) 8845-7788") + t(" (8 AM–7 PM araw-araw; puwede ring tumawag after hours para sa emergency gaya ng nanakaw na phone o unauthorized transaction)",
                                        " (8 AM–7 PM daily; you can also call after hours for emergencies such as a stolen phone or unauthorized transactions)")]),
        card("bangko" if F else "bank", "🏦", t("Ibang bangko at e-wallet", "Other banks and e-wallets"),
             t("Tawagan ang hotline sa likod ng card mo o nasa official app o website. Huwag gamitin ang number na galing sa text, chat o Google ad.",
               "Call the hotline on the back of your card or in the official app or website. Never use a number from a text, chat or Google ad."),
             [web("https://www.bsp.gov.ph/SitePages/InclusiveFinance/ConsumerAffairsDir.aspx",
                  t("Directory ng official consumer assistance channels (BSP)", "Directory of official consumer assistance channels (BSP)"))]),
        card("bsp", "🏛️", t("BSP Online Buddy (BOB)", "BSP Online Buddy (BOB)"),
             t("Kung hindi umaaksyon ang bangko o e-wallet sa report mo. I-report muna sa kanila bago dito.",
               "If your bank or e-wallet doesn't act on your report. Report to them first before coming here."),
             [web("https://www.bsp.gov.ph/", t("bsp.gov.ph (i-click ang BOB icon)", "bsp.gov.ph (click the BOB icon)")),
              web("https://m.me/BangkoSentralngPilipinas", "Messenger: Bangko Sentral ng Pilipinas"),
              t("BSP mobile app (BOB icon)", "BSP mobile app (BOB icon)"),
              mail("consumeraffairs@bsp.gov.ph")]),
    ]

    law = [
        card(police, "👮", "PNP Anti-Cybercrime Group (ACG)",
             t("Para mag-file ng complaint o kaso, lalo na kung may banta sa kaligtasan mo. Puwede ring pumunta sa pinakamalapit na police station.",
               "To file a complaint or case, especially if your safety is threatened. You can also go to the nearest police station."),
             [tel("(02) 8414-1560") + " · " + tel("0998-598-8116"),
              mail("messagecenter.acg@pnp.gov.ph"),
              web("https://acg.pnp.gov.ph/contact-us/", "acg.pnp.gov.ph"),
              t("Camp Crame, Quezon City, o ang Regional Anti-Cybercrime Unit sa probinsya ninyo",
                "Camp Crame, Quezon City, or the Regional Anti-Cybercrime Unit in your province")]),
        card("nbi", "🕵️", "NBI Cybercrime Division",
             t("Para sa malalaki o komplikadong kaso: malaking halaga, sindikato, hacking, o scam mula sa ibang bansa.",
               "For large or complex cases: large amounts, syndicates, hacking or scams from abroad."),
             [tel("(02) 8523-8231") + t(" (NBI hotline; hanapin ang Cybercrime Division)", " (NBI hotline; ask for the Cybercrime Division)"),
              mail("ccd@nbi.gov.ph"),
              t("O sa pinakamalapit na NBI regional office", "Or the nearest NBI regional office")]),
    ]

    kind = [
        card("sec", "📈", "SEC",
             t("Investment scam, \"double your money\", pyramiding, at lending o loan app na abusado o hindi rehistrado.",
               'Investment scams, "double your money", pyramiding, and abusive or unregistered lending or loan apps.'),
             [tel("1-4732", "1-4732 (1-4SEC)"), mail("epd@sec.gov.ph") + t(" (investment scam)", " (investment scams)"),
              web("https://www.sec.gov.ph", "sec.gov.ph")]),
        card("npc", "🔒", t("National Privacy Commission (NPC)", "National Privacy Commission (NPC)"),
             t("Kapag kinokontak o pinapahiya ng loan app ang contacts mo, o ginamit nang mali ang personal na impormasyon mo.",
               "When a loan app contacts or shames your contacts, or your personal information was misused."),
             [web("https://privacy.gov.ph", t("privacy.gov.ph (Filing a complaint)", "privacy.gov.ph (Filing a complaint)"))]),
        card("dti", "🛍️", "DTI",
             t("Online seller o tindahan na kilala ang pangalan o address pero hindi nagdeliver o nanloko. Kung hindi kilala ang seller, sa PNP o NBI dumiretso.",
               "An online seller or shop whose name or address is known but didn't deliver or cheated you. If the seller is unknown, go to the PNP or NBI instead."),
             [tel("1384", "1-384 (1-DTI)"), mail("consumercare@dti.gov.ph")]),
        card("arta", "📄", t("ARTA at 8888", "ARTA and 8888"),
             t("Fixer sa opisina ng gobyerno, o empleyadong humihingi ng dagdag na bayad para mapabilis ang papeles.",
               "A fixer at a government office, or an employee asking for extra money to speed up your papers."),
             [tel("12782", "1-ARTA (12782)"), mail("complaints@arta.gov.ph"), tel("8888"),
              f'<a href="{t("/papeles/", "/en/papers/")}">{t("Checklist ng papeles nang walang fixer", "Checklists for papers without a fixer")}</a>']),
    ]

    text = [
        card("text", "✉️", t("Text scam at spam", "Text scams and spam"),
             t("I-report ang text na may link o humihingi ng pera. I-screenshot muna, kasama ang number ng nagpadala at ang oras.",
               "Report texts with links or asking for money. Screenshot first, including the sender's number and the time."),
             [t("Globe at TM: ", "Globe and TM: ") + web("https://www.globe.com.ph/stop-spam", "globe.com.ph/stop-spam") + t(" o GlobeOne app → StopSpam", " or GlobeOne app → StopSpam"),
              "Smart, TNT: " + web("https://smart.com.ph/huliscam", "smart.com.ph/huliscam") + t(" o tumawag sa *888", " or call *888"),
              "NTC: " + web("https://ntc.gov.ph/text-spam-spam-report/", "ntc.gov.ph")]),
        card("fb", "👤", t("Na-hack na Facebook", "Hacked Facebook"),
             t("Para mabawi ang account. Sabihan din agad ang pamilya na huwag magpadala ng pera.",
               "To recover the account. Also warn your family right away not to send money."),
             [web("https://www.facebook.com/hacked", "facebook.com/hacked")]),
    ]

    return f"""
<div class="crumbs"><a href="{t('/', '/en/')}">Dunong Bantay</a> › {t('Saan magre-report', 'Where to report')}</div>
<article>
<h1>{t('Saan Magre-report ng Scam sa Pilipinas', 'Where to Report a Scam in the Philippines')}</h1>
<p class="lead">{t('Mas mabilis kumilos, mas malaki ang tsansang mapigilan ang pinsala. Narito ang official na mga hotline at paraan para mag-report.',
                   'The faster you act, the better the chance of limiting the damage. Here are the official hotlines and ways to report.')}</p>
<a class="sos" href="{help_url}"><strong>🆘 {t('Na-scam ka ngayon?', 'Just got scammed?')}</strong><span>{t('Sundin ang step-by-step na gagawin, ayon sa nangyari sa iyo →', 'Follow the step-by-step actions for what happened to you →')}</span></a>
<nav class="jump" aria-label="{t('Lumipat sa', 'Jump to')}">
<a href="#ewallet">{t('Bangko at e-wallet', 'Banks and e-wallets')}</a><a href="#{police}">{t('Pulis at NBI', 'Police and NBI')}</a><a href="#ayon" >{t('Ayon sa uri ng scam', 'By type of scam')}</a><a href="#text">{t('Text at Facebook', 'Texts and Facebook')}</a><a href="#ebidensya">{t('Ebidensya', 'Evidence')}</a>
</nav>
{cicc}
<h2 id="ewallet">1. {t('Bangko at e-wallet: unahin kung nawalan ka ng pera', 'Banks and e-wallets: go here first if you lost money')}</h2>
<p>{t('Sa ilalim ng Anti-Financial Account Scamming Act (RA 12010), puwedeng pansamantalang i-hold ng bangko o e-wallet ang perang pinagtatalunan habang bine-verify. Kaya i-report agad, bago pa mailabas ng scammer ang pera.',
      'Under the Anti-Financial Account Scamming Act (RA 12010), banks and e-wallets can temporarily hold disputed funds while the case is verified. So report right away, before the scammer can move the money.')}</p>
<div class="dgrid">{''.join(money)}</div>
<h2>2. {t('Pulis at NBI: para mag-file ng complaint o kaso', 'Police and NBI: to file a complaint or case')}</h2>
<div class="dgrid">{''.join(law)}</div>
<h2 id="ayon">3. {t('Ayon sa uri ng scam', 'By type of scam')}</h2>
<div class="dgrid">{''.join(kind)}</div>
<h2>4. {t('Text scam at hacked account', 'Text scams and hacked accounts')}</h2>
<div class="dgrid">{''.join(text)}</div>

<h2 id="ebidensya">{t('Ihanda ang ebidensya', 'Prepare your evidence')}</h2>
<ul>
<li>{t('Screenshots ng text o chat, kasama ang number o account ng nagpadala.', "Screenshots of the texts or chats, including the sender's number or account.")}</li>
<li>{t('Reference numbers at screenshots ng bawat bayad o transfer.', 'Reference numbers and screenshots of every payment or transfer.')}</li>
<li>{t('Pangalan at account number ng tumanggap ng pera.', 'The name and account number of whoever received the money.')}</li>
<li>{t('Link ng website o profile ng scammer.', "The link to the scammer's website or profile.")}</li>
<li>{t('Petsa at oras ng mga nangyari.', 'The dates and times of what happened.')}</li>
</ul>

<h2>{t('Mag-ingat sa "recovery scam"', 'Beware of "recovery scams"')}</h2>
<p>{t('Pagkatapos maloko, may mga account na mag-aalok na "ibabalik ang pera mo" kapalit ng bayad, o magpapanggap na taga-CICC, NBI, o PNP. <strong>Walang bayad ang pag-report sa gobyerno.</strong> Ang anumang humihingi ng bayad para "ma-recover" ang pera mo ay scam din.',
      'After you\'ve been scammed, some accounts will offer to "get your money back" for a fee, or pretend to be from the CICC, NBI or PNP. <strong>Reporting to the government is free.</strong> Anyone asking for payment to "recover" your money is also a scammer.')}</p>
<p class="note">{t('Huling na-check ang contact details: Disyembre 11, 2026. Kung may nagbago, sundin ang nasa official website ng ahensya o kompanya.',
                   "Contact details last checked: December 11, 2026. If anything has changed, follow what is on the agency's or company's official website.")}</p>
</article>
<div class="cta-box"><p><strong>{t('Gusto mong makilala ang iba pang scam?', 'Want to recognize other scams?')}</strong></p><a class="btn" href="{t('/gabay/', '/en/guides/')}">📖 {t('Basahin ang mga gabay', 'Read the guides')}</a></div>
"""
