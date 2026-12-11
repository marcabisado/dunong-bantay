# "Na-scam ako, ano'ng gagawin?" — step-by-step help by situation (Taglish + English).
# Style rule: no "mga" before an English word that is already plural.
# Contacts were checked against official or news sources in December 2026.
# When a number changes, update CONTACTS here and the directory in build.py.

CONTACTS = {
    "gcash": {
        "fil": 'GCash: sa app, buksan ang Help Center at i-chat si Gigi ("I want to report a scam"), o tumawag sa <a href="tel:2882">2882</a> (24/7 para sa scam at unauthorized transaction).',
        "en": 'GCash: in the app, open the Help Center and chat with Gigi ("I want to report a scam"), or call <a href="tel:2882">2882</a> (24/7 for scams and unauthorized transactions).',
    },
    "maya": {
        "fil": 'Maya: sa app, buksan ang Help Center, o tumawag sa <a href="tel:+63288457788">(02) 8845-7788</a>.',
        "en": 'Maya: in the app, open the Help Center, or call <a href="tel:+63288457788">(02) 8845-7788</a>.',
    },
    "bank": {
        "fil": 'Bangko: tawagan ang hotline na nakasulat sa likod ng card mo o nasa official app o website ng bangko.',
        "en": "Bank: call the hotline printed on the back of your card or shown in the bank's official app or website.",
    },
}

def wallets(lang):
    return "<ul class=\"sub\">" + "".join(f"<li>{CONTACTS[k][lang]}</li>" for k in ("gcash", "maya", "bank")) + "</ul>"

SITUATIONS = [
dict(id="pera", icon="💸",
fil=dict(
    label="Nagpadala ako ng pera sa scammer",
    hint="GCash, Maya, bank transfer, o remittance",
    now=[
        "<strong>I-report agad sa e-wallet o bangko na ginamit mo.</strong> Ito ang pinakamahalaga. Bawat minuto ay mahalaga." + wallets("fil"),
        "Sabihin na <strong>scam</strong> ito, at hilingin na makipag-ugnayan sila sa bangko o e-wallet ng tumanggap para <strong>ma-hold ang pera</strong>. Sa ilalim ng Anti-Financial Account Scamming Act (RA 12010), puwedeng pansamantalang i-hold ang perang pinagtatalunan habang bine-verify. Mas maaga ang report, mas malaki ang tsansang nandoon pa ang pera.",
        "Isulat ang <strong>ticket o reference number</strong> ng report mo.",
    ],
    today=[
        'Tumawag sa <a href="tel:1326"><strong>1326</strong></a> (CICC, libre at 24/7), o mag-report sa <a href="https://cicc.gov.ph/report/" rel="noopener">cicc.gov.ph/report</a> o sa e-Report ng eGovPH app.',
        "Ihanda ang ebidensya (tingnan ang listahan sa ibaba), lalo na ang pangalan at account number ng tumanggap.",
        'Kung gusto mong magsampa ng kaso, pumunta sa <a href="/saan-magreport#pulis">PNP Anti-Cybercrime Group o NBI</a>.',
        'Kung walang aksyon ang bangko o e-wallet, i-report sila sa <a href="/saan-magreport#bsp">BSP Online Buddy (BOB)</a>.',
    ]),
en=dict(
    label="I sent money to a scammer",
    hint="GCash, Maya, bank transfer or remittance",
    now=[
        "<strong>Report it right away to the e-wallet or bank you used.</strong> This matters most. Every minute counts." + wallets("en"),
        "Say it is a <strong>scam</strong>, and ask them to contact the receiving bank or e-wallet so the <strong>money can be held</strong>. Under the Anti-Financial Account Scamming Act (RA 12010), disputed funds can be temporarily held while the case is verified. The sooner you report, the better the chance the money is still there.",
        "Write down the <strong>ticket or reference number</strong> of your report.",
    ],
    today=[
        'Call <a href="tel:1326"><strong>1326</strong></a> (CICC, free and 24/7), or report at <a href="https://cicc.gov.ph/report/" rel="noopener">cicc.gov.ph/report</a> or through e-Report in the eGovPH app.',
        "Gather your evidence (see the list below), especially the receiver's name and account number.",
        'If you want to file a case, go to the <a href="/en/report#police">PNP Anti-Cybercrime Group or NBI</a>.',
        'If the bank or e-wallet does not act, report them to <a href="/en/report#bsp">BSP Online Buddy (BOB)</a>.',
    ])),

dict(id="otp", icon="🔑",
fil=dict(
    label="Naibigay ko ang OTP, MPIN o password",
    hint="Sa text, tawag, chat, o pekeng website",
    now=[
        "<strong>Buksan ang official app at palitan agad ang MPIN o password.</strong> Kung hindi ka na makapasok, tumawag agad para ma-lock ang account." + wallets("fil"),
        "Tingnan ang transaction history. Kung may pera nang nailabas na hindi ikaw ang gumawa, sundin din ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
        "Kung sinabi mo rin ang password na ginagamit mo sa ibang account (email, Facebook), palitan din iyon ngayon.",
    ],
    today=[
        "Buksan ang security settings ng app at i-on ang dagdag na proteksyon na mayroon ito, gaya ng in-app OTP o two-factor authentication.",
        'Tumawag sa <a href="tel:1326"><strong>1326</strong></a> para mai-report ang number o link na ginamit ng scammer.',
        "Bantayan ang account mo sa susunod na mga araw.",
    ]),
en=dict(
    label="I gave away my OTP, MPIN or password",
    hint="By text, call, chat or a fake website",
    now=[
        "<strong>Open the official app and change your MPIN or password right away.</strong> If you can no longer log in, call right away to have the account locked." + wallets("en"),
        'Check your transaction history. If money left your account that you did not send, also follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
        "If you also gave away a password you use on other accounts (email, Facebook), change it there too, now.",
    ],
    today=[
        "Open the app's security settings and turn on any extra protection it offers, such as in-app OTP or two-factor authentication.",
        'Call <a href="tel:1326"><strong>1326</strong></a> to report the number or link the scammer used.',
        "Keep an eye on your account over the next few days.",
    ])),

dict(id="link", icon="🔗",
fil=dict(
    label="Nag-click ako ng link at nag-type ng detalye",
    hint="Pekeng login page, form, o \"claim your prize\"",
    now=[
        "<strong>Kung nag-type ka ng login</strong> (number, MPIN, password): sundin ang <a href=\"#otp\" data-go=\"otp\">\"Naibigay ko ang OTP, MPIN o password\"</a>.",
        "<strong>Kung nag-type ka ng card number o CVV</strong>: sundin ang <a href=\"#card\" data-go=\"card\">\"Naibigay ko ang card details\"</a>.",
        "<strong>Kung nag-download ka ng app o file</strong> mula sa link: sundin ang <a href=\"#phone\" data-go=\"phone\">\"Pinag-install ako ng app\"</a>.",
        "Kung binuksan mo lang ang link at wala kang tinype o dinownload, isara ang page. Huwag nang balikan.",
    ],
    today=[
        "I-report ang text na may link sa telco mo (tingnan ang <a href=\"/saan-magreport#text\">text scam reporting</a>) o sa <a href=\"tel:1326\">1326</a>.",
        "Bantayan ang account mo sa susunod na mga araw.",
    ]),
en=dict(
    label="I clicked a link and typed in my details",
    hint='Fake login page, form or "claim your prize"',
    now=[
        '<strong>If you typed in a login</strong> (number, MPIN, password): follow <a href="#otp" data-go="otp">"I gave away my OTP, MPIN or password"</a>.',
        '<strong>If you typed in a card number or CVV</strong>: follow <a href="#card" data-go="card">"I gave away my card details"</a>.',
        '<strong>If you downloaded an app or file</strong> from the link: follow <a href="#phone" data-go="phone">"I was asked to install an app"</a>.',
        "If you only opened the link and didn't type or download anything, close the page and don't go back.",
    ],
    today=[
        'Report the text with the link to your telco (see <a href="/en/report#text">text scam reporting</a>) or to <a href="tel:1326">1326</a>.',
        "Keep an eye on your accounts over the next few days.",
    ])),

dict(id="card", icon="💳",
fil=dict(
    label="Naibigay ko ang credit o debit card details",
    hint="Card number, expiry, CVV, o OTP ng card",
    now=[
        "<strong>Tawagan agad ang bangko</strong> gamit ang number sa likod ng card. Ipa-block ang card at i-dispute ang anumang charge na hindi ikaw ang gumawa.",
        "Kung may lock o freeze ng card sa app ng bangko mo, gamitin ito habang naghihintay sa hotline.",
    ],
    today=[
        "Humingi ng bagong card.",
        "Bantayan ang statement mo sa susunod na mga linggo.",
        'Tumawag sa <a href="tel:1326"><strong>1326</strong></a> para mai-report ang scam.',
    ]),
en=dict(
    label="I gave away my credit or debit card details",
    hint="Card number, expiry, CVV or the card's OTP",
    now=[
        "<strong>Call your bank right away</strong> using the number on the back of the card. Have the card blocked and dispute any charge you didn't make.",
        "If your bank's app lets you lock or freeze the card, do that while you wait on the hotline.",
    ],
    today=[
        "Ask for a replacement card.",
        "Watch your statement over the next few weeks.",
        'Call <a href="tel:1326"><strong>1326</strong></a> to report the scam.',
    ])),

dict(id="phone", icon="📱",
fil=dict(
    label="Pinag-install ako ng app o pinakontrol ang phone ko",
    hint="APK, screen sharing, o \"remote assistance\"",
    now=[
        "<strong>I-on ang airplane mode</strong> o patayin ang Wi-Fi at data ng phone na iyon.",
        "Gamit ang <strong>ibang phone o computer</strong>, palitan ang password ng e-wallet, bangko at email mo, at tumawag para ma-lock ang account." + wallets("fil"),
    ],
    today=[
        "I-uninstall ang app na pinainstall sa iyo. Kung hindi mo matanggal o hindi ka sigurado, i-backup ang photos at contacts, at i-factory reset ang phone.",
        "Kung may nailabas nang pera, sundin din ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
        'Tumawag sa <a href="tel:1326"><strong>1326</strong></a>.',
    ]),
en=dict(
    label="I was asked to install an app or let someone control my phone",
    hint='APK file, screen sharing or "remote assistance"',
    now=[
        "<strong>Turn on airplane mode</strong> or switch off Wi-Fi and data on that phone.",
        "Using <strong>another phone or computer</strong>, change the passwords of your e-wallet, bank and email, and call to have the accounts locked." + wallets("en"),
    ],
    today=[
        "Uninstall the app you were told to install. If you can't remove it or aren't sure, back up your photos and contacts and factory-reset the phone.",
        'If money already left your account, also follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
        'Call <a href="tel:1326"><strong>1326</strong></a>.',
    ])),

dict(id="fb", icon="👤",
fil=dict(
    label="Na-hack ang Facebook o Messenger ko",
    hint="O may nagpapanggap na ako para manghingi ng pera",
    now=[
        "<strong>Sabihan agad ang pamilya at kaibigan</strong> sa text o ibang app: huwag magpadala ng pera kahit \"ikaw\" ang humihingi.",
        'Pumunta sa <a href="https://www.facebook.com/hacked" rel="noopener">facebook.com/hacked</a> para mabawi ang account. Kung nakakapasok ka pa, palitan ang password, i-log out ang lahat ng ibang device, at i-on ang two-factor authentication.',
    ],
    today=[
        "Palitan din ang password ng email na naka-link sa Facebook mo.",
        "Kung may nagpadala na ng pera sa scammer, ipasundan sa kanila ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
        'Tumawag sa <a href="tel:1326"><strong>1326</strong></a>.',
    ]),
en=dict(
    label="My Facebook or Messenger was hacked",
    hint="Or someone is pretending to be me to ask for money",
    now=[
        '<strong>Warn your family and friends right away</strong> by text or another app: don\'t send money even if "you" are the one asking.',
        'Go to <a href="https://www.facebook.com/hacked" rel="noopener">facebook.com/hacked</a> to recover the account. If you can still log in, change the password, log out all other devices and turn on two-factor authentication.',
    ],
    today=[
        "Also change the password of the email linked to your Facebook.",
        'If someone already sent money to the scammer, have them follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
        'Call <a href="tel:1326"><strong>1326</strong></a>.',
    ])),

dict(id="sim", icon="📵",
fil=dict(
    label="Nawala ang phone ko o biglang nawalan ng signal ang SIM",
    hint="Baka nanakaw ang phone o nailipat ang SIM mo",
    now=[
        "Gamit ang ibang phone, <strong>tawagan ang telco mo</strong> (official hotline o store) para ma-block ang SIM.",
        "<strong>Tawagan ang e-wallet at bangko</strong> para ma-lock ang account habang wala sa iyo ang SIM. Puwedeng i-report ang nawalang SIM o phone sa GCash at Maya." + wallets("fil"),
    ],
    today=[
        "Pumunta sa store ng telco para sa SIM replacement.",
        "Palitan ang password ng email at social media mo.",
        "Kung may nailabas nang pera, sundin ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
    ]),
en=dict(
    label="I lost my phone or my SIM suddenly lost signal",
    hint="Your phone may be stolen or your SIM moved",
    now=[
        "Using another phone, <strong>call your telco</strong> (official hotline or store) to block the SIM.",
        "<strong>Call your e-wallet and bank</strong> to have the accounts locked while the SIM isn't with you. GCash and Maya accept reports of a lost SIM or phone." + wallets("en"),
    ],
    today=[
        "Go to your telco's store for a SIM replacement.",
        "Change the passwords of your email and social media.",
        'If money already left your account, follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
    ])),

dict(id="loan", icon="📞",
fil=dict(
    label="Hina-harass ako o ang contacts ko ng loan app",
    hint="Pagbabanta, pamamahiya, o tawag sa contacts mo",
    now=[
        "<strong>I-screenshot ang lahat</strong>: banta, mensahe sa contacts mo, at number na ginagamit nila. Hilingin sa contacts mo na i-screenshot din bago burahin.",
        "Sabihan ang contacts mo na huwag pansinin at huwag magbayad.",
        "Kung may utang ka talaga, magbayad lang sa <strong>official na payment channel ng app</strong>, hindi sa personal na account ng nagpapadala ng mensahe.",
        "Kung pinagbayad ka muna bago ma-release ang loan, scam iyon. Sundin ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
    ],
    today=[
        'I-report ang lending app sa <a href="/saan-magreport#sec">SEC</a> (hotline <a href="tel:14732">1-4732</a>).',
        'Para sa pagkontak at pamamahiya sa contacts mo, puwedeng mag-file ng complaint sa <a href="/saan-magreport#npc">National Privacy Commission</a>.',
        'Para sa banta sa buhay o kaligtasan, i-report sa pulis o sa <a href="/saan-magreport#pulis">PNP Anti-Cybercrime Group</a>.',
    ]),
en=dict(
    label="A loan app is harassing me or my contacts",
    hint="Threats, shaming or calls to your contacts",
    now=[
        "<strong>Screenshot everything</strong>: threats, messages sent to your contacts and the numbers they use. Ask your contacts to screenshot too before deleting.",
        "Tell your contacts to ignore the messages and not to pay.",
        "If you really owe money, pay only through the <strong>app's official payment channel</strong>, never to the personal account of whoever is messaging you.",
        'If you were asked to pay before the loan was released, that is a scam. Follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
    ],
    today=[
        'Report the lending app to the <a href="/en/report#sec">SEC</a> (hotline <a href="tel:14732">1-4732</a>).',
        'For contacting and shaming your contacts, you can file a complaint with the <a href="/en/report#npc">National Privacy Commission</a>.',
        'For threats to your life or safety, report to the police or the <a href="/en/report#police">PNP Anti-Cybercrime Group</a>.',
    ])),

dict(id="seller", icon="📦",
fil=dict(
    label="Nagbayad ako pero walang dumating na order",
    hint="Online seller sa Facebook, Marketplace, o shopping app",
    now=[
        "<strong>Kung sa shopping app binili</strong> (Shopee, Lazada, TikTok Shop at iba pa): gamitin ang return o refund ng app. Huwag lumipat ng usapan o bayad sa labas ng app.",
        "<strong>Kung nagbayad ka sa GCash, Maya o bank transfer</strong> sa seller: sundin ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
    ],
    today=[
        "I-report ang seller account sa Facebook o sa app.",
        'Kung kilala ang negosyo, puwedeng mag-complaint sa <a href="/saan-magreport#dti">DTI</a> (<a href="tel:1384">1-384</a>). Kung hindi kilala kung sino o nasaan ang seller, dumiretso sa <a href="/saan-magreport#pulis">PNP Anti-Cybercrime Group o NBI</a>.',
    ]),
en=dict(
    label="I paid but my order never arrived",
    hint="Online seller on Facebook, Marketplace or a shopping app",
    now=[
        "<strong>If you bought through a shopping app</strong> (Shopee, Lazada, TikTok Shop and others): use the app's return or refund. Don't move the chat or the payment outside the app.",
        '<strong>If you paid the seller by GCash, Maya or bank transfer</strong>: follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
    ],
    today=[
        "Report the seller's account on Facebook or in the app.",
        'If the business is known, you can file a complaint with the <a href="/en/report#dti">DTI</a> (<a href="tel:1384">1-384</a>). If you don\'t know who or where the seller is, go straight to the <a href="/en/report#police">PNP Anti-Cybercrime Group or NBI</a>.',
    ])),

dict(id="invest", icon="📈",
fil=dict(
    label="Nag-invest o nag-deposit ako sa task o investment",
    hint="\"Double your money\", crypto, task o VIP level",
    now=[
        "<strong>Itigil ang pagdedeposit.</strong> Ang \"withdrawal fee\", \"tax\" o \"unlock fee\" ay bahagi ng scam. Hindi na nila ibabalik ang pera mo kahit magbayad ka pa.",
        "I-report sa e-wallet o bangko na ginamit mo. Sundin ang <a href=\"#pera\" data-go=\"pera\">\"Nagpadala ako ng pera\"</a>.",
    ],
    today=[
        'I-report sa <a href="/saan-magreport#sec">SEC</a> (<a href="mailto:epd@sec.gov.ph">epd@sec.gov.ph</a> o hotline <a href="tel:14732">1-4732</a>).',
        'Tumawag sa <a href="tel:1326"><strong>1326</strong></a>.',
        "Sabihan ang nag-recruit sa iyo at ang iba pang kasali na huminto na rin.",
    ]),
en=dict(
    label="I invested or deposited in a task or investment scheme",
    hint='"Double your money", crypto, tasks or VIP levels',
    now=[
        '<strong>Stop depositing.</strong> A "withdrawal fee", "tax" or "unlock fee" is part of the scam. They won\'t return your money even if you pay more.',
        'Report it to the e-wallet or bank you used. Follow <a href="#pera" data-go="pera">"I sent money to a scammer"</a>.',
    ],
    today=[
        'Report to the <a href="/en/report#sec">SEC</a> (<a href="mailto:epd@sec.gov.ph">epd@sec.gov.ph</a> or hotline <a href="tel:14732">1-4732</a>).',
        'Call <a href="tel:1326"><strong>1326</strong></a>.',
        "Tell whoever recruited you, and others who joined, to stop too.",
    ])),
]

TEXT = {
"fil": dict(
    path="na-scam-ako", alt="/en/scammed", report="/saan-magreport",
    title="Na-scam Ako, Ano'ng Gagawin? Step-by-Step na Gabay | Dunong Bantay",
    desc="Na-scam ka? Piliin ang nangyari (nagpadala ng pera, naibigay ang OTP, na-hack ang Facebook, loan app, at iba pa) at makita ang dapat gawin ngayon, sa tamang pagkakasunod.",
    crumb="Na-scam ako",
    h1="Na-scam ako. Ano'ng gagawin ko?",
    lead="Huminga muna. Hindi ka nag-iisa, at hindi mo ito kasalanan. Piliin ang nangyari sa iyo at sundin ang mga hakbang, isa-isa.",
    first_h="Unahin ito, kahit ano pa ang nangyari",
    first=[
        "<strong>Huwag nang magpadala pa ng pera</strong>, kahit may pangako o banta.",
        "<strong>Huwag burahin ang chat o text.</strong> Ebidensya iyon. I-screenshot muna.",
        "<strong>Itigil ang pakikipag-usap</strong> sa scammer.",
    ],
    pick="Ano ang nangyari? (Puwedeng pumili ng higit sa isa)",
    showall="Ipakita lahat",
    now_h="Gawin NGAYON",
    today_h="Sa loob ng araw na ito",
    progress="Tapos na: {d} sa {t}",
    reset="I-reset",
    print="🖨️ I-print",
    evid_h="Ihanda ang ebidensya",
    evid=[
        "Screenshots ng chat o text, kasama ang number, pangalan o link ng account ng scammer.",
        "Screenshots at reference numbers ng bawat bayad o transfer.",
        "Pangalan at account number ng tumanggap ng pera.",
        "Link ng website, post, o profile na ginamit.",
        "Petsa at oras ng bawat nangyari, nakasulat sa isang listahan.",
        "Ticket o reference number ng bawat report mo.",
    ],
    recov_h="Mag-ingat sa \"recovery scam\"",
    recov="Pagkatapos maloko, may lalapit na mag-aalok na \"ibabalik ang pera mo\" kapalit ng bayad, o magpapanggap na taga-CICC, NBI, PNP, o \"hacker\". <strong>Libre ang pag-report sa gobyerno.</strong> Ang anumang humihingi ng bayad para ma-recover ang pera mo ay scam din.",
    honest="Hindi garantisadong maibabalik ang pera, pero ang mabilis na report ang nagbibigay ng pinakamalaking tsansa, at nakakatulong ito para mahuli ang scammer at maprotektahan ang iba.",
    family_h="Kung kamag-anak o kaibigan ang na-scam",
    family="Samahan sila habang tumatawag, at tulungang mag-screenshot. Iwasang sisihin sila. Mas madalas mag-report ang taong hindi nahihiya.",
    dir_cta="Lahat ng hotline at saan magre-report",
    noscript="Nakalista sa ibaba ang lahat ng sitwasyon.",
    updated="Huling na-check ang contact details: Disyembre 11, 2026.",
),
"en": dict(
    path="en/scammed", alt="/na-scam-ako", report="/en/report",
    title="I Got Scammed. What Do I Do? Step-by-Step Help | Dunong Bantay",
    desc="Scammed? Pick what happened (sent money, gave away your OTP, hacked Facebook, loan app and more) and see what to do now, in the right order.",
    crumb="I got scammed",
    h1="I got scammed. What do I do?",
    lead="Take a breath. You are not alone, and it is not your fault. Pick what happened to you and follow the steps, one at a time.",
    first_h="Do this first, whatever happened",
    first=[
        "<strong>Don't send any more money</strong>, whatever they promise or threaten.",
        "<strong>Don't delete the chat or texts.</strong> They are evidence. Take screenshots first.",
        "<strong>Stop talking</strong> to the scammer.",
    ],
    pick="What happened? (You can pick more than one)",
    showall="Show all",
    now_h="Do this NOW",
    today_h="Later today",
    progress="Done: {d} of {t}",
    reset="Reset",
    print="🖨️ Print",
    evid_h="Gather your evidence",
    evid=[
        "Screenshots of the chat or texts, including the scammer's number, name or account link.",
        "Screenshots and reference numbers of every payment or transfer.",
        "The name and account number of whoever received the money.",
        "The link to the website, post or profile used.",
        "The date and time of each event, written down in a list.",
        "The ticket or reference number of every report you make.",
    ],
    recov_h='Beware of "recovery scams"',
    recov='After you\'ve been scammed, someone may offer to "get your money back" for a fee, or pretend to be from the CICC, NBI, PNP or a "hacker". <strong>Reporting to the government is free.</strong> Anyone asking for payment to recover your money is also a scammer.',
    honest="There's no guarantee you'll get the money back, but reporting fast gives you the best chance, and it helps catch the scammer and protect others.",
    family_h="If a relative or friend was scammed",
    family="Stay with them while they make the calls, and help with the screenshots. Try not to blame them. People who don't feel ashamed are more likely to report.",
    dir_cta="All hotlines and where to report",
    noscript="All situations are listed below.",
    updated="Contact details last checked: December 11, 2026.",
),
}
