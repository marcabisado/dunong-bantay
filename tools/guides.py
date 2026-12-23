# Guide content for Dunong Bantay (Taglish).
# Style rule: no "mga" before an English word that is already plural.

GUIDES = [
dict(
slug="otp-mpin-scam",
title="OTP at MPIN Scam: Bakit Hindi Mo Dapat Ibigay ang Code",
short="Pekeng text mula sa GCash, Maya o bangko na humihingi ng code.",
desc="Paano makikilala ang pekeng text o tawag na humihingi ng OTP o MPIN mo sa GCash, Maya o bangko, at ano ang gagawin kung naibigay mo na.",
example="GCash: Your account will be suspended within 24 hours. Verify now at gcash-verify-ph.xyz/login to avoid deactivation.",
body="""
<p class="lead">Ang OTP (one-time PIN) ay parang susi ng bahay mo. Kapag naibigay mo ito, puwedeng pasukin ng scammer ang account mo at ilipat ang pera mo sa loob lang ng ilang minuto.</p>
<h2>Paano ito ginagawa ng scammers</h2>
<p>Magpapadala sila ng text, email o chat na mukhang galing sa GCash, Maya, o bangko mo. Sasabihin nila na may problema ang account mo — "suspended", "may unauthorized login", o "mag-eexpire ang points mo". May kasamang link papunta sa pekeng website na kamukha ng totoo. Kapag nag-log in ka doon, makukuha nila ang number, MPIN at OTP mo.</p>
<p>May iba namang tatawag at magpapakilalang "taga-bangko" o "taga-GCash". Mabait sila, mabilis magsalita, at sasabihing "babasahin ko lang po ang code para ma-verify kayo."</p>
<h2>Paano malalaman na scam</h2>
<ul>
<li><strong>Hinihingi ang OTP o MPIN.</strong> Walang totoong bangko o e-wallet na hihingi nito — sa text, tawag, o chat.</li>
<li><strong>May link sa text.</strong> Tingnan ang website: ang totoo ay <em>gcash.com</em>, <em>maya.ph</em>, <em>bdo.com.ph</em>. Ang <em>gcash-verify.xyz</em> o <em>bdo-secure-login.top</em> ay peke.</li>
<li><strong>Minamadali ka.</strong> "Within 24 hours", "ngayon din" — para hindi ka na makapag-isip.</li>
<li><strong>Generic ang bati.</strong> "Dear customer" sa halip na pangalan mo.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Huwag i-click ang link. Kung gusto mong i-check ang account mo, <strong>buksan mismo ang official app</strong>.</li>
<li>Ang OTP ay para lang sa app o website na <strong>ikaw mismo</strong> ang nagbukas. Kapag may ibang humingi, scam iyon.</li>
<li>I-block at i-report ang sender.</li>
</ul>
<h2>Kung naibigay mo na ang code</h2>
<ul>
<li>Agad na i-report sa Help Center ng app mo (GCash, Maya, o bangko) para ma-lock ang account.</li>
<li>Palitan ang MPIN at password mo.</li>
<li>Tumawag sa <strong>1326</strong>, ang 24/7 anti-scam hotline ng gobyerno.</li>
<li>I-screenshot ang text, number ng nagpadala, at mga transaksyon bilang ebidensya.</li>
</ul>
"""),

dict(
slug="task-job-scam",
title="Task Scam: \"Like and Follow Lang, Kikita Ka Na\"",
short="Online job na pinapag-like, follow o review kapalit ng bayad.",
desc="Paano gumagana ang task scam o fake online job sa Pilipinas — like, follow, review, Telegram 'mentor' — at paano ito iiwasan.",
example="Hi! We are hiring part time. Like and follow lang sa TikTok, kikita ka ng P500-P3,000 per day. Add our HR on Telegram.",
body="""
<p class="lead">Isa ito sa pinakalaganap na scam ngayon. Mukhang madaling raket — mag-like, mag-follow, o mag-review lang — pero ang totoong pakay ay makuha ang ipon mo.</p>
<h2>Paano ito gumagana</h2>
<ol>
<li><strong>Ang pain.</strong> Makakatanggap ka ng text o chat: "Hiring! Part-time, ₱500–₱3,000 kada araw."</li>
<li><strong>Ang lipat.</strong> Papapuntahin ka sa Telegram o WhatsApp para kausapin ng "HR" o "mentor".</li>
<li><strong>Ang tiwala.</strong> Bibigyan ka ng maliliit na task at <em>talagang babayaran</em> ka ng ₱100–₱300. Dito ka nila nakukumbinsi.</li>
<li><strong>Ang bitag.</strong> Para sa "VIP task" o para ma-withdraw ang kinita mo, pagdedepositohin ka muna. Habang nagdedeposit ka, lalaki nang lalaki ang hinihingi.</li>
<li><strong>Ang wala.</strong> Hindi mo na mawi-withdraw ang kahit ano. Bigla ka nilang ib-block.</li>
</ol>
<h2>Paano malalaman na scam</h2>
<ul>
<li>Walang interview, walang kontrata, pero malaki ang sahod.</li>
<li>Ikaw ang kailangang magbayad o mag-deposit para "kumita". <strong>Walang totoong trabaho na ikaw ang magbabayad.</strong></li>
<li>Sa Telegram o WhatsApp lang ang usapan, at iba-iba ang pangalan ng "company".</li>
<li>May "group chat" na puno ng nagpapakitang kumita — kasabwat o bot ang karamihan.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Huwag nang mag-reply. I-block at i-report ang account.</li>
<li>Kung nakapag-deposit ka na, <strong>huwag nang magdagdag</strong> kahit sabihin nilang "isang huling deposit na lang." Hindi na ito babalik sa pagdagdag.</li>
<li>Mag-ingat sa "recovery agent" na nag-aalok na ibalik ang pera mo kapalit ng bayad — scam din iyon.</li>
<li>I-report sa <strong>1326</strong> at isama ang screenshots ng chat at mga transfer.</li>
</ul>
"""),

dict(
slug="parcel-delivery-scam",
title="Parcel Scam: \"Your Package Is On Hold\"",
short="Pekeng text ng courier na pinapabayad ka ng delivery o customs fee.",
desc="Paano makikilala ang pekeng text mula sa PHLPost, LBC, J&T at iba pang courier tungkol sa naka-hold na parcel at maliit na 'fee'.",
example="PHLPost: Your parcel is on hold due to incomplete address. Pay P45 redelivery fee: bit.ly/3xPhl",
body="""
<p class="lead">Halos lahat tayo ay may hinihintay na order kaya madaling maniwala sa text na "naka-hold ang parcel mo." Maliit lang ang hinihinging bayad — ₱25 o ₱45 — pero ang totoong kukunin nila ay ang card o e-wallet details mo.</p>
<h2>Paano malalaman na scam</h2>
<ul>
<li>Walang nakalagay na tracking number, o hindi tugma sa order mo.</li>
<li>Naka-shorten ang link (bit.ly, tinyurl) o kakaiba ang website.</li>
<li>Pinapabayad ka gamit ang link sa text. Ang totoong courier ay hindi naniningil ng "redelivery fee" sa ganitong paraan.</li>
<li>Pinapa-fill up ka ng card number, CVV, o GCash login.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Huwag i-click ang link. Tingnan ang order mo sa mismong Shopee, Lazada, TikTok Shop, o official app ng courier.</li>
<li>Kung may customs na totoong kailangang bayaran, ang courier mismo ang mag-aabiso sa official channel nila — hindi sa random na number.</li>
<li>I-block at i-report ang number.</li>
</ul>
<h2>Kung nailagay mo na ang card o account details</h2>
<ul>
<li>Tawagan agad ang bangko para i-block ang card.</li>
<li>Palitan ang password at MPIN ng e-wallet mo.</li>
<li>I-report sa <strong>1326</strong>.</li>
</ul>
"""),

dict(
slug="holiday-13th-month-scam",
title="Holiday at 13th Month Pay Scams: Ingat ngayong Pasko",
short="Pekeng HR, seller, delivery at promo ngayong Pasko at 13th month pay.",
desc="Pasko at 13th month pay, peak din ng scams. Alamin ang palatandaan ng fake sellers, fake delivery, fake payroll at fake promo messages, at ano ang gagawin kung nabiktima.",
example="HR Payroll: Para ma-release ang 13th month pay mo bago Dec 24, i-update ang bank details mo dito: bit.ly/13thpay-ph. Hanggang 5 PM lang ngayon.",
body="""
<p class="lead">Ngayong Disyembre, may 13th month pay, may Christmas shopping, at may hinihintay na parcels, kaya ito rin ang paboritong panahon ng scammers. Ang 13th month pay mo ay galing sa employer mo at dapat maibigay on or before <strong>December 24</strong>, ayon sa DOLE. Hindi mo kailangang mag-click ng link, magbayad ng fee, o magbigay ng OTP para makuha ito.</p>
<h2>Ang "12 Scams of Christmas" ayon sa CICC</h2>
<p>Noong Dec 11, 2026, naglabas ang CICC ng listahan ng 12 scams na madalas ngayong Pasko:</p>
<ol>
<li>Fake online shopping</li>
<li>Fake online sellers</li>
<li>Fake products</li>
<li>Fake delivery</li>
<li>Man-in-the-middle attacks (may sumisingit sa usapan ninyo ng seller o ng bangko)</li>
<li>Love scams</li>
<li>Investment scams</li>
<li>Charity scams (pekeng donation drives)</li>
<li>Impersonation (nagpapanggap na kakilala, boss, HR o bangko)</li>
<li>Job scams</li>
<li>Loan scams</li>
<li>Travel scams (pekeng booking at staycation deals)</li>
</ol>
<p>Ayon naman sa PNP, online selling scams ang pinakamarami ngayong 2026, sinundan ng investment scams at travel at booking scams.</p>
<h2>Paano malalaman na scam</h2>
<ul>
<li><strong>May link para "i-claim" ang 13th month pay o bonus.</strong> Ang 13th month pay ay diretso mula sa employer mo, sa karaniwang paraan ng sweldo ninyo.</li>
<li><strong>Pinapapalitan ang bank account mo para sa payroll.</strong> Ayon sa Microsoft Philippines, isa ito sa pinakakaraniwang holiday scams: nagpapanggap na HR o katrabaho para mapunta ang sweldo sa account ng scammer.</li>
<li><strong>Nagmamadali.</strong> "Ngayon lang," "hanggang 5 PM," "last slot na."</li>
<li><strong>Sobrang baba ng presyo o sobrang laki ng premyo.</strong> Christmas sale na sobrang mura, o "nanalo ka" kahit hindi ka sumali.</li>
<li><strong>Sa labas ng app pinapabayad.</strong> Pinapadiretso ka sa GCash o bank transfer imbes na sa checkout ng Shopee, Lazada o TikTok Shop.</li>
<li><strong>Hinihingi ang OTP, MPIN, password o card details.</strong> Walang totoong HR, bangko o courier na hihingi nito.</li>
</ul>
<p>Tandaan: maayos na ang grammar ng scams ngayon dahil gumagamit na rin sila ng AI. Hindi na sapat na tingnan lang ang spelling.</p>
<h2>Ano ang dapat gawin</h2>
<ul>
<li><strong>Huwag i-click ang link.</strong> Kung tungkol sa sweldo, tanungin ang HR o boss mo sa paraang alam mo na, hindi sa number o link na nasa message.</li>
<li><strong>Bumili at magbayad sa loob lang ng app.</strong> Huwag pumayag na "sa GCash na lang, para mas mura."</li>
<li><strong>I-check ang seller o booking site bago magbayad.</strong> Basahin ang reviews, tingnan kung gaano na katagal ang page, at maghintay muna kung nagdududa.</li>
<li><strong>Sa charity, sa kilala at opisyal na page lang mag-donate.</strong> Pwede mo ring tanungin ang simbahan o organisasyon mismo.</li>
<li><strong>I-block at i-report ang number o account.</strong></li>
</ul>
<h2>Kung nabiktima ka na</h2>
<ul>
<li><strong>Tawagan agad ang bangko o e-wallet mo</strong> para ma-block ang card o account.</li>
<li><strong>Palitan ang password at MPIN</strong> ng email, e-wallet at bank app mo.</li>
<li><strong>I-save ang ebidensya:</strong> screenshots, receipts, account names at numbers, at messages.</li>
<li><strong>Mag-report sa 1326</strong>, ang anti-scam hotline ng CICC, o sa PNP Anti-Cybercrime Group.</li>
<li><strong>Sabihan ang pamilya at katrabaho</strong> para hindi rin sila mabiktima.</li>
</ul>
<h2>Pinagkunan</h2>
<ul>
<li><a href="https://www.gmanetwork.com/news/topstories/nation/1012286/explainer-what-are-the-12-scams-of-istmas/story/" rel="noopener">CICC: 12 Scams of Christmas</a> (GMA News, Dec 11, 2026)</li>
<li><a href="https://tribune.net.ph/2026/11/30/pnp-warns-public-against-online-scams-ahead-of-christmas" rel="noopener">PNP: online scams bago mag-Pasko</a> (Daily Tribune, Nov 30, 2026)</li>
<li><a href="https://tribune.net.ph/2026/12/08/microsoft-issues-payroll-scam-alert-ahead-of-13th-month-pay" rel="noopener">Microsoft: payroll scam alert</a> (Daily Tribune, Dec 8, 2026)</li>
<li><a href="https://tribune.net.ph/2026/11/09/dole-reminds-employers-of-deadline-for-13th-month-pay" rel="noopener">DOLE: 13th month pay deadline, Labor Advisory No. 21, s. 2026</a> (Daily Tribune, Nov 9, 2026)</li>
</ul>
"""),

dict(
slug="online-selling-scam",
title="Online Selling Scam: Bogus Seller at Pekeng Bayad",
short="Bogus seller, pekeng screenshot ng bayad, at 'nasobrahan ang bayad'.",
desc="Paano maiiwasan ang online selling scam sa Facebook Marketplace at iba pa — bogus seller, fake proof of payment, at overpayment trick.",
example="Sir nasobrahan po ang bayad ko ng 5,000, pakibalik na lang po sa GCash ko. Eto po screenshot ng proof of payment.",
body="""
<p class="lead">Ang online selling scam ang isa sa pinakamaraming reklamo sa PNP Anti-Cybercrime Group. Puwede kang mabiktima bilang buyer o bilang seller.</p>
<h2>Kung ikaw ang buyer</h2>
<ul>
<li><strong>Sobrang mura.</strong> Brand-new na iPhone sa kalahating presyo? Malamang bogus.</li>
<li><strong>Bayad muna nang buo.</strong> Pinapabayad agad, ayaw ng COD o meet-up.</li>
<li><strong>Bagong account.</strong> Kakagawa lang ng page o profile, walang totoong reviews, naka-off ang comments.</li>
<li><strong>Minamadali ka.</strong> "Maraming nag-iinquire, last stock na."</li>
</ul>
<p>Mas ligtas ang COD, meet-up sa pampublikong lugar, o pagbili sa loob mismo ng Shopee o Lazada kung saan may buyer protection.</p>
<h2>Kung ikaw ang seller</h2>
<ul>
<li><strong>Pekeng screenshot ng bayad.</strong> Madaling i-edit ang screenshot. Huwag magpadala ng item hangga't hindi mo nakikitang pumasok ang pera sa mismong app mo.</li>
<li><strong>"Nasobrahan ang bayad."</strong> Sasabihin ng buyer na sobra ang naipadala niya at pakibalik ang sukli. Wala namang pumasok na pera — ikaw pa ang mawawalan.</li>
<li><strong>Pekeng courier o "agent".</strong> Ipapa-click ka sa link para raw "ma-receive" ang bayad. Phishing iyon.</li>
</ul>
<h2>Kung naloko ka na</h2>
<ul>
<li>I-screenshot ang usapan, profile, at bayad.</li>
<li>I-report ang account sa Facebook o sa platform na ginamit.</li>
<li>I-report sa e-wallet o bangko na pinagpadalhan mo, at sa <strong>1326</strong> o sa PNP Anti-Cybercrime Group.</li>
</ul>
"""),

dict(
slug="loan-app-scam",
title="Loan App Scam at Panghaharass: Ano ang Karapatan Mo",
short="Pekeng loan na may 'processing fee', at lending app na nananakot.",
desc="Paano makikilala ang pekeng online lending app, advance-fee loan scam, at ano ang gagawin kapag hina-harass o ipinapahiya ka sa contacts mo.",
example="Hindi ka nakabayad. Ite-text namin lahat ng contacts mo at ipapahiya ka namin. Kakasuhan ka ng estafa.",
body="""
<p class="lead">Dalawang klase ang problema dito: ang <strong>pekeng loan</strong> na hindi naman magbibigay ng pera, at ang <strong>abusadong lending app</strong> na nananakot at nanghaharass.</p>
<h2>Pekeng loan (advance-fee scam)</h2>
<ul>
<li>"Approved" ka agad kahit halos wala kang ibinigay na impormasyon.</li>
<li>Kailangan mo munang magbayad ng "processing fee", "insurance", o "release fee" bago ibigay ang loan.</li>
<li>Pagkatapos mong magbayad, may panibagong fee — hanggang sa wala nang dumating na loan.</li>
</ul>
<p><strong>Tandaan:</strong> ang legit na lending company ay ibinabawas ang fees sa mismong loan, hindi pinapabayad nang maaga.</p>
<h2>Abusadong lending app</h2>
<ul>
<li>Hinihingi ang access sa contacts, photos, at files mo.</li>
<li>Kapag na-late ka, tinetext o tinatawagan ang pamilya, boss, at kaibigan mo para ipahiya ka.</li>
<li>Nananakot ng kulong o "estafa". Ang hindi pagbabayad ng utang ay hindi basta krimen na ikukulong ka agad.</li>
</ul>
<p>Bawal ang ganitong panghaharass at pagpapahiya. Puwede itong i-report.</p>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Bago mangutang, tingnan kung rehistrado ang lending company sa SEC.</li>
<li>Huwag payagan ang app na makita ang contacts at photos mo.</li>
<li>Kung hina-harass ka: i-screenshot ang lahat ng banta, mga number, at pangalan ng app, at i-report sa SEC, sa National Privacy Commission, o sa <strong>1326</strong>.</li>
<li>Sabihan ang pamilya mo nang maaga para hindi sila mataranta kapag may nag-text sa kanila.</li>
</ul>
"""),

dict(
slug="investment-scam",
title="Investment Scam: \"Doble ang Pera Mo, Walang Talo\"",
short="Doubling, paluwagan, crypto o trading na sigurado raw ang kita.",
desc="Paano makikilala ang investment scam, ponzi at pyramid sa Pilipinas — doubling, crypto, forex, 'guaranteed returns' — bago mo ipasok ang ipon mo.",
example="Guaranteed profit! 30% daily sa crypto trading. Mag-invite ng friends para may bonus. Walang talo!",
body="""
<p class="lead">Ang investment scam ay madalas dumaan sa kakilala — kapamilya, ka-church, o kaibigan na "kumita raw talaga." Kaya mahalagang tingnan ang mismong alok, hindi lang kung sino ang nag-alok.</p>
<h2>Paano malalaman na scam</h2>
<ul>
<li><strong>Sigurado raw ang kita.</strong> Walang totoong investment na "guaranteed" at "walang talo".</li>
<li><strong>Sobrang laki at bilis ng tubo.</strong> 10% kada linggo, 30% kada araw, "doble sa loob ng 15 days." Ang bangko ay nagbibigay lang ng ilang porsyento kada taon.</li>
<li><strong>Kailangan mag-recruit.</strong> Kung ang kita ay galing sa pag-invite ng iba, pyramid iyon.</li>
<li><strong>Malabo kung saan galing ang kita.</strong> "Crypto trading bot", "forex", "mining" — pero hindi maipaliwanag nang malinaw.</li>
<li><strong>Kumita ang mga nauna.</strong> Sa ponzi, binabayaran ang mga nauna gamit ang pera ng mga bago. Babagsak ito kapag kumonti na ang bagong pumapasok.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Tingnan kung may lisensya sa SEC ang company para mag-alok ng investment. Ang SEC registration lang bilang corporation ay hindi sapat.</li>
<li>Huwag ipasok ang perang hindi mo kayang mawala.</li>
<li>Kung nasa loob ka na at hindi na makapag-withdraw, huwag nang magdagdag.</li>
<li>I-report sa SEC at sa <strong>1326</strong>.</li>
</ul>
"""),

dict(
slug="prize-promo-scam",
title="Pekeng Promo: \"Congratulations, Nanalo Ka!\"",
short="Pekeng raffle o promo na pinapabayad ka bago makuha ang premyo.",
desc="Paano makikilala ang pekeng 'nanalo ka' na text o chat — pekeng raffle, promo at giveaway — na humihingi ng processing fee o personal na impormasyon.",
example="Congratulations! Nanalo ka ng P50,000 sa Shopee 10th Anniversary raffle. Para i-claim ang premyo magbayad ng P1,500 processing fee. DTI Permit No. 1234",
body="""
<p class="lead">Kung hindi ka sumali, hindi ka mananalo. Ganoon kasimple. Pero dahil masarap pakinggan ang "nanalo ka", marami pa rin ang nabibiktima.</p>
<h2>Paano malalaman na scam</h2>
<ul>
<li>Nanalo ka raw sa raffle o promo na hindi mo naman sinalihan.</li>
<li>Kailangan mong magbayad muna ng "processing fee", "tax", o "delivery fee" para makuha ang premyo.</li>
<li>Pinapa-click ka ng link o pinapa-send ng ID at selfie.</li>
<li>May "DTI Permit No." para magmukhang legit — madali itong pekehin.</li>
<li>Galing sa personal na number o bagong page, hindi sa official account ng company.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Huwag magbayad at huwag magpadala ng ID.</li>
<li>Kung gusto mong makasiguro, tingnan ang official page o app ng company — hindi ang link sa text.</li>
<li>I-block at i-report.</li>
</ul>
"""),

dict(
slug="love-scam",
title="Love Scam: Kapag Pera na ang Hinihingi ng \"Mahal\"",
short="Online na karelasyon na nauuwi sa paghingi ng pera o 'customs fee'.",
desc="Paano makikilala ang love scam o romance scam — foreigner na sundalo, engineer o seaman, regalong naka-hold sa customs — at paano protektahan ang sarili o kapamilya.",
example="My love, I sent you a package with gifts and $50,000 but it is held at customs. Please pay the clearance fee via GCash and I will pay you back.",
body="""
<p class="lead">Matagal at matiyaga ang love scammer. Ilang linggo o buwan silang magiging malambing bago humingi ng pera. Kaya kapag humingi na sila, mahirap nang tumanggi.</p>
<h2>Karaniwang kwento</h2>
<ul>
<li>Foreigner na sundalo, engineer sa oil rig, seaman, o doktor sa malayong bansa.</li>
<li>Mabilis magsabi ng "I love you" at nagpaplano agad ng kasal o pagpunta sa Pilipinas.</li>
<li>Hindi makapag-video call — laging sira ang camera o mahina raw ang signal.</li>
<li>Biglang may emergency: naospital, na-hold ang pera, o may padalang regalo na naka-hold sa customs at ikaw ang kailangang magbayad.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Huwag magpadala ng pera sa taong hindi mo pa nakikita nang personal.</li>
<li>I-reverse image search ang mga litrato niya — madalas ninakaw ito sa ibang tao.</li>
<li>Walang customs na tatawag sa iyo para pabayaran ang regalo ng ibang tao sa personal na GCash.</li>
<li>Kausapin ang pamilya o kaibigan. Ang love scammer ay madalas magsabing "huwag mong sabihin kahit kanino" — malaking red flag iyon.</li>
</ul>
<h2>Kung kapamilya mo ang nabiktima</h2>
<p>Maging mahinahon. Nahihiya at nasasaktan sila. Mas makikinig sila kung hindi sila sinisisi. Tulungan silang i-screenshot ang usapan at i-report sa <strong>1326</strong>.</p>
"""),

dict(
slug="hacked-account-scam",
title="Na-hack na Account: \"Pahiram Muna\" at \"Ikaw Ba 'To sa Video?\"",
short="Kakilalang biglang humihiram, bagong number, o link na 'ikaw ba to?'.",
desc="Paano malalaman kung na-hack ang Facebook o Messenger ng kakilala mong humihiram ng pera, at paano iiwasan ang 'ikaw ba to sa video' na link.",
example="Uy pahiram muna 2k, send ko mamaya promise, emergency lang. Pa-gcash na lang dito.",
body="""
<p class="lead">Mas madali tayong maloko kapag kakilala ang nag-message. Kaya ginagamit ng scammers ang na-hack na account ng kaibigan, kapamilya, o ka-church mo.</p>
<h2>Mga karaniwang anyo</h2>
<ul>
<li><strong>"Pahiram muna."</strong> Biglang humihiram ng pera o load, may emergency daw, at sa ibang GCash number ipapadala.</li>
<li><strong>"Bagong number ko 'to."</strong> Nagpapakilalang kakilala na nagpalit daw ng number.</li>
<li><strong>"Ikaw ba 'to sa video?"</strong> May kasamang link. Kapag nag-log in ka doon, ikaw naman ang mahahack.</li>
<li><strong>"Paki-vote naman ako."</strong> Link papunta sa pekeng login page.</li>
</ul>
<h2>Paano i-verify</h2>
<ul>
<li>Tawagan ang tao sa <strong>lumang number</strong> niya na alam mo, o kausapin nang personal.</li>
<li>Magtanong ng bagay na sila lang ang nakakaalam.</li>
<li>Kung iba ang pangalan sa GCash na pagpapadalhan, huwag ituloy.</li>
</ul>
<h2>Protektahan ang sariling account</h2>
<ul>
<li>I-on ang two-factor authentication sa Facebook.</li>
<li>Huwag mag-log in gamit ang link na galing sa chat.</li>
<li>Huwag i-save ang litrato ng ID mo sa Messenger chats — puwede itong gamitin ng hacker.</li>
<li>Kung na-hack ka, sabihan agad ang mga kaibigan mo gamit ang ibang account o text.</li>
</ul>
"""),

dict(
slug="fake-ayuda-scam",
title="Pekeng Ayuda: Mga Link na Nagpapanggap na DSWD at Iba Pa",
short="Pekeng link para sa ayuda, cash assistance o government subsidy.",
desc="Paano makikilala ang pekeng ayuda at cash assistance na link na nagpapanggap na DSWD, DOLE, SSS o ibang ahensya, at saan makikita ang totoong impormasyon.",
example="DSWD AKAP: Makakatanggap ka ng P5,000 ayuda. Mag-register dito: dswd-ayuda.online/form",
body="""
<p class="lead">Kapag may balita tungkol sa bagong ayuda, kasunod agad ang pekeng links. Ang pakay nila: makuha ang personal na impormasyon, ID, at minsan pati ang e-wallet mo.</p>
<h2>Paano malalaman na scam</h2>
<ul>
<li><strong>Hindi .gov.ph ang website.</strong> Ang official na website ng gobyerno ay nagtatapos sa <em>.gov.ph</em> (halimbawa: <em>dswd.gov.ph</em>). Ang <em>dswd-ayuda.online</em> ay peke.</li>
<li><strong>Pinapa-register ka sa link sa text o chat.</strong> Karaniwang inaanunsyo ang totoong ayuda sa official na pages ng ahensya at ng LGU ninyo.</li>
<li><strong>Hinihingi ang MPIN, OTP, o bayad.</strong> Walang bayad ang pag-apply sa ayuda.</li>
<li><strong>Kumakalat sa group chats</strong> na may "share mo sa 10 friends para ma-approve." Walang ganitong requirement ang gobyerno.</li>
</ul>
<h2>Ano ang dapat gawin</h2>
<ul>
<li>Magtanong sa barangay, munisipyo, o city hall ninyo kung may totoong ayuda at paano mag-apply.</li>
<li>Tingnan ang official Facebook page ng ahensya — hanapin ang verified badge.</li>
<li>Huwag i-share ang link sa group chats. I-report ito bilang scam.</li>
</ul>
"""),
dict(
slug="travel-booking-scam",
title="Travel at Booking Scam: Pekeng Resort, Promo Ticket at Staycation",
short="Sobrang murang resort, flight o staycation na pinapabayad ka agad sa personal na account.",
desc="Bago mag-book para sa Holy Week at summer: paano makikilala ang pekeng resort page, pekeng promo ticket at staycation scam, paano i-check kung legit, at saan magre-report.",
example="PROMO! 3D2N beach resort + roundtrip ticket, P2,999 na lang for 2 pax! Last 3 slots na lang po. Mag-down payment na sa GCash para ma-reserve, i-PM ang receipt.",
body="""
<p class="lead">Kung sobrang mura ang resort, flight o staycation at pinapabayad ka agad sa <strong>personal na GCash o bank account</strong>, huwag munang magbayad. Mag-book lang sa official na website o app ng airline at hotel, o sa accredited na travel agency, at i-check muna kung totoo ang page bago maglabas ng pera.</p>
<h2>Bakit ngayon dapat mag-ingat</h2>
<p>Dumarami ang booking scams bago ang Holy Week at summer, kasi ito ang panahon ng pagpaplano ng bakasyon. Ayon sa PNP Anti-Cybercrime Group, may 29 kaso ng pekeng accommodation deals noong Enero hanggang Pebrero 2026 pa lang. Sa Central Visayas, nakatanggap ang DOT 7 ng 198 reklamo mula Setyembre 2025 hanggang Marso 17, 2026, na kinasangkutan ng 26 accredited na resort at hotel na ginaya ng scammers, at mahigit ₱1 milyon ang nawala.</p>
<h2>Paano ito ginagawa ng scammers</h2>
<ul>
<li><strong>Pekeng resort o hotel page.</strong> Kinukuha nila ang totoong litrato at video ng resort, gumagawa ng Facebook page na kamukha nito, at naglalagay ng pekeng comments at reviews.</li>
<li><strong>Pekeng promo ticket.</strong> Nagpapanggap na konektado sa airline o accredited na travel agency, at nag-aalok ng ticket sa napakababang presyo. Ayon sa CAB, nauuwi ito sa invalid o pekeng booking at dagdag na singil.</li>
<li><strong>Down payment muna.</strong> Pagkapadala mo ng down payment o buong bayad, iba-block ka na. Ang iba, pagdating sa address, walang resort o hotel pala doon.</li>
</ul>
<h2>Paano malalaman na scam</h2>
<ul>
<li><strong>Sobrang mura ("too good to be true").</strong> Ito ang unang pain, ayon sa PNP-ACG.</li>
<li><strong>Sa personal na GCash o bank account ka pinapabayad.</strong> Ang totoong resort at airline ay may official na paraan ng pagbabayad.</li>
<li><strong>Bagong gawang page, minamadali ka ("last 3 slots").</strong> Ayon sa DOT 7, ito ang palatandaan ng pekeng page, kahit marami pang followers.</li>
<li><strong>Walang DOT Quality Seal o accreditation number.</strong> Ayon sa DOT, kailangan ng accreditation ang travel agencies at tour operators, kasama ang online bookings.</li>
</ul>
<h2>Paano i-check bago magbayad</h2>
<ol>
<li><strong>Bumili ng ticket sa official channel lang:</strong> website o app ng airline, ticket office nila, o accredited na travel partner (payo ng CAB).</li>
<li><strong>Hanapin ang official na page ng resort o hotel</strong>, at doon mismo magtanong. Huwag umasa sa page na nag-message sa iyo o lumabas lang na ad.</li>
<li><strong>Tingnan kung accredited.</strong> Hanapin ang DOT Quality Seal at accreditation number, at i-check ang listahan ng accredited establishments sa <a href="https://www.lovethephilippines.travel/" rel="noopener">lovethephilippines.travel</a>. Puwede ring tanungin ang LGU kung may permit ang resort.</li>
<li><strong>Basahin ang reviews</strong> ng ibang biyahero sa labas ng page mismo, at hanapin kung may reklamo.</li>
<li><strong>Basahin ang fine print</strong> at payment instructions, at siguraduhing may matatanggap kang e-ticket o reservation confirmation (payo ng DTI).</li>
<li><strong>Huwag magmadali.</strong> Kung nagdududa, huwag munang magbayad.</li>
</ol>
<h2>Kung nabiktima ka na</h2>
<ul>
<li><strong>Tawagan agad ang bangko o e-wallet mo</strong> at i-report ang transaksyon.</li>
<li><strong>I-save ang ebidensya:</strong> screenshots ng page at chat, link ng page, account name at number na pinagpadalhan, at resibo.</li>
<li><strong>Mag-report sa 1326</strong> (CICC) o sa <a href="mailto:report@cicc.gov.ph">report@cicc.gov.ph</a>, o sa PNP Anti-Cybercrime Group.</li>
<li><strong>Kung totoong negosyo pero hindi tumupad sa booking</strong>, mag-reklamo sa DTI: <a href="mailto:consumercare@dti.gov.ph">consumercare@dti.gov.ph</a>.</li>
<li><strong>Sabihan ang resort o airline na ginaya</strong> para mapa-takedown nila ang pekeng page.</li>
</ul>
<h2>Pinagkunan</h2>
<ul>
<li><a href="https://tribune.net.ph/2026/03/11/pnp-warns-public-vs-fake-online-vacation-accommodation-scams" rel="noopener">PNP-ACG: babala laban sa pekeng vacation accommodation</a> (Daily Tribune, Mar 11, 2026)</li>
<li><a href="https://www.diskurso.ph/news/2026/03/12/too-good-to-be-true-bogus-summer-promos-trap-unsuspecting-pinoys-pnp-warns" rel="noopener">PNP-ACG: bogus summer promos at LGU permit check</a> (Diskurso PH, Mar 12, 2026)</li>
<li><a href="https://www.sunstar.com.ph/cebu/central-visayas-loses-p1m-to-online-booking-scams" rel="noopener">DOT 7, PRO-7 at CICC: "Turista iWAS Scam"</a> (SunStar Cebu, Mar 23, 2026)</li>
<li><a href="https://mb.com.ph/2026/03/24/dot-7-launches-campaign-vs-online-booking-scams" rel="noopener">DOT 7: campaign laban sa online booking scams</a> (Manila Bulletin, Mar 24, 2026)</li>
<li><a href="https://context.ph/2025/12/31/cab-warns-public-vs-fake-airline-ticket-sellers/" rel="noopener">CAB: babala laban sa pekeng airline ticket sellers</a> (Context.ph, Dec 31, 2025)</li>
<li><a href="https://www.abs-cbn.com/business/2024/5/21/dti-warns-public-vs-travel-booking-scams-1702" rel="noopener">DTI: babala laban sa travel booking scams</a> (ABS-CBN News, May 21, 2024)</li>
<li><a href="https://alpha.pna.gov.ph/articles/1070362" rel="noopener">DOT: babala laban sa non-accredited travel businesses</a> (PNA)</li>
</ul>
<p class="note">Huling na-check: December 23, 2026</p>
"""),
]
