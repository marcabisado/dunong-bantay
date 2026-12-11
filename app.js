/* Dunong Bantay — checker page UI */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var input = $('msg'), out = $('result'), last = null;
  var EN = (document.documentElement.lang || '').toLowerCase().indexOf('en') === 0;
  var T = function (fil, en) { return EN ? en : fil; };
  var P = EN ? '/en' : '';   // English pages live under /en/

  var EXAMPLES = EN ? {
    'GCash text': 'GCash: Your account will be suspended within 24 hours. Verify now at gcash-verify-ph.xyz/login to avoid deactivation.',
    'Job offer': 'Hi! We are hiring part time. Just like and follow on TikTok and earn P500-P3,000 per day. Add our HR on Telegram t.me/hr_anna',
    'Parcel': 'PHLPost: Your parcel is on hold due to incomplete address. Pay P45 redelivery fee: bit.ly/3xPhl',
    'Friend': 'Hey can I borrow 2k? Emergency lang, I will send it back later promise. Pa-gcash na lang here 09171234567',
    'Cash aid': 'DSWD AKAP: You will receive P5,000 ayuda. Register here: dswd-ayuda.online/form'
  } : {
    'GCash text': 'GCash: Your account will be suspended within 24 hours. Verify now at gcash-verify-ph.xyz/login to avoid deactivation.',
    'Job offer': 'Hi! We are hiring part time. Like and follow lang sa TikTok, kikita ka ng P500-P3,000 per day. Add our HR on Telegram t.me/hr_anna',
    'Parcel': 'PHLPost: Your parcel is on hold due to incomplete address. Pay P45 redelivery fee: bit.ly/3xPhl',
    'Kaibigan': 'Uy pahiram muna 2k, send ko mamaya promise, emergency lang. Pa-gcash na lang dito 09171234567',
    'Ayuda': 'DSWD AKAP: Makakatanggap ka ng P5,000 ayuda. Mag-register dito: dswd-ayuda.online/form'
  };

  var VERDICT = EN ? {
    red:    { dot: '🔴', title: 'High risk', sub: 'Many signs of a scam. Don’t click, don’t pay, and don’t give out any information.' },
    yellow: { dot: '🟡', title: 'Be careful', sub: 'Some parts look suspicious. Verify first before you do anything.' },
    green:  { dot: '🟢', title: 'No common warning signs found', sub: 'That doesn’t mean it is 100% safe. No checker catches everything.' }
  } : {
    red:    { dot: '🔴', title: 'Mataas ang panganib', sub: 'Maraming palatandaan ng scam. Huwag i-click, huwag magbayad, huwag magbigay ng impormasyon.' },
    yellow: { dot: '🟡', title: 'Mag-ingat', sub: 'May ilang kahina-hinalang bahagi. I-verify muna bago kumilos.' },
    green:  { dot: '🟢', title: 'Walang nakitang karaniwang palatandaan', sub: 'Pero hindi ibig sabihin na 100% ligtas. Walang checker na nakakahuli ng lahat.' }
  };

  function todo(r) {
    var t = [];
    if (r.level === 'red') {
      t.push(T('Huwag i-click ang link at huwag mag-reply.', 'Don’t click the link and don’t reply.'));
      t.push(T('Huwag magbayad, at huwag ibigay ang OTP, MPIN, password, o ID mo.', 'Don’t pay, and don’t give your OTP, MPIN, password or ID.'));
      t.push(T('I-block ang sender at i-report bilang spam/scam sa app na ginamit (SMS, Messenger, Viber, atbp.).', 'Block the sender and report it as spam/scam in the app it came through (SMS, Messenger, Viber, etc.).'));
      t.push(T('Kung nakapagbigay ka na ng code o pera: tawagan AGAD ang bangko o e-wallet mo gamit ang official app nila, at tumawag sa 1326.', 'If you already gave a code or money: contact your bank or e-wallet IMMEDIATELY through their official app, and call 1326.'));
    } else if (r.level === 'yellow') {
      t.push(T('Huwag magmadali. Ang pagmamadali ang gusto ng scammer.', 'Don’t rush. Rushing is exactly what scammers want.'));
      t.push(T('I-verify sa ibang paraan: buksan mismo ang official app o website, o tawagan ang tao sa number na alam mo na.', 'Verify another way: open the official app or website yourself, or call the person on a number you already know.'));
      t.push(T('Huwag pa ring ibigay ang OTP, MPIN, o ID mo.', 'Still don’t give out your OTP, MPIN or ID.'));
      t.push(T('Kung may duda pa rin, magtanong sa kapamilya o tumawag sa 1326.', 'If you’re still unsure, ask a family member or call 1326.'));
    } else {
      t.push(T('Kung may link, mas ligtas pa ring buksan mismo ang official app kaysa i-click ang link.', 'If there is a link, it is still safer to open the official app yourself than to click it.'));
      t.push(T('Huwag ibigay kaninuman ang OTP o MPIN — kahit sa nagpapakilalang taga-bangko.', 'Never give your OTP or MPIN to anyone — not even someone claiming to be from the bank.'));
      t.push(T('Kung may nararamdaman kang mali, magtiwala sa kutob mo at i-verify muna.', 'If something feels off, trust your gut and verify first.'));
    }
    if (r.category && r.category.id === 'hacked') t.unshift(T('Tawagan o kausapin nang personal ang kakilala mo (sa lumang number niya) bago magpadala ng kahit ano.', 'Call or talk to your friend in person (on their old number) before sending anything.'));
    if (r.category && r.category.id === 'loan') t.push(T('Ang panghaharass ng lending app ay bawal. Mag-screenshot ng lahat ng banta at i-report.', 'Harassment by lending apps is illegal. Screenshot every threat and report it.'));
    return t;
  }

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  function render(r) {
    last = r;
    var v = VERDICT[r.level];
    var html = '';
    html += '<div class="verdict ' + r.level + '"><div class="dot">' + v.dot + '</div><div><h2>' + v.title + '</h2><p>' + v.sub + '</p>';
    if (r.category && r.level !== 'green') html += T('<p class="note" style="margin-top:6px">Mukhang: <strong>', '<p class="note" style="margin-top:6px">Looks like: <strong>') + esc(r.category.label) + '</strong></p>';
    html += '</div></div>';

    if (r.otpNotice) {
      html += T('<div class="guide-cta" style="background:var(--green-soft)">Mukhang ito ay totoong OTP na <strong>ikaw mismo ang humiling</strong>. Gamitin mo lang ito sa app o website na ikaw ang nagbukas. Kapag may humingi nito sa iyo — tao man o "taga-bangko" — scam iyon.</div>', '<div class="guide-cta" style="background:var(--green-soft)">This looks like a real OTP that <strong>you requested yourself</strong>. Use it only in the app or website you opened. If anyone asks you for it — a person or someone “from the bank” — that is a scam.</div>');
    }

    if (r.reasons.length) {
      html += T('<h3>Bakit?</h3><ul class="reasons">', '<h3>Why?</h3><ul class="reasons">');
      r.reasons.slice(0, 6).forEach(function (x) { html += '<li>' + esc(x.text) + '</li>'; });
      html += '</ul>';
    }

    if (r.links.length) {
      html += T('<h3>Mga website sa mensahe</h3><table class="links-table">', '<h3>Websites in the message</h3><table class="links-table">');
      r.links.forEach(function (l) {
        var tag = l.flags.length ? T('<span class="tag bad">Kahina-hinala</span>', '<span class="tag bad">Suspicious</span>')
          : (l.official || l.gov) ? '<span class="tag ok">Official domain</span>'
          : T('<span class="tag unk">Hindi kilala</span>', '<span class="tag unk">Unknown</span>');
        html += '<tr><td>' + esc(l.host) + '</td><td style="text-align:right">' + tag + '</td></tr>';
      });
      html += '</table>';
      if (r.links.some(function (l) { return l.official || l.gov; })) {
        html += T('<p class="note">Kahit official ang website, puwede pa ring pekeng text ang nagpadala. Pinakaligtas: buksan mismo ang app, huwag ang link.</p>', '<p class="note">Even if the website is official, the text itself can still be fake. Safest: open the app yourself, not the link.</p>');
      }
    }

    if (r.numbers.length) {
      html += T('<p class="note">May phone number sa mensahe (', '<p class="note">There is a phone number in the message (') + esc(r.numbers.join(', ')) + T('). Hindi namin ma-check kung kanino ito. Huwag tawagan ang number na galing sa kahina-hinalang mensahe — gamitin ang hotline na nasa official app o website.</p>', '). We can’t check who owns it. Don’t call a number from a suspicious message — use the hotline in the official app or website.</p>');
    }

    html += T('<h3>Ano ang dapat gawin?</h3><ul class="todo">', '<h3>What should you do?</h3><ul class="todo">');
    todo(r).forEach(function (x) { html += '<li>' + esc(x) + '</li>'; });
    html += '</ul>';

    if (r.category) {
      html += T('<div class="guide-cta">📖 Alamin pa: <a href="/gabay/' + r.category.guide + '">Gabay sa ' + esc(r.category.label) + '</a></div>', '<div class="guide-cta">📖 Learn more: <a href="/en/guides/' + r.category.guide + '">Guide to ' + esc(r.category.label) + '</a></div>');
    }

    html += '<div class="row">';
    if (r.level !== 'green') html += T('<button class="btn ghost small" id="shareBtn">📣 Ibahagi ang babala</button>', '<button class="btn ghost small" id="shareBtn">📣 Share a warning</button>');
    html += T('<a class="btn ghost small" href="/saan-magreport">🚨 Saan magre-report</a>', '<a class="btn ghost small" href="/en/report">🚨 Where to report</a>');
    html += T('<button class="btn ghost small" id="againBtn">↺ Suriin ang iba</button></div>', '<button class="btn ghost small" id="againBtn">↺ Check another</button></div>');

    out.innerHTML = html;
    out.classList.add('show');
    out.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var sb = $('shareBtn'); if (sb) sb.onclick = shareWarning;
    $('againBtn').onclick = function () { input.value = ''; out.classList.remove('show'); input.focus(); window.scrollTo({ top: 0, behavior: 'smooth' }); };
  }

  function check() {
    var text = input.value.trim();
    if (!text) { input.focus(); input.placeholder = T('I-paste muna dito ang mensahe o link…', 'Paste the message or link here first…'); return; }
    render(BantayRules.analyze(text, EN ? 'en' : 'fil'));
  }

  // ---------- Screenshot → text (runs on the phone) ----------
  function loadScript(src) {
    return new Promise(function (ok, fail) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = fail; document.head.appendChild(s); });
  }
  function readImage(file) {
    var st = $('ocrStatus');
    st.textContent = T('Binabasa ang screenshot… (unang beses: medyo matagal habang dina-download ang reader)', 'Reading the screenshot… (the first time takes a while as the reader downloads)');
    var p = window.Tesseract ? Promise.resolve() : loadScript('https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js');
    p.then(function () {
      return Tesseract.recognize(file, 'eng', {
        logger: function (m) { if (m.status === 'recognizing text') st.textContent = T('Binabasa ang screenshot… ', 'Reading the screenshot… ') + Math.round(m.progress * 100) + '%'; }
      });
    }).then(function (res) {
      var t = (res.data.text || '').trim();
      if (!t) { st.textContent = T('Walang nabasang text. Subukang i-crop ang screenshot sa mismong mensahe.', 'No text found. Try cropping the screenshot to just the message.'); return; }
      input.value = t;
      st.textContent = T('✔ Nabasa ang screenshot. Pakitingnan kung tama ang text, tapos sinuri na namin sa ibaba.', '✔ Screenshot read. Check that the text is right — we have checked it below.');
      check();
    }).catch(function () {
      st.textContent = T('Hindi mabasa ang screenshot ngayon (baka mahina ang internet). Puwede mong i-type o i-paste na lang ang mensahe.', 'We couldn’t read the screenshot right now (the connection may be slow). You can type or paste the message instead.');
    });
  }

  // ---------- Shareable warning image ----------
  function wrap(ctx, text, x, y, maxW, lh, maxLines) {
    var words = text.split(' '), line = '', lines = 0;
    for (var i = 0; i < words.length; i++) {
      var test = line + words[i] + ' ';
      if (ctx.measureText(test).width > maxW && line) {
        ctx.fillText(line.trim(), x, y); y += lh; line = words[i] + ' '; lines++;
        if (maxLines && lines >= maxLines) { return y; }
      } else line = test;
    }
    ctx.fillText(line.trim(), x, y); return y + lh;
  }
  function makeImage(r) {
    var c = document.createElement('canvas'); c.width = 1080; c.height = 1350;
    var x = c.getContext('2d');
    var col = r.level === 'red' ? '#c0392b' : '#b7791f';
    x.fillStyle = '#fbf7f2'; x.fillRect(0, 0, 1080, 1350);
    x.fillStyle = col; x.fillRect(0, 0, 1080, 300);
    x.fillStyle = '#fff'; x.font = '900 92px system-ui, sans-serif'; x.fillText(T('⚠️ BABALA', '⚠️ WARNING'), 70, 150);
    x.font = '700 50px system-ui, sans-serif'; x.fillText(r.category ? r.category.label : T('Posibleng scam', 'Possible scam'), 70, 235);
    x.fillStyle = '#2b2521'; x.font = '800 56px system-ui, sans-serif';
    x.fillText(T('Kumakalat ang ganitong mensahe.', 'This message is going around.'), 70, 410);
    x.font = '500 44px system-ui, sans-serif'; x.fillStyle = '#463d37';
    var y = 500;
    r.reasons.slice(0, 3).forEach(function (re) { x.fillText('•', 70, y); y = wrap(x, re.text, 115, y, 890, 58, 3) + 22; });
    x.fillStyle = '#2b2521'; x.font = '800 46px system-ui, sans-serif';
    y = Math.max(y + 10, 1040);
    x.fillText(T('Huwag i-click. Huwag magbayad.', 'Don’t click. Don’t pay.'), 70, y);
    x.fillText(T('Huwag ibigay ang OTP.', 'Never share your OTP.'), 70, y + 60);
    x.fillStyle = '#d9684f'; x.fillRect(0, 1220, 1080, 130);
    x.fillStyle = '#fff'; x.font = '700 42px system-ui, sans-serif';
    x.fillText(T('Suriin bago maniwala: bantay.dunong.org', 'Check before you believe: bantay.dunong.org/en'), 70, 1298);
    return c;
  }
  function shareWarning() {
    if (!last) return;
    var c = makeImage(last);
    var text = EN
      ? '⚠️ WARNING: This scam is going around' + (last.category ? ' (' + last.category.label + ')' : '') +
        '. Don’t click the link, don’t pay, never share your OTP. Check suspicious messages at https://bantay.dunong.org/en/'
      : '⚠️ BABALA: Kumakalat ang ganitong scam' + (last.category ? ' (' + last.category.label + ')' : '') +
        '. Huwag i-click ang link, huwag magbayad, huwag ibigay ang OTP. Suriin ang kahina-hinalang mensahe sa https://bantay.dunong.org';
    c.toBlob(function (blob) {
      var file = new File([blob], T('babala-scam.png', 'scam-warning.png'), { type: 'image/png' });
      if (navigator.canShare && navigator.canShare({ files: [file] })) {
        navigator.share({ files: [file], text: text }).catch(function () {});
      } else {
        var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = T('babala-scam.png', 'scam-warning.png'); a.click();
        if (navigator.clipboard) navigator.clipboard.writeText(text).catch(function () {});
        alertBox(T('Na-download ang larawan ng babala at nakopya ang text. I-post mo sa family group chat!', 'The warning image was downloaded and the text copied. Post it in your family group chat!'));
      }
    }, 'image/png');
  }
  function alertBox(msg) { var n = $('ocrStatus'); n.textContent = msg; n.scrollIntoView({ block: 'center' }); }

  // ---------- Wire up ----------
  $('checkBtn').onclick = check;
  input.addEventListener('keydown', function (e) { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) check(); });
  $('pasteBtn').onclick = function () {
    if (navigator.clipboard && navigator.clipboard.readText) {
      navigator.clipboard.readText().then(function (t) { if (t) { input.value = t; check(); } }).catch(function () { input.focus(); });
    } else input.focus();
  };
  $('imgInput').onchange = function () { if (this.files[0]) readImage(this.files[0]); this.value = ''; };
  var ex = $('examples');
  Object.keys(EXAMPLES).forEach(function (k) {
    var b = document.createElement('button'); b.type = 'button'; b.textContent = k;
    b.onclick = function () { input.value = EXAMPLES[k]; check(); };
    ex.appendChild(b);
  });

  // Text shared into the installed app (Android "Share → Dunong Bantay")
  var q = new URLSearchParams(location.search);
  var shared = [q.get('title'), q.get('text'), q.get('url')].filter(Boolean).join(' ');
  if (shared) { input.value = shared; history.replaceState(null, '', location.pathname); check(); }

  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    navigator.serviceWorker.register('/sw.js').catch(function () {});
  }
})();
