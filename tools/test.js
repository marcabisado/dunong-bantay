const R = require('../rules.js');
const samples = {
 otp: "GCash: Your account will be suspended within 24 hours. Verify now at gcash-verify-ph.xyz/login to avoid deactivation.",
 job: "Hi! We are hiring part time. Like and follow lang sa TikTok, kikita ka ng P500-P3,000 per day. Add our HR on Telegram t.me/hr_anna",
 task: "Para ma-withdraw ang P8,500 mo kailangan mo munang mag-deposit ng P2,000 para ma-unlock ang VIP level task",
 parcel: "PHLPost: Your parcel is on hold due to incomplete address. Pay P45 redelivery fee: bit.ly/3xPhl",
 prize: "Congratulations! Nanalo ka ng P50,000 sa Shopee 10th Anniversary raffle. Para i-claim ang premyo magbayad ng P1,500 processing fee. DTI Permit No. 1234",
 loan: "Hindi ka nakabayad. Ite-text namin lahat ng contacts mo at ipapahiya ka namin. Kakasuhan ka ng estafa.",
 invest: "Guaranteed profit! 30% daily sa crypto trading. Mag-invite ng friends para may bonus. Walang talo!",
 love: "My love, I sent you a package with gifts and $50,000 but it is held at customs. Please pay the clearance fee via GCash and I will pay you back.",
 hacked: "Uy pahiram muna 2k, send ko mamaya promise, emergency lang. Pa-gcash na lang dito 09171234567",
 video: "ikaw ba to sa video?? haha https://fb-video-watch.top/v=1923",
 ayuda: "DSWD AKAP: Makakatanggap ka ng P5,000 ayuda. Mag-register dito: dswd-ayuda.online/form",
 seller: "Sir nasobrahan po ang bayad ko ng 5,000, pakibalik na lang po sa gcash ko. Eto po screenshot ng proof of payment",
 safe1: "Hi Pastor, practice po tayo bukas 4pm sa church. Pakidala po yung chords. Salamat!",
 safe2: "Your GCash OTP is 123456. Never share your OTP with anyone. -GCash",
 safe3: "Check mo yung schedule sa https://lingkod.dunong.org/raffle para sa Christmas party",
 bdoreal: "Para sa updates, bisitahin ang https://www.bdo.com.ph",
};
for (const [k,v] of Object.entries(samples)) {
  const r = R.analyze(v);
  console.log(k.padEnd(8), r.level.padEnd(6), String(r.score).padStart(3), r.category?r.category.id:'-', '|', r.reasons.slice(0,2).map(x=>x.text.slice(0,50)).join(' / '));
}
for (const t of ["Ma'am pakisend po yung OTP na natanggap nyo, na-send ko po by mistake. Never share daw pero ako po yung may-ari","Your OTP is 445566. Do not share."]) { const r=R.analyze(t); console.log('extra', r.level, r.score, r.otpNotice); }
