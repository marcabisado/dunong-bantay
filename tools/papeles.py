# "Papeles nang walang fixer" — checklists for common government documents (Taglish + English).
# Every text is a pair (Taglish, English) so the two versions stay in step.
# Style rule: no "mga" before an English word that is already plural.
# Fees and requirements checked December 24, 2026. When something changes, edit it here,
# update CHECKED, and run: python3 tools/build.py   (fees should agree with presyo.dunong.org/papeles)
import html, json, re

CHECKED = ("Disyembre 24, 2026", "December 24, 2026")
PUBLISHED = MODIFIED = "2026-12-24"
FEES = "https://presyo.dunong.org/papeles/"
JOBSEEKER = "https://presyo.dunong.org/guides/libreng-papeles-first-time-jobseeker/"
FIXERLAW = "https://presyo.dunong.org/guides/iwas-fixer/"

def a(url, label): return f'<a href="{url}" rel="noopener">{label}</a>'
def same(s): return (s, s)

DFA_NEW = a("https://dfa.gov.ph/100-passport-information/137-first-time-applicants", "DFA")
PASSPORT = a("https://www.passport.gov.ph/", "passport.gov.ph")
NBI = a("https://clearance.nbi.gov.ph/", "clearance.nbi.gov.ph")
SSS = a("https://www.sss.gov.ph/", "sss.gov.ph")
PHIC = a("https://www.philhealth.gov.ph/", "philhealth.gov.ph")
HDMF = a("https://www.pagibigfund.gov.ph/", "pagibigfund.gov.ph")
PSA = a("https://psa.gov.ph/", "psa.gov.ph")
SERB = a("https://www.psaserbilis.com.ph/", "psaserbilis.com.ph")
PSAAPT = a("https://appointment.psa.gov.ph/", "appointment.psa.gov.ph")
DFAIDS = "https://consular.dfa.gov.ph/services/passport/requirements/valid-ids-for-passport-application"
EGOV = "https://filipiknow.net/egovph-app-guide/"
HELPL = a("https://psahelpline.ph/", "psahelpline.ph")

SPA = ("Kung hindi magulang ang kasama: notarized SPA mula sa magulang, ID ng kasama, at kopya ng ID ng mga magulang","If the companion is not a parent: a notarized SPA from a parent, the companion's ID, and copies of the parents' IDs")
APT = ("Appointment slip na nakapangalan sa iyo (libre)","An appointment slip in your own name (free)")

DOCS = [
dict(
 slug="psa-birth-certificate", icon="📜", name=("PSA birth certificate", "PSA birth certificate"),
 title=("PSA Birth Certificate: Checklist at Iwas Fixer", "PSA Birth Certificate: Checklist Without a Fixer"),
 short=("Sino ang puwedeng kumuha, ano ang dadalhin, at alin ang totoong website.", "Who can request it, what to bring, and which websites are real."),
 desc=("Checklist sa pagkuha ng PSA birth certificate: valid ID, authorization letter, bayad na ₱155 sa outlet, at paano iiwas sa fixer at pekeng website.",
       "Checklist for getting a PSA birth certificate: valid ID, authorization letter, the ₱155 outlet fee, and how to avoid fixers and fake websites."),
 example="PSA RUSH! Birth cert, CENOMAR, late registration. No appearance, 1 day lang! ₱1,500 po. PM name, birthday at GCash muna.",
 lead=("Hindi mo kailangan ng fixer para sa PSA birth certificate. Mag-book ng <strong>libreng appointment</strong>, dalhin ang valid ID mo, at magbayad ng <strong>₱155 bawat kopya</strong> sa PSA outlet. Puwede ring umorder online: ipa-deliver sa bahay, o kumuha ng digital na e-certificate.",
       "You don't need a fixer for a PSA birth certificate. Book a <strong>free appointment</strong>, bring your valid ID, and pay <strong>₱155 per copy</strong> at a PSA outlet. You can also order online: have it delivered, or get a digital e-certificate."),
 facts=[(("Bayad sa outlet","Outlet fee"),("₱155 bawat kopya","₱155 per copy")),
        (("Bayad online","Online fee"),("Mga ₱330 (PSA Serbilis) o ₱365 (PSAHelpline), kasama ang delivery","About ₱330 (PSA Serbilis) or ₱365 (PSAHelpline), delivery included")),
        (("Digital","Digital"),("₱290 ang e-certificate sa PSAHelpline, valid nang 60 araw","₱290 for an e-certificate from PSAHelpline, valid for 60 days")),
        (("Appointment","Appointment"),(f"Libre, sa {PSAAPT}. Mag-book bago pumunta sa outlet", f"Free, at {PSAAPT}. Book before going to an outlet")),
        (("Online order","Online orders"),(f"{SERB} o {HELPL}", f"{SERB} or {HELPL}"))],
 lists=[
  dict(id="sarili", pick=("Sa akin","My own"), h=("Kung sariling birth certificate mo", "If it's your own birth certificate"), items=[
    APT,
    ("Valid ID na malinaw ang litrato, buong pangalan at pirma","A valid ID with a clear photo, full name and signature"),
    ("Application form ng birth certificate (puti; makukuha sa outlet), nakasulat nang PRINT","The birth certificate application form (white, from the outlet), filled out in PRINT"),
    ("Buong pangalan, petsa at lugar ng kapanganakan, at pangalan ng mga magulang","Full name, date and place of birth, and parents' names"),
    ("₱155 bawat kopya, at resibo pagkabayad","₱155 per copy, and a receipt after paying")]),
  dict(id="pamilya", pick=("Sa asawa, anak o magulang ko","My spouse's, child's or parent's"), h=("Kung para sa asawa, anak o magulang mo", "If it's for your spouse, child or parent"), items=[
    APT,
    ("Valid ID mo: original at 1 photocopy","Your valid ID: original and 1 photocopy"),
    ("Application form na may kumpletong detalye ng may-ari","The application form with the owner's complete details")]),
  dict(id="kinatawan", h=("Kung kukuha ka para sa iba (kasama ang kapatid o kaibigan)", "If you're getting it for someone else (including a sibling or friend)"), pick=("Sa kapatid o ibang tao","A sibling's or someone else's"), items=[
    APT,
    ("Application form na may kumpletong detalye ng may-ari","The application form with the owner's complete details"),
    ("Authorization letter o notarized SPA: may petsa, pangalan mo, uri ng dokumento, bilang ng kopya, at pirma ng may-ari na kapareho ng nasa ID niya","An authorization letter or notarized SPA: dated, with your name, the type of document, the number of copies, and the owner's signature matching their ID"),
    ("Valid ID ng may-ari: original at 1 photocopy","The owner's valid ID: original and 1 photocopy"),
    ("Valid ID mo: original at 1 photocopy","Your valid ID: original and 1 photocopy")]),
  dict(id="jobseeker", h=("Kung first-time jobseeker (1 libreng kopya)", "If you're a first-time jobseeker (1 free copy)"), pick=("First-time jobseeker ako","I'm a first-time jobseeker"), items=[
    APT,
    ("Application form ng birth certificate","The birth certificate application form"),
    ("Barangay certification na first-time jobseeker ka","A barangay certification that you are a first-time jobseeker"),
    ("Oath of undertaking: original at 1 photocopy","Oath of undertaking: original and 1 photocopy"),
    ("Valid ID: original at 1 photocopy","Valid ID: original and 1 photocopy"),
    ("Ikaw mismo ang pupunta; isang beses lang ito magagamit","Go in person; this can be used only once")])],
 steps=[
    (f"Mag-book sa {PSAAPT}. <strong>Libre ito, at puwede kang hindi papasukin kung wala kang appointment.</strong> May mga outlet na may special lane para sa senior at PWD; tanungin muna ang outlet.", f"Book at {PSAAPT}. <strong>It is free, and you can be turned away without an appointment.</strong> Some outlets have a special lane for seniors and PWDs; ask the outlet first."),
    ("Pumunta sa petsa mo, dala ang requirements. Ipasa ang form sa window at magbayad sa cashier lang.","Go on your date with the requirements. Hand in the form at the window and pay only at the cashier."),
    ("Bago umalis, basahin ang bawat detalye ng birth certificate. Kung may mali sa pangalan o petsa, magtanong sa Local Civil Registry Office ng munisipyo kung saan nakarehistro ang kapanganakan.","Before leaving, read every detail on the certificate. If a name or date is wrong, ask the Local Civil Registry Office where the birth was registered."),
    (f"<strong>Ayaw pumila?</strong> Umorder sa {SERB} o {HELPL}. Kung e-certificate ang kukunin mo, itanong muna sa paaralan, employer o opisina kung tumatanggap sila ng digital na kopya.", f"<strong>Don't want to line up?</strong> Order at {SERB} or {HELPL}. If you choose the e-certificate, first ask the school, employer or office if it accepts a digital copy.")],
 flags=[
    ("<strong>\"No appearance, no ID needed.\"</strong> Humihingi ng ID ang PSA para hindi makuha ng iba ang birth certificate mo. Ang nag-aalok na laktawan ito ay posibleng magbigay ng pekeng dokumento.","<strong>\"No appearance, no ID needed.\"</strong> The PSA asks for ID so strangers can't get your birth certificate. Someone offering to skip it may hand you a fake."),
    ("<strong>Pagbabago ng pangalan o petsa sa \"loob ng 1 araw.\"</strong> Dumadaan ang correction sa civil registry o sa korte. Walang shortcut.","<strong>Changing a name or date \"in 1 day.\"</strong> Corrections go through the civil registry or the courts. There is no shortcut."),
    (f"<strong>Website na kahawig ng PSA.</strong> Hindi nagtatapos sa .gov.ph ang dalawang online order sites na kinikilala ng PSA, kaya i-type mismo ang {SERB} o {HELPL} at huwag mag-click ng ad.", f"<strong>Look-alike websites.</strong> The two online ordering sites the PSA recognizes don't end in .gov.ph, so type {SERB} or {HELPL} yourself and don't click ads.")],
 faq=[
    (("Puwede bang kapatid ang kumuha?","Can my sibling get it for me?"),("Oo, pero kailangan ng authorization letter at ID ninyong dalawa. Asawa, anak at magulang lang ang hindi na kailangan nito.","Yes, but with an authorization letter and both your IDs. Only a spouse, child or parent can skip the letter.")),
    (("Bakit mas mahal online?","Why is online more expensive?"),("Kasama na ang service at delivery. Kung may humihingi ng malayo sa presyong nasa official site, huwag ituloy.","It includes service and delivery. If someone asks for far more than the price on the official site, don't go ahead."))],
 sources=[
    ("https://psa.gov.ph/content/copy-issuance-birth-record-or-birth-certificate-walk-clients-psa-civil-registry-system-2","PSA Citizen's Charter: Copy Issuance of Birth Certificate"),
    ("https://psa.gov.ph/content/public-advisory-101","PSA Public Advisory: online fees"),
    ("https://psahelpline.ph/blogs/psa-e-certificate-now-available-through-psahelpline","PSAHelpline: PSA E-Certificate (February 27, 2026)"),
    ("https://psaappointment.com/","PSAAppointment.com (hindi official / unofficial): appointment rules, PSA Advisory 26CRS01-0546"),
    ("https://bettergov.ph/guides/psa","BetterGov.ph: Requesting a PSA Birth Certificate")]),

dict(
 slug="nbi-clearance", icon="🔎", name=("NBI clearance","NBI clearance"),
 title=("NBI Clearance: Checklist, HIT at Iwas Fixer","NBI Clearance: Checklist, HIT and Avoiding Fixers"),
 short=("Dalawang ID, isang official na website, at ang totoo tungkol sa HIT.","Two IDs, one official website, and the truth about a HIT."),
 desc=("Checklist sa NBI clearance: 2 valid ID, ₱130 na bayad, renewal, ano ang HIT, at bakit walang fixer na makakapagtanggal nito.",
       "NBI clearance checklist: 2 valid IDs, the ₱130 fee, renewal, what a HIT means, and why no fixer can remove one."),
 example="NBI CLEARANCE ASSIST! Kahit may HIT, sure release same day, may kakilala kami sa loob. ₱1,200 lang. Send 2 valid ID + selfie.",
 lead=(f"Isa lang ang official na application site: <strong>{NBI}</strong>. ₱130 ang clearance, may dagdag na maliit na e-payment fee, at kailangan mo ng <strong>dalawang valid ID</strong>. Walang fixer na makakapagtanggal ng HIT.",
       f"There is only one official application site: <strong>{NBI}</strong>. The clearance is ₱130 plus a small e-payment fee, and you need <strong>two valid IDs</strong>. No fixer can remove a HIT."),
 facts=[(("Bayad","Fee"),("₱130 + e-payment fee (karaniwang ₱25 hanggang ₱30)","₱130 + e-payment fee (usually ₱25 to ₱30)")),
        (("Libre para sa","Free for"),("First-time jobseeker (RA 11261)","First-time jobseekers (RA 11261)")),
        (("Saan","Where"),(f"{NBI}, tapos sa napiling NBI branch", f"{NBI}, then your chosen NBI branch"))],
 lists=[
  dict(id="bago", pick=("Bagong application","New application"), h=("Dadalhin sa NBI branch","What to bring to the NBI branch"), items=[
    ("Dalawang valid na government ID, original at hindi expired (halimbawa: National ID, UMID, passport, driver's license)","Two valid government IDs, original and not expired (for example: National ID, UMID, passport, driver's license)"),
    ("Kung isa lang ang ID mo: puwedeng pang-dagdag ang original na PSA birth certificate","If you have only one ID: an original PSA birth certificate can serve as the other"),
    ("Reference number ng application","Your application reference number"),
    ("Resibo o patunay ng bayad","Receipt or proof of payment")]),
  dict(id="renewal", pick=("Renewal","Renewal"), h=("Kung renewal","If you're renewing"), items=[
    ("Lumang NBI clearance na inisyu mula October 16, 2016 (para sa Quick Renewal at delivery)","Your old NBI clearance issued from October 16, 2016 onward (for Quick Renewal and delivery)"),
    ("Walang nagbago sa detalye mo. Kahit isang letra lang ang itatama, mag-apply ulit nang bago","No changes in your details. If even one letter needs correcting, apply again as new"),
    ("Kung pupunta ka sa branch: dalawang valid ID, reference number at resibo","If you go to a branch: two valid IDs, reference number and receipt")]),
  dict(id="jobseeker", pick=("First-time jobseeker","First-time jobseeker"), h=("Kung first-time jobseeker (libre)","If you're a first-time jobseeker (free)"), items=[
    ("Barangay certification na first-time jobseeker ka","A barangay certification that you are a first-time jobseeker"),
    ("Pirmadong oath of undertaking","A signed oath of undertaking"),
    ("Dalawang valid ID","Two valid IDs"),
    ("Reference number ng application","Your application reference number")])],
 steps=[
    (f"Gumawa ng account sa {NBI}. Itugma ang pangalan at birthday sa ID mo. Puwede ring magsimula ng appointment sa eGovPH app.", f"Create an account at {NBI}. Match your name and birthday to your ID. You can also start an appointment in the eGovPH app."),
    ("Pumili ng branch, petsa at paraan ng pagbabayad. I-save ang reference number.","Choose a branch, date and payment method. Save the reference number."),
    ("Pumunta sa branch para sa litrato, fingerprints at pirma. Ikaw mismo ang kailangan dito.","Go to the branch for your photo, fingerprints and signature. You must be there yourself."),
    ("Kung walang HIT, karaniwang nakukuha agad. Kung may HIT, bumalik sa petsang ibibigay ng NBI.","With no HIT, it is usually released right away. With a HIT, come back on the date the NBI gives you.")],
 flags=[
    ("<strong>\"Tatanggalin namin ang HIT mo.\"</strong> Karaniwang ibig sabihin ng HIT ay may kapangalan kang may record, kaya vine-verify pa. Hindi ito hatol, at hindi ito nababayaran.","<strong>\"We'll remove your HIT.\"</strong> A HIT usually means someone with the same name has a record, so it needs checking. It is not a verdict, and it can't be paid away."),
    ("<strong>\"No appearance\" para sa unang kuha.</strong> Kailangan ang fingerprints at litrato mo. Kung hindi ka pinapunta, malamang peke ang ibibigay.","<strong>\"No appearance\" for a first application.</strong> Your fingerprints and photo are needed. If you never had to show up, the clearance is probably fake."),
    ("<strong>Website na may \"nbi\" sa pangalan pero hindi .gov.ph.</strong> Maraming ganito sa Google. Basahin ang address bago maglagay ng impormasyon.","<strong>A website with \"nbi\" in its name but no .gov.ph.</strong> Google shows many of these. Read the address before entering your information.")],
 faq=[
    (("May HIT ako. Ibig bang sabihin may kaso ako?","I have a HIT. Does that mean I have a case?"),("Hindi agad. Madalas ay kapangalan lang. Hintayin ang verification, at sumagot nang totoo kung tatanungin.","Not necessarily. Often it is only a shared name. Wait for the verification, and answer truthfully if asked.")),
    (("Puwede ba ang company ID o barangay clearance?","Can I use a company ID or barangay clearance?"),("Hindi. Government ID ang hinahanap ng NBI.","No. The NBI asks for government IDs."))],
 sources=[
    ("https://clearance.nbi.gov.ph/","NBI Clearance online services"),
    ("https://www.globe.com.ph/blog/nbi-clearance-application-guide","Globe: NBI clearance application guide"),
    ("https://philippinego.com/40396/","PhilippineGo: How to Apply for NBI Clearance"),
    (EGOV,"FilipiKnow: eGovPH app guide"),
    (FEES,"Dunong Presyo: Presyo ng Papeles")]),

dict(
 slug="passport", icon="🛂", name=("Passport","Passport"),
 title=("Passport (DFA): Checklist at Iwas Fixer","Philippine Passport (DFA): Checklist Without a Fixer"),
 short=("Libre ang appointment. Checklist para sa bago, renewal, bata at nawalang passport.","Appointments are free. Checklists for new, renewal, children and lost passports."),
 desc=("Checklist sa passport ng DFA: bagong aplikante, renewal, bata at nawalang passport. Libre ang appointment; ₱950 regular at ₱1,200 expedited.",
       "DFA passport checklist for new applicants, renewals, children and lost passports. Appointments are free; ₱950 regular and ₱1,200 expedited."),
 example="DFA APPOINTMENT SLOT available this week! ₱800 per head reservation. Legit po, marami na kaming natulungan. PM is the key.",
 lead=(f"<strong>Libre ang DFA appointment</strong>, at sa <strong>{PASSPORT}</strong> lang ito kinukuha. Hindi nagbibigay ng appointment ang DFA sa Facebook. Ang nagbebenta ng \"slot\" ay fixer o scammer.",
       f"<strong>DFA appointments are free</strong>, and only <strong>{PASSPORT}</strong> gives them out. The DFA does not give appointments on Facebook. Anyone selling a \"slot\" is a fixer or a scammer."),
 facts=[(("Bayad","Fee"),("₱950 regular · ₱1,200 expedited, at karaniwang dagdag na ₱50 na convenience fee sa payment center","₱950 regular · ₱1,200 expedited, usually plus a ₱50 convenience fee at the payment center")),
        (("Nawala o nasira","Lost or damaged"),("Dagdag na ₱350 na penalty","An added ₱350 penalty")),
        (("Tagal","Processing"),("Regular: 10 working days sa NCR, 12 sa labas. Expedited: 5 at 7. Hindi kasama ang delivery","Regular: 10 working days in NCR, 12 outside. Expedited: 5 and 7. Delivery not included"))],
 lists=[
  dict(id="bago", pick=("Unang passport, 18 pataas","First passport, 18 and up"), h=("Unang passport (18 pataas)","First passport (18 and up)"), items=[
    ("Confirmed appointment at application form","Confirmed appointment and application form"),
    ("PSA birth certificate: original at photocopy","PSA birth certificate: original and photocopy"),
    ("Isang valid ID na tinatanggap ng DFA: original at photocopy (<a href=\"#valid-id\">tingnan ang listahan</a>)","One valid ID accepted by the DFA: original and photocopy (<a href=\"#valid-id\">see the list</a>)"),
    ("Kung gagamitin ang apelyido ng asawa: PSA marriage certificate, original at photocopy","If using your husband's surname: PSA marriage certificate, original and photocopy"),
    ("Kung malabo ang PSA copy: kopya mula sa Local Civil Registrar","If the PSA copy is unclear: a copy from the Local Civil Registrar")]),
  dict(id="renewal", pick=("Renewal, 18 pataas","Renewal, 18 and up"), h=("Renewal ng ePassport (18 pataas)","ePassport renewal (18 and up)"), items=[
    ("Confirmed appointment at application form","Confirmed appointment and application form"),
    ("Kasalukuyang passport, at photocopy ng page na may litrato at detalye","Current passport, and a photocopy of the data page"),
    ("Kung magpapalit ng pangalan: PSA na dokumentong nagpapatunay (halimbawa, marriage certificate)","If changing your name: the PSA document that supports it (for example, a marriage certificate)"),
    ("Kung luma at hindi ePassport ang hawak mo: isang valid ID din, may photocopy","If your old passport is not an ePassport: also one valid ID with a photocopy")]),
  dict(id="bata", pick=("Unang passport ng bata","Child's first passport"), h=("Unang passport ng bata (wala pang 18)","A child's first passport (under 18)"), items=[
    ("Ang bata mismo, kasama ang magulang o awtorisadong adult","The child in person, with a parent or authorized adult"),
    ("Appointment at form (hindi na kailangan ng appointment ang 7 taon pababa; may courtesy lane)","Appointment and form (children 7 and below need no appointment; there is a courtesy lane)"),
    ("PSA birth certificate ng bata","The child's PSA birth certificate"),
    ("Passport o valid ID ng magulang, may photocopy","A parent's passport or valid ID, with a photocopy"),
    ("Kung isang magulang lang ang kasama: marriage certificate","If only one parent comes along: marriage certificate"),
    ("Kung hindi kasal ang mga magulang at wala ang ina: affidavit of support o consent mula sa ina","If the parents are not married and the mother is absent: her affidavit of support or consent"),
    SPA,
    ("School ID, kung mayroon","School ID, if there is one")]),
  dict(id="bata-renewal", pick=("Renewal ng bata","Child's renewal"), h=("Renewal ng passport ng bata (wala pang 18)","Renewing a child's passport (under 18)"), items=[
    ("Ang bata mismo, kasama ang magulang o awtorisadong adult","The child in person, with a parent or authorized adult"),
    ("Appointment at form (hindi na kailangan ng appointment ang 7 taon pababa; may courtesy lane)","Appointment and form (children 7 and below need no appointment; there is a courtesy lane)"),
    ("Kasalukuyang passport ng bata, at photocopy ng page na may litrato at detalye","The child's current passport, and a photocopy of the data page"),
    ("Patunay na magulang o guardian ka, gaya ng PSA birth certificate ng bata: original at photocopy","Proof that you are the parent or guardian, such as the child's PSA birth certificate: original and photocopy"),
    ("Passport o valid ID ng magulang, may photocopy","A parent's passport or valid ID, with a photocopy"),
    ("Kung isang magulang lang ang kasama: marriage certificate","If only one parent comes along: marriage certificate"),
    ("Kung hindi kasal ang mga magulang at wala ang ina: affidavit of support o consent mula sa ina","If the parents are not married and the mother is absent: her affidavit of support or consent"),
    SPA,
    ("School ID, kung mayroon","School ID, if there is one")]),
  dict(id="nawala", pick=("Nawalang passport","Lost passport"), h=("Nawalang passport","Lost passport"), items=[
    ("Appointment, form, PSA birth certificate at valid ID, gaya ng bagong aplikante","Appointment, form, PSA birth certificate and valid ID, like a first-time applicant"),
    ("Affidavit of Loss sa English, original at photocopy","Affidavit of Loss in English, original and photocopy"),
    ("Kung valid pa ang nawala: police report sa English","If it was still valid: police report in English"),
    ("Photocopy ng nawalang passport, kung mayroon (hindi na hihingin ang birth certificate)","Photocopy of the lost passport, if you have one (the birth certificate is then not needed)"),
    ("₱350 na penalty; may 15 working days na clearing kung valid pa ang nawala","₱350 penalty; expect a 15-working-day clearing period if it was still valid")])],
 extra=dict(id="valid-id", nav=("Valid ID","Valid IDs"), h=("🪪 Valid ID na tinatanggap ng DFA","🪪 IDs the DFA accepts"), body=(
  f'''<p>Isa lang ang kailangan, original at photocopy:</p>
<ul><li>National ID (PhilID), ePhilID, o digital National ID na naka-print</li><li>SSS, GSIS o UMID card</li><li>Driver's license</li><li>PRC ID</li><li>Postal ID (inisyu mula Nobyembre 2016)</li><li>Voter's ID, o voter's certificate mula sa COMELEC main office sa Intramuros</li><li>Senior Citizen ID</li><li>OWWA e-card, seafarer's book (mula Pebrero 2020)</li><li>School ID, kung estudyante</li></ul>
<p><strong>Wala sa listahan ng DFA</strong> ang PhilHealth ID, Pag-IBIG card at TIN ID, kaya huwag iyon lang ang dalhin. {a(DFAIDS, "Tingnan ang buong listahan ng DFA")}.</p>''',
  f'''<p>You need only one, original and photocopy:</p>
<ul><li>National ID (PhilID), ePhilID, or a printed digital National ID</li><li>SSS, GSIS or UMID card</li><li>Driver's license</li><li>PRC ID</li><li>Postal ID (issued from November 2016)</li><li>Voter's ID, or a voter's certificate from the COMELEC main office in Intramuros</li><li>Senior Citizen ID</li><li>OWWA e-card, seafarer's book (from February 2020)</li><li>School ID, for students</li></ul>
<p>The PhilHealth ID, Pag-IBIG card and TIN ID are <strong>not on the DFA list</strong>, so don't bring only those. {a(DFAIDS, "See the full DFA list")}.</p>''')),
 steps=[
    (f"I-type mismo ang {PASSPORT}. Pumili ng site, petsa at oras.", f"Type {PASSPORT} yourself. Choose a site, date and time."),
    ("Magbayad lang sa paraang ibibigay ng site, gamit ang reference number mo.","Pay only through the method the site gives you, using your own reference number."),
    ("Hintayin ang confirmation email at i-print ang application packet.","Wait for the confirmation email and print the application packet."),
    ("Pumunta nang personal. Ikaw ang kukunan ng litrato, fingerprints at pirma.","Go in person. Your photo, fingerprints and signature are taken there.")],
 flags=[
    ("<strong>Nagbebenta ng slot.</strong> Ayon sa DFA, labag sa batas ang paggamit ng fixer para sa appointment. Puwede kang kasuhan at hindi na payagang mag-apply.","<strong>Selling slots.</strong> The DFA says using a fixer to get an appointment is against the law. You can be prosecuted and barred from applying."),
    ("<strong>\"Kami na ang bahala kahit kulang ang papel mo.\"</strong> Pekeng dokumento ang kadalasang kapalit, at ikaw ang mananagot.","<strong>\"We'll handle it even if your papers are incomplete.\"</strong> That usually means fake documents, and you will answer for them."),
    ("<strong>Hinihingi ang buong detalye at ID mo sa chat.</strong> Magagamit ito sa pagnanakaw ng identity.","<strong>Asking for your full details and ID over chat.</strong> These can be used for identity theft.")],
 faq=[
    (("Walang bakanteng slot. Ano ang gagawin?","No open slots. What can I do?"),("Balik-balikan ang site at subukan ang ibang DFA office. May special lane para sa senior, PWD, buntis, solo parent, OFW, at batang 7 pababa; magdala ng patunay.","Keep checking the site and try other DFA offices. There is a special lane for seniors, PWDs, pregnant women, solo parents, OFWs and children 7 and below; bring proof.")),
    (("Kailangan ba ng birth certificate sa renewal?","Do I need a birth certificate to renew?"),("Karaniwang hindi kung ePassport ang hawak mo at walang babaguhin sa pangalan.","Usually not, if you hold an ePassport and your name is not changing.")),
    (("Saan tatawag kung walang confirmation email?","Who do I call if no confirmation email arrives?"),('Sa DFA appointment hotline: <a href="tel:+63282343488">(02) 8234-3488</a>, kung lampas 24 oras na mula nang magbayad.','The DFA appointment hotline: <a href="tel:+63282343488">(02) 8234-3488</a>, if 24 hours have passed since you paid.'))],
 sources=[
    ("https://dfa.gov.ph/100-passport-information/137-first-time-applicants","DFA: First-time applicants"),
    ("https://dfa.gov.ph/100-passport-information/246-renewal-of-passport","DFA: Renewal of passport"),
    ("https://consular.dfa.gov.ph/passport?id=75","DFA Consular Affairs: Passport FAQs"),
    ("https://dfa.gov.ph/100-passport-information/249-reminders","DFA: Passport reminders and fees"),
    (DFAIDS,"DFA Consular Affairs: Valid IDs for passport application"),
    ("https://sulat.ph/government-documents/how-to/passport-requirements","Sulat.ph: Passport requirements (convenience fee, minors)")]),

dict(
 slug="sss", icon="🧾", name=("SSS number","SSS number"),
 title=("SSS Number: Checklist sa Pagkuha at Iwas Fixer","SSS Number: Application Checklist Without a Fixer"),
 short=("Libre at online ang pagkuha. Huwag ibigay ang My.SSS login kahit kanino.","Free and online. Never give anyone your My.SSS login."),
 desc=("Checklist sa pagkuha ng SSS number online: anong ID ang kailangan, temporary at permanent na number, at paano iiwas sa fixer at pekeng SSS assistance.",
       "Checklist for getting an SSS number online: which IDs you need, temporary versus permanent numbers, and how to avoid fixers and fake SSS assistance."),
 example="SSS ONLINE ASSISTANCE: SSS number, loan, password reset, UMID. ₱300 only! Send SSS number, My.SSS user ID at password para ma-process.",
 lead=(f"Nakukuha ang SSS number <strong>online sa {SSS}</strong>. Ayon sa SSS, <strong>libre ang serbisyo nila</strong>, maliban sa pagpapalit ng UMID card. Walang dahilan para magbayad sa \"online assistance.\"",
       f"You can get an SSS number <strong>online at {SSS}</strong>. The SSS says <strong>its services are free</strong>, except for replacing a UMID card. There is no reason to pay for \"online assistance.\""),
 facts=[(("Bayad","Fee"),("Libre ang pagkuha ng number","The number is free")),
        (("Saan","Where"),(f"{SSS} o E-Center sa SSS branch", f"{SSS} or the E-Center at an SSS branch")),
        (("Tandaan","Remember"),("Isang SSS number lang habambuhay","One SSS number for life"))],
 lists=[
  dict(id="online", h=("Ihanda bago mag-apply online","Prepare before applying online"), items=[
    ("Sariling email address na nabubuksan mo","Your own email address that you can open"),
    ("Cellphone number mo","Your cellphone number"),
    ("Buong pangalan, birthday at lugar ng kapanganakan, ayon sa birth certificate","Full name, birthday and place of birth, as on your birth certificate"),
    ("Pangalan at birthday ng mga magulang, asawa at anak (beneficiaries)","Names and birthdays of your parents, spouse and children (beneficiaries)"),
    ("Litrato o PDF ng PSA birth certificate o primary ID, hanggang 3MB","A photo or PDF of your PSA birth certificate or a primary ID, up to 3MB")]),
  dict(id="permanent", h=("Para maging permanent ang number","To make the number permanent"), items=[
    ("PSA birth certificate, o isang primary ID gaya ng National ID, passport, driver's license, NBI clearance o postal ID","PSA birth certificate, or one primary ID such as a National ID, passport, driver's license, NBI clearance or postal ID"),
    ("I-upload ito habang nag-aapply, o dalhin sa SSS branch pagkatapos","Upload it while applying, or bring it to an SSS branch afterward")])],
 steps=[
    (f"Sa {SSS}, piliin ang \"Apply for an SS Number Online.\"", f"At {SSS}, choose \"Apply for an SS Number Online.\""),
    ("Buksan ang link sa email mo <strong>sa loob ng 5 araw</strong>. Tingnan din ang spam folder.","Open the link in your email <strong>within 5 days</strong>. Check your spam folder too."),
    ("Punan ang form, suriin ang bawat detalye, at i-generate ang number.","Fill out the form, check every detail, and generate the number."),
    ("I-save ang SS Number Slip at E-1 form na ipapadala sa email.","Save the SS Number Slip and E-1 form sent to your email."),
    ("I-activate ang My.SSS account mo sa loob ng 30 araw.","Activate your My.SSS account within 30 days.")],
 flags=[
    ("<strong>Hinihingi ang My.SSS user ID at password.</strong> Kapag nakuha nila ito, puwede silang mag-loan sa pangalan mo. Hindi ito hinihingi ng totoong taga-SSS.","<strong>Asking for your My.SSS user ID and password.</strong> With these they could borrow in your name. Real SSS staff don't ask for them."),
    ("<strong>Facebook group na may bayad na \"SSS assistance.\"</strong> Babala ng SSS, posibleng nangongolekta lang ng datos ang mga ito.","<strong>Facebook groups with paid \"SSS assistance.\"</strong> The SSS warns these may exist only to harvest data."),
    ("<strong>\"Mapapabilis namin ang loan o benefits mo.\"</strong> Kapag nakipagsabwatan ka sa fixer, puwede ka ring managot.","<strong>\"We can speed up your loan or benefits.\"</strong> If you collude with a fixer, you can be held liable too.")],
 faq=[
    (("Ano ang pagkakaiba ng temporary at permanent?","What's the difference between temporary and permanent?"),("Pang-hulog lang ang temporary. Permanent ang kailangan bago makapag-loan o makakuha ng benefits.","A temporary number is only for paying contributions. You need a permanent one for loans and benefits.")),
    (("Saan irereport ang SSS fixer?","Where do I report an SSS fixer?"),('Sa SSS Special Investigation Department: <a href="mailto:fid@sss.gov.ph">fid@sss.gov.ph</a> o <a href="tel:+63289247370">(02) 8924-7370</a>.','The SSS Special Investigation Department: <a href="mailto:fid@sss.gov.ph">fid@sss.gov.ph</a> or <a href="tel:+63289247370">(02) 8924-7370</a>.'))],
 sources=[
    ("https://www.sss.gov.ph/?p=72","SSS: Become an SSS Member"),
    ("https://www.sss.gov.ph/?p=55","SSS: Warning against fixers and scammers")]),

dict(
 slug="philhealth", icon="🏥", name=("PhilHealth","PhilHealth"),
 title=("PhilHealth ID at MDR: Checklist at Iwas Fixer","PhilHealth ID and MDR: Checklist Without a Fixer"),
 short=("Walang bayad ang PhilHealth ID at MDR. Narito ang dadalhin.","The PhilHealth ID and MDR are free. Here's what to bring."),
 desc=("Checklist sa PhilHealth: PMRF, valid ID, pagdagdag ng dependents at MDR. Libre ang PhilHealth ID at MDR, kaya huwag magbayad sa fixer.",
       "PhilHealth checklist: PMRF, valid ID, adding dependents and the MDR. The PhilHealth ID and MDR are free, so never pay a fixer."),
 example="PhilHealth ID at MDR, rush! No need pumunta sa office. ₱250 lang, send full name, birthday at pirma. Tatak PhilHealth po ito.",
 lead=("<strong>Walang bayad ang PhilHealth ID at Member Data Record (MDR)</strong>, ayon mismo sa PhilHealth. Kung may naniningil para dito, fixer iyon. Ang binabayaran mo lang ay ang sariling kontribusyon mo.",
       "<strong>The PhilHealth ID and Member Data Record (MDR) are free</strong>, according to PhilHealth itself. Anyone charging for them is a fixer. The only thing you pay is your own contribution."),
 facts=[(("Bayad","Fee"),("Libre ang registration, ID at MDR","Registration, ID and MDR are free")),
        (("Saan","Where"),(f"PhilHealth office, PhilHealth Express, Member Portal sa {PHIC}, o eGovPH app", f"PhilHealth office, PhilHealth Express, the Member Portal at {PHIC}, or the eGovPH app")),
        (("Form","Form"),("PMRF (PhilHealth Member Registration Form), libre sa office at website","PMRF (PhilHealth Member Registration Form), free at the office and website"))],
 lists=[
  dict(id="bago", pick=("Bagong miyembro","New member"), h=("Bagong miyembro","New member"), items=[
    ("PMRF na kumpleto ang sagot at may pirma (magdala ng 2 kopya)","A completed and signed PMRF (bring 2 copies)"),
    ("Valid ID na may litrato: original at photocopy","A valid photo ID: original and photocopy"),
    ("PSA birth certificate, lalo na kung wala kang valid ID","PSA birth certificate, especially if you have no valid ID"),
    ("Kung self-employed: patunay ng kita, o ang kita na idedeklara mo sa PMRF","If self-employed: proof of income, or the income you will declare on the PMRF")]),
  dict(id="dependents", pick=("Magdagdag ng dependents","Add dependents"), h=("Magdagdag o magtama ng dependents","Adding or correcting dependents"), items=[
    ("PMRF na naka-check ang updating","A PMRF marked for updating"),
    ("Valid ID mo: original at photocopy","Your valid ID: original and photocopy"),
    ("Para sa asawa: marriage certificate","For a spouse: marriage certificate"),
    ("Para sa anak: birth certificate","For a child: birth certificate"),
    ("Kung kinatawan ang pupunta: ID rin niya, original at photocopy, at authorization letter","If a representative goes: their ID too, original and photocopy, and an authorization letter")]),
  dict(id="hirap", pick=("Hindi kayang maghulog","Can't afford contributions"), h=("Kung hindi kayang maghulog","If you can't afford contributions"), items=[
    ("Pumunta sa social worker ng munisipyo o city hall (o DSWD) para sa assessment","See the social worker at your municipal or city hall (or DSWD) for an assessment"),
    ("Certificate of indigency o case study mula sa licensed social worker","Certificate of indigency or case study from a licensed social worker")])],
 steps=[
    ("Kumuha ng PMRF sa PhilHealth office o i-download sa official website. Huwag bumili ng form.","Get a PMRF at a PhilHealth office or download it from the official website. Never buy the form."),
    ("Ipasa ito sa office kasama ang requirements, o mag-register sa Member Portal o eGovPH app.","Submit it at the office with the requirements, or register through the Member Portal or eGovPH app."),
    ("Hingin ang MDR mo at suriin kung tama ang pangalan, birthday at dependents.","Ask for your MDR and check that the name, birthday and dependents are right."),
    ("Kung ikaw ang naghuhulog: kunin ang Statement of Premium Account (SPA) bago magbayad. Ayon sa PhilHealth, required na ito simula January 1, 2027.","If you pay your own contributions: get your Statement of Premium Account (SPA) before paying. PhilHealth says it is fully required from January 1, 2027.")],
 flags=[
    ("<strong>May bayad ang ID o MDR.</strong> Libre ang dalawang ito. Nagkaroon na ng mga kaso ng pekeng PhilHealth ID na galing sa fixer.","<strong>Charging for the ID or MDR.</strong> Both are free. There have been cases of fake PhilHealth IDs that came from fixers."),
    ("<strong>\"Kami na ang maghuhulog para sa iyo.\"</strong> Baka hindi pumasok ang pera mo, at malalaman mo lang ito kapag nasa ospital ka na.","<strong>\"We'll pay your contributions for you.\"</strong> Your money may never be posted, and you may only find out at the hospital."),
    ("<strong>Pekeng resibo.</strong> Magbayad lang sa PhilHealth o accredited collecting agent, at tingnan sa Member Portal kung pumasok ang hulog.","<strong>Fake receipts.</strong> Pay only PhilHealth or an accredited collecting agent, and check the Member Portal to see if it was posted.")],
 faq=[
    (("Alin ang mas mahalaga sa ospital, ID o MDR?","Which matters more at the hospital, the ID or the MDR?"),("Ihanda pareho. Nasa MDR ang listahan ng dependents mo, kaya siguraduhing updated ito bago pa may magkasakit.","Have both ready. The MDR lists your dependents, so keep it updated before anyone gets sick.")),
    (("Saan irereport ang PhilHealth fixer?","Where do I report a PhilHealth fixer?"),('Sa PhilHealth: <a href="mailto:actioncenter@philhealth.gov.ph">actioncenter@philhealth.gov.ph</a> o <a href="tel:+63286622588">(02) 8662-2588</a>.','PhilHealth: <a href="mailto:actioncenter@philhealth.gov.ph">actioncenter@philhealth.gov.ph</a> or <a href="tel:+63286622588">(02) 8662-2588</a>.'))],
 sources=[
    ("https://newsinfo.inquirer.net/1950929/philhealth-reminds-public-getting-an-id-and-mdr-are-free-of-charge/amp","Inquirer: PhilHealth ID and MDR are free of charge (June 12, 2024)"),
    ("https://www.philhealth.gov.ph/circulars/2026/TS-PC-2026-0011-Filipino.pdf","PhilHealth Circular 2026-0011: Tamang Sagot (Filipino)"),
    ("https://www.philhealth.gov.ph/arta/articles/handbook/external/MemberManagementGroup_ExternalServices_PCC2024Volume7_1stEdition.pdf","PhilHealth Citizen's Charter: Member Management Group"),
    ("https://www.philhealth.gov.ph/news/2023/anti-cybercrime.pdf","PhilHealth: fake IDs and fixers (2023)")]),

dict(
 slug="pag-ibig", icon="🏠", name=("Pag-IBIG MID number","Pag-IBIG MID number"),
 title=("Pag-IBIG MID Number: Checklist at Iwas Fixer","Pag-IBIG MID Number: Checklist Without a Fixer"),
 short=("Libre ang registration. Magkaiba ang RTN at MID, at ito ang ginagamit na panloloko.","Registration is free. The RTN and MID are different, and scammers use that."),
 desc=("Checklist sa Pag-IBIG registration: paano kunin ang RTN at permanent na MID number online, anong detalye ang ihahanda, at paano iiwas sa fixer.",
       "Pag-IBIG registration checklist: how to get your RTN and permanent MID number online, what details to prepare, and how to avoid fixers."),
 example="Need Pag-IBIG MID number today? ₱200 lang, 10 minutes! Housing loan assistance din, sure approval kahit walang income. PM po.",
 lead=(f"Libre at online ang Pag-IBIG registration. Magsimula sa <strong>{HDMF}</strong>. Bibigyan ka agad ng <strong>RTN</strong> (pansamantala), at pagkalipas ng <strong>2 hanggang 3 working days</strong>, makikita mo na ang permanent na <strong>MID number</strong>.",
       f"Pag-IBIG registration is free and online. Start at <strong>{HDMF}</strong>. You get an <strong>RTN</strong> (temporary) right away, and after <strong>2 to 3 working days</strong> you can look up your permanent <strong>MID number</strong>."),
 facts=[(("Bayad","Fee"),("Libre ang registration at MID number","Registration and the MID number are free")),
        (("Saan","Where"),(f"Virtual Pag-IBIG mula sa {HDMF}, o Pag-IBIG branch", f"Virtual Pag-IBIG from {HDMF}, or a Pag-IBIG branch")),
        (("Tagal","How long"),("2 hanggang 3 working days bago lumabas ang MID","2 to 3 working days for the MID"))],
 lists=[
  dict(id="online", h=("Ihanda para sa online registration","Prepare for online registration"), items=[
    ("Buong pangalan, kasama ang middle name, at birthday, kapareho ng nasa birth certificate","Full name including middle name, and birthday, exactly as on your birth certificate"),
    ("National ID, kung mayroon (mas mabilis ang pag-fill out)","National ID, if you have one (filling out is faster)"),
    ("Cellphone number at email address na sarili mo","Your own cellphone number and email address"),
    ("Address, at detalye ng employer o hanapbuhay","Address, and details of your employer or livelihood"),
    ("Pangalan at birthday ng mga tagapagmana (heirs)","Names and birthdays of your heirs")]),
  dict(id="branch", h=("Kung sa branch magpaparehistro","If registering at a branch"), items=[
    ("Isang valid ID (halimbawa: National ID, passport, driver's license, postal ID)","One valid ID (for example: National ID, passport, driver's license, postal ID)"),
    ("Photocopy ng ID","A photocopy of the ID")]),
  dict(id="mid", h=("Para makuha ang permanent na MID","To get your permanent MID"), items=[
    ("RTN (i-screenshot ito pagkatapos mag-register)","Your RTN (take a screenshot after registering)"),
    ("Apelyido at birthday","Last name and birthday"),
    ("Hintayin muna ang 2 hanggang 3 working days","Wait 2 to 3 working days first")])],
 steps=[
    (f"Sa {HDMF}, i-click ang Virtual Pag-IBIG, tapos \"Be a Member\" at \"Register.\"", f"At {HDMF}, click Virtual Pag-IBIG, then \"Be a Member\" and \"Register.\""),
    ("Punan ang form, suriin, at i-save ang RTN.","Fill out the form, check it, and save the RTN."),
    ("Pagkalipas ng 2 hanggang 3 working days, bumalik at piliin ang \"Verify MID Number.\"","After 2 to 3 working days, go back and choose \"Verify MID Number.\""),
    ("Isulat ang MID at ibigay sa HR. Isang beses ka lang magre-register habambuhay.","Write down the MID and give it to HR. You register only once in your life.")],
 flags=[
    ("<strong>\"MID in 10 minutes\" na may bayad.</strong> Madalas ay RTN lang ang ibibigay, na libre mo namang makukuha.","<strong>A paid \"MID in 10 minutes.\"</strong> Often you only get an RTN, which you could have had for free."),
    ("<strong>\"Sure approval\" sa loan kahit walang income.</strong> Walang fixer na makakapangako ng approval. Pekeng papel ang kapalit nito.","<strong>\"Sure approval\" on a loan even without income.</strong> No fixer can promise approval. It means fake papers."),
    (f"<strong>Link mula sa chat.</strong> Hindi .gov.ph ang address ng Virtual Pag-IBIG (pagibigfundservices.com), kaya madaling gayahin. Dumaan palagi sa {HDMF}.", f"<strong>Links sent by chat.</strong> The Virtual Pag-IBIG address (pagibigfundservices.com) is not a .gov.ph site, so it is easy to imitate. Always go through {HDMF}.")],
 faq=[
    (("Puwede ko bang ibigay ang RTN sa HR?","Can I give HR my RTN?"),("Pansamantala lang ang RTN. Kunin ang MID pagkalipas ng ilang araw at iyon ang ibigay.","The RTN is only temporary. Get the MID after a few days and give them that.")),
    (("Nakalimutan ko ang MID ko. Magre-register ba ulit?","I forgot my MID. Do I register again?"),("Hindi. Gamitin ang \"Verify MID Number,\" o magtanong sa branch o sa official na Pag-IBIG Facebook page.","No. Use \"Verify MID Number,\" or ask a branch or the official Pag-IBIG Facebook page."))],
 sources=[
    ("https://philstarlife.com/news-and-views/457371-pagibig-online-application-guide-for-first-timers","PhilSTAR L!fe: How to register with Pag-IBIG as a first-timer (May 6, 2026)"),
    ("https://sweldoph.com/guides/pagibig-registration","SweldoPH: Pag-IBIG Registration 2026"),
    ("https://www.pagibigfund.gov.ph/FAQ_VP.html","Pag-IBIG Fund: Virtual Pag-IBIG FAQs")]),
]

UI = dict(
 crumb=("Papeles nang walang fixer","Papers without a fixer"),
 need=("✅ Checklist: ano ang ihahanda","✅ Checklist: what to prepare"),
 pick=("Lagyan ng tsek ang nakahanda na. Naka-save ito sa phone mo lang.","Tick what you already have. This is saved only on your device."),
 steps=("👣 Paano kumuha","👣 How to get it"),
 flags=("🚩 Palatandaan ng fixer o scammer","🚩 Signs of a fixer or scammer"),
 faq=("❓ Karaniwang tanong","❓ Common questions"),
 src=("Pinagkunan","Sources"),
 saw=("Ganito ang itsura ng alok ng fixer:","What a fixer's offer looks like:"),
 done=("{d} sa {t} ang handa","{d} of {t} ready"),
 reset=("Burahin ang tsek","Clear ticks"), prnt=("🖨️ I-print","🖨️ Print"),
 which=("Alin ka rito?","Which one are you?"), allb=("Ipakita lahat","Show all"),
 jump=("Lumipat sa","Jump to"),
 nav=(("checklist",("Checklist","Checklist")),("paano",("Paano","How to")),("fixer",("Iwas fixer","Avoid fixers")),("report",("I-report","Report")),("tanong",("Tanong","Questions"))),
 share=("📤 I-share","📤 Share"), copied=("✅ Nakopya ang link","✅ Link copied"), fb=("Facebook","Facebook"),
 sharep=("May kakilala kang kukuha ng papeles? I-share ito para makaiwas siya sa fixer.","Know someone who needs these papers? Share this so they can avoid fixers."),
 off=("📥 Naka-save na sa device na ito. Mabubuksan mo kahit walang internet.","📥 Saved on this device. You can open it without internet."),
 more=("Ibang papeles","Other papers"),
 rep_h=("🚨 May fixer? I-report","🚨 Met a fixer? Report it"),
 chk=("Huling na-check: "+CHECKED[0]+". Puwedeng magbago ang bayad at requirements, kaya tingnan din ang official na website bago umalis ng bahay. Hindi konektado ang Dunong sa alinmang ahensya ng gobyerno.",
      "Last checked: "+CHECKED[1]+". Fees and requirements can change, so also check the official website before you leave home. Dunong is not connected with any government agency."),
)

REPORT = (
 '<ul class="contacts"><li><strong>ARTA</strong> (Anti-Red Tape Authority): <a class="tel" href="tel:12782">📞 1-ARTA (12782)</a> · <a href="mailto:complaints@arta.gov.ph">✉️ complaints@arta.gov.ph</a></li>'
 '<li><strong>Citizens\' Complaint Center</strong>: <a class="tel" href="tel:8888">📞 8888</a></li>'
 '<li><strong>{x}</strong>: <a class="tel" href="tel:1326">📞 1326</a> (CICC)</li></ul>')
def report(i): return REPORT.replace("{x}", ("Kung online scam o nawalan ka ng pera","If it was an online scam or you lost money")[i])

HUB = dict(
 title=("Papeles sa Gobyerno: Checklist Nang Walang Fixer","Government Papers: Checklists Without a Fixer"),
 desc=("Libreng checklist sa PSA birth certificate, NBI clearance, passport, SSS, PhilHealth at Pag-IBIG, at paano iiwas sa fixer at scammer. Mabubuksan kahit offline.",
       "Free checklists for a PSA birth certificate, NBI clearance, passport, SSS, PhilHealth and Pag-IBIG, and how to avoid fixers and scammers. Works offline."),
 pill=("Libre · Gumagana kahit offline","Free · Works offline"),
 h1=("Kumuha ng papeles nang walang fixer.","Get your papers without a fixer."),
 p=("Kapag alam mo ang requirements at totoong bayad, wala nang maibebenta sa iyo ang fixer. Piliin ang papeles na kailangan mo.",
    "Once you know the requirements and the real fee, a fixer has nothing to sell you. Pick the paper you need."),
)

def share(i, base, slug=""):
    from urllib.parse import quote
    u = "https://bantay.dunong.org" + base + slug
    return (f'<div class="pshare"><p>{UI["sharep"][i]}</p><button type="button" class="btn ghost small" id="pshare" hidden data-url="{u}" data-copied="{UI["copied"][i]}">{UI["share"][i]}</button> '
            f'<a class="btn ghost small" href="https://www.facebook.com/sharer/sharer.php?u={quote(u, safe="")}" target="_blank" rel="noopener">{UI["fb"][i]}</a></div>')

def jump(i, items):
    return f'<nav class="jump" aria-label="{UI["jump"][i]}">' + "".join(f'<a href="#{k}">{n[i]}</a>' for k, n in items) + "</nav>"

HUBNAV = (("sino",("Sino ang fixer","Who is a fixer")),("iwas",("5 paraan","5 ways")),("sites",("Official websites","Official websites")),("naibigay",("Naibigay ko na","Already paid")),("report",("I-report","Report")))

def hub_body(i, base):
    t = lambda p: p[i]
    cards = "".join(f'<a class="gcard" href="{base}{d["slug"]}"><strong><span aria-hidden="true">{d["icon"]}</span> {t(d["name"])}</strong><span>{t(d["short"])}</span></a>' for d in DOCS)
    rows = [
      (("PSA (outlet at appointment)","PSA (outlets and appointments)"), PSA), (("PSA (order online)","PSA (online orders)"), f"{SERB}<br>{HELPL}"),
      (same("NBI clearance"), NBI), (same("Passport"), PASSPORT), (same("SSS"), SSS), (same("PhilHealth"), PHIC),
      (same("Pag-IBIG"), HDMF)]
    table = "".join(f"<tr><th scope=\"row\">{t(n)}</th><td>{u}</td></tr>" for n, u in rows)
    if i == 0:
        txt = f"""
<h2 id="sino">Sino ang fixer?</h2>
<p>Ang fixer ay taong nangangakong mapapabilis ang papeles mo kapalit ng bayad, may kakilala man siya sa loob o wala. Bawal ito sa ilalim ng <strong>RA 11032</strong>. Ang parusa ay 1 hanggang 6 na taong kulong at multang ₱500,000 hanggang ₱2,000,000. {a(FIXERLAW, "Basahin ang tungkol sa batas")}.</p>
<h2 id="iwas">5 paraan para makaiwas</h2>
<ol>
<li><strong>I-type mismo ang address</strong> ng official website. Huwag dumaan sa ad, Facebook post o link sa chat.</li>
<li><strong>Alamin ang totoong bayad.</strong> Tingnan sa {a(FEES, "Presyo ng Papeles")} ng Dunong Presyo.</li>
<li><strong>Sa cashier o official payment channel lang magbayad</strong>, at humingi ng official receipt. Huwag sa personal na GCash.</li>
<li><strong>Huwag ipadala ang ID, selfie, pirma, password o OTP</strong> sa hindi mo kilala. Puwede itong gamitin sa loan o account na nakapangalan sa iyo.</li>
<li><strong>Magtanong sa information desk o guard na naka-uniform</strong>, hindi sa lumalapit sa iyo sa labas ng office.</li>
</ol>
<h2 id="sites">Mga official na website</h2>
<p>Karaniwang nagtatapos sa <strong>.gov.ph</strong> ang website ng gobyerno. Hindi sakop nito ang dalawang site para sa online order ng PSA documents, kaya tandaan ang eksaktong address.</p>
<table class="sites"><tbody>{table}</tbody></table>
<h2>May official na app din: eGovPH</h2>
<p>Libre ang <strong>eGovPH</strong>, ang app ng gobyerno (gawa ng DICT). Doon puwedeng magsimula ng NBI clearance appointment, mag-request ng PSA documents, at buksan ang SSS, PhilHealth at Pag-IBIG. Kailangan ng National ID details at selfie para ma-verify. I-download lang ito sa Google Play o App Store, hindi sa link na galing sa chat. {a(EGOV, "Basahin ang gabay sa eGovPH")}.</p>
<h2 id="naibigay">Naibigay mo na ang ID o pera sa fixer?</h2>
<ul>
<li>Itigil ang pagbabayad, kahit sabihing "kulang na lang ng konti."</li>
<li>I-screenshot ang usapan, pangalan, number at resibo.</li>
<li>Palitan agad ang password na naibigay mo, at tawagan ang bangko o e-wallet kung nagpadala ka ng pera.</li>
<li>Huwag gamitin ang dokumentong galing sa fixer. Kung peke ito, ikaw ang puwedeng managot.</li>
</ul>
<p><a href="/na-scam-ako">Sundin ang step-by-step na gagawin →</a></p>
<h2 id="report">{UI['rep_h'][0]}</h2>
{report(0)}
<h2>First-time jobseeker ka ba?</h2>
<p>May mga papeles na libre para sa iyo sa ilalim ng RA 11261, kasama ang NBI clearance at PSA birth certificate. {a(JOBSEEKER, "Tingnan kung ano ang sakop")}.</p>"""
    else:
        txt = f"""
<h2 id="sino">Who counts as a fixer?</h2>
<p>A fixer is someone who promises to speed up your papers for money, whether or not they really know someone inside. This is illegal under <strong>RA 11032</strong>. The penalty is 1 to 6 years in prison and a fine of ₱500,000 to ₱2,000,000. {a(FIXERLAW, "Read about the law")}.</p>
<h2 id="iwas">5 ways to stay safe</h2>
<ol>
<li><strong>Type the official website address yourself.</strong> Don't go through an ad, a Facebook post or a link in a chat.</li>
<li><strong>Know the real fee.</strong> Check {a(FEES, "Presyo ng Papeles")} on Dunong Presyo.</li>
<li><strong>Pay only at the cashier or an official payment channel</strong>, and ask for an official receipt. Never pay a personal GCash account.</li>
<li><strong>Don't send your ID, selfie, signature, password or OTP</strong> to a stranger. They can be used for loans or accounts in your name.</li>
<li><strong>Ask the information desk or a uniformed guard</strong>, not someone who approaches you outside the office.</li>
</ol>
<h2 id="sites">Official websites</h2>
<p>Government websites usually end in <strong>.gov.ph</strong>. The two sites for ordering PSA documents online don't, so remember their exact addresses.</p>
<table class="sites"><tbody>{table}</tbody></table>
<h2>There is an official app too: eGovPH</h2>
<p><strong>eGovPH</strong> is the government's free app (made by the DICT). You can start an NBI clearance appointment, request PSA documents, and open SSS, PhilHealth and Pag-IBIG there. You need your National ID details and a selfie to get verified. Download it only from Google Play or the App Store, never from a link in a chat. {a(EGOV, "Read an eGovPH guide")}.</p>
<h2 id="naibigay">Already gave a fixer your ID or money?</h2>
<ul>
<li>Stop paying, even if they say "just a little more."</li>
<li>Screenshot the chat, name, number and receipts.</li>
<li>Change any password you shared right away, and call your bank or e-wallet if you sent money.</li>
<li>Don't use a document that came from a fixer. If it is fake, you may be the one held liable.</li>
</ul>
<p><a href="/en/scammed">Follow the step-by-step help →</a></p>
<h2 id="report">{UI['rep_h'][1]}</h2>
{report(1)}
<h2>Are you a first-time jobseeker?</h2>
<p>Some papers are free for you under RA 11261, including an NBI clearance and a PSA birth certificate. {a(JOBSEEKER, "See what is covered")}.</p>"""
    return f"""
<section class="hero"><span class="pill">{t(HUB['pill'])}</span><h1>{t(HUB['h1'])}</h1><p>{t(HUB['p'])}</p></section>
<p class="offline" id="offline" hidden>{t(UI['off'])}</p>
<div class="grid">{cards}</div>
{jump(i, HUBNAV)}
<article>{txt}
{share(i, base)}
<h2>{t(UI['src'])}</h2>
<ul><li>{a("https://lawphil.net/statutes/repacts/ra2018/ra_11032_2018.html", "Republic Act No. 11032 (Lawphil)")}</li><li>{a(FIXERLAW, "Dunong Presyo: Iwas fixer")}</li><li>{a(FEES, "Dunong Presyo: Presyo ng Papeles")}</li></ul>
<p class="note">{t(UI['chk'])}</p></article>
"""

def doc_body(d, i, base, home):
    t = lambda p: p[i]
    facts = "".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in d["facts"])
    lists = ""
    for l in d["lists"]:
        lis = ""
        for n, it in enumerate(l["items"]):
            k = f'{d["slug"]}-{l["id"]}-{n}'
            lis += f'<li><label><input type="checkbox" data-k="{k}"><span>{t(it)}</span></label></li>'
        lists += f'<section class="plist" id="{l["id"]}"><h3>{t(l["h"])} <span class="cnt" aria-live="polite"></span></h3><ul>{lis}</ul></section>'
    picker = ""
    if d["lists"][0].get("pick"):
        picker = (f'<div class="ppick" id="ppick" role="group" aria-label="{t(UI["which"])}" hidden><strong>{t(UI["which"])}</strong>'
                  + "".join(f'<button type="button" class="chip" data-list="{l["id"]}" aria-pressed="false">{t(l["pick"])}</button>' for l in d["lists"])
                  + f'<button type="button" class="chip all" data-list="" aria-pressed="true">{t(UI["allb"])}</button></div>')
    ex = d.get("extra")
    nav = list(UI["nav"])
    if ex: nav.insert(1, (ex["id"], ex["nav"]))
    extra = f'<h2 id="{ex["id"]}">{t(ex["h"])}</h2>{t(ex["body"])}' if ex else ""
    steps = "".join(f"<li>{t(s)}</li>" for s in d["steps"])
    flags = "".join(f"<li>{t(s)}</li>" for s in d["flags"])
    faq = "".join(f"<h3>{t(q)}</h3><p>{t(r)}</p>" for q, r in d["faq"])
    src = "".join(f"<li>{a(u, html.escape(n, quote=False))}</li>" for u, n in d["sources"])
    others = "".join(f'<a class="gcard" href="{base}{o["slug"]}"><strong><span aria-hidden="true">{o["icon"]}</span> {t(o["name"])}</strong><span>{t(o["short"])}</span></a>' for o in DOCS if o is not d)
    return f"""
<div class="crumbs"><a href="{home}">Dunong Bantay</a> › <a href="{base}">{t(UI['crumb'])}</a></div>
<article class="papel">
<h1>{t(d['title'])}</h1>
<p class="lead">{t(d['lead'])}</p>
<p class="offline" id="offline" hidden>{t(UI['off'])}</p>
<dl class="facts">{facts}</dl>
{jump(i, nav)}
<h2 id="checklist">{t(UI['need'])}</h2>
<p class="note tick">{t(UI['pick'])}</p>
{picker}
<div id="lists" data-done="{t(UI['done'])}">{lists}</div>
<p class="ptools"><button type="button" class="btn ghost small" id="preset">{t(UI['reset'])}</button> <button type="button" class="btn ghost small" id="pprint">{t(UI['prnt'])}</button></p>
{extra}
<h2 id="paano">{t(UI['steps'])}</h2><ol>{steps}</ol>
<h2 id="fixer">{t(UI['flags'])}</h2>
<p class="note">{t(UI['saw'])}</p>
<div class="example-msg">{html.escape(d['example'])}</div>
<ul>{flags}</ul>
<h2 id="report">{t(UI['rep_h'])}</h2>
{report(i)}
<h2 id="tanong">{t(UI['faq'])}</h2>{faq}
{share(i, base, d['slug'])}
<h2>{t(UI['src'])}</h2><ul>{src}</ul>
<p class="note">{t(UI['chk'])}</p>
</article>
<h2>{t(UI['more'])}</h2>
<div class="grid">{others}</div>
"""

HEAD = '<link rel="stylesheet" href="/papeles.css?v=2">\n<script src="/papeles.js?v=2" defer></script>\n'
BASES = {"fil": "/papeles/", "en": "/en/papers/"}
URLS = [b + s for b in BASES.values() for s in [""] + [d["slug"] for d in DOCS]]
ASSETS = ["/papeles.css?v=2", "/papeles.js?v=2"]

def promo(lang):
    i = 0 if lang == "fil" else 1
    return (f'<a class="sos" style="background:#e7f5ec;border-color:#2e7d4f" href="{BASES[lang]}"><strong style="color:#246640">📄 '
            + ("Kukuha ng papeles? Iwas fixer", "Getting government papers? Skip the fixer")[i] + '</strong><span style="color:#2b2521">'
            + ("Checklist sa PSA, NBI, passport, SSS, PhilHealth at Pag-IBIG. Mabubuksan kahit offline →",
               "Checklists for PSA, NBI, passport, SSS, PhilHealth and Pag-IBIG. Works offline →")[i] + '</span></a>')

def build(page, site):
    for i, lang in enumerate(("fil", "en")):
        base, other, home = BASES[lang], BASES["en" if lang == "fil" else "fil"], ("/", "/en/")[i]
        org = {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}
        page(base[1:] + "index", HUB["title"][i] + " | Dunong Bantay", HUB["desc"][i], hub_body(i, base), lang=lang,
             alt=other, active="guides", extra_head=HEAD)
        for d in DOCS:
            schema = {"@context": "https://schema.org", "@type": "Article", "headline": d["title"][i], "description": d["desc"][i],
                      "inLanguage": lang, "datePublished": PUBLISHED, "dateModified": MODIFIED, "author": org, "publisher": org,
                      "mainEntityOfPage": site + base + d["slug"]}
            page(base[1:] + d["slug"], d["title"][i] + " | Dunong Bantay", d["desc"][i], doc_body(d, i, base, home),
                 schema=schema, lang=lang, alt=other + d["slug"], active="guides", extra_head=HEAD)
