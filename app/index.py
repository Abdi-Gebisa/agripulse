from flask import Flask, Response, request

app = Flask(__name__)

HTML = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#174b35">
  <meta name="description" content="AgriPulse.app — offline-first crop and soil advisory for farmers.">
  <link rel="manifest" href="/manifest.json">
  <link rel="icon" href="/icon.svg" type="image/svg+xml">
  <title>AgriPulse.app | Crop & Soil Advisory</title>
  <style>
    :root{--green:#174b35;--green2:#28734e;--bg:#f4f7f2;--card:#fff;--ink:#17251c;--muted:#627168;--line:#dce6dc;--gold:#f1bd54}
    *{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
    header{background:linear-gradient(135deg,var(--green),#286d49);color:white;padding:22px 16px 28px}
    .wrap{max-width:850px;margin:auto;padding:0 15px} .brand{display:flex;align-items:center;gap:12px}
    .logo{width:46px;height:46px;border-radius:14px;background:#ffffff20;display:grid;place-items:center;font-size:27px}
    h1{font-size:24px;margin:0;letter-spacing:-.5px} .tag{opacity:.88;font-size:13px}
    .status{display:inline-flex;align-items:center;gap:7px;margin-top:18px;border:1px solid #ffffff55;border-radius:30px;padding:5px 11px;font-size:12px}
    .dot{width:8px;height:8px;border-radius:50%;background:#8fe0a8}
    main{padding:20px 0 42px}.tabs{display:flex;gap:8px;margin-bottom:15px}
    button,select,input{font:inherit}button{cursor:pointer}
    .tab{border:1px solid var(--line);background:white;border-radius:12px;padding:10px 14px;color:var(--green);font-weight:650}
    .tab.active{background:var(--green);color:white;border-color:var(--green)}
    .card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin-bottom:14px;box-shadow:0 5px 18px #183d2510}
    h2{font-size:19px;margin:0 0 4px} .sub{color:var(--muted);font-size:13px;margin:0 0 17px}
    label{display:block;font-size:13px;font-weight:650;margin:13px 0 6px}
    select{width:100%;padding:12px;border:1px solid #cbd8cd;border-radius:10px;background:white;color:var(--ink)}
    .grid{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
    .primary{width:100%;border:0;border-radius:11px;background:var(--green2);color:white;font-weight:700;padding:13px;margin-top:17px}
    .result{display:none;background:#f0f7f0;border:1px solid #c9dfcc;border-radius:14px;padding:15px;margin-top:16px}
    .result h3{margin:0 0 6px;color:var(--green);font-size:17px}.result p{margin:6px 0}
    .pill{display:inline-block;background:#e0eee2;color:#20563a;border-radius:30px;padding:3px 9px;font-size:12px;font-weight:700}
    .small{font-size:12px;color:var(--muted)}.actions{padding-left:19px;margin:8px 0}
    .sms{background:#f7f8f5;border:1px dashed #b9c8ba;border-radius:10px;padding:11px;font-size:13px;overflow-wrap:anywhere}
    footer{text-align:center;color:var(--muted);font-size:12px;padding:8px 15px 28px}
    .lang{max-width:170px;margin-left:auto}
    @media(max-width:520px){.grid{grid-template-columns:1fr}.tabs{display:grid;grid-template-columns:1fr 1fr}.card{padding:15px}}
  </style>
</head>
<body>
<header><div class="wrap">
  <div class="brand"><div class="logo">🌱</div><div><h1>AgriPulse.app</h1><div class="tag" data-i="tag">Practical crop and soil guidance — even offline</div></div></div>
  <div class="status"><span class="dot"></span><span id="network">Ready to work offline</span></div>
</div></header>
<main class="wrap">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:14px">
    <span class="small" data-i="language">Language</span>
    <select class="lang" id="languageSelect" aria-label="Language"><option value="en">English</option><option value="om">Afaan Oromoo</option><option value="am">አማርኛ</option></select>
  </div>
  <div class="tabs"><button class="tab active" id="cropTab" data-i="cropTab">Crop diagnosis</button><button class="tab" id="soilTab" data-i="soilTab">Soil advisory</button></div>
  <section class="card" id="cropPanel">
    <h2 data-i="cropTitle">Crop health check</h2><p class="sub" data-i="cropSub">Select the crop and visible symptoms. This is a preliminary guide, not a laboratory diagnosis.</p>
    <div class="grid">
      <div><label data-i="crop">Crop</label><select id="crop"><option value="Maize">Maize</option><option value="Wheat">Wheat</option><option value="Coffee">Coffee</option><option value="Teff">Teff</option></select></div>
      <div><label data-i="leaf">Leaf appearance</label><select id="leaf"><option value="normal">Mostly normal</option><option value="yellow">Yellowing</option><option value="purple">Purple/reddish tint</option><option value="spots">Spots or lesions</option><option value="wilt">Wilting or curling</option></select></div>
      <div><label data-i="stem">Stem / fruit condition</label><select id="stem"><option value="normal">No visible damage</option><option value="damage">Damage / rotting</option><option value="weak">Weak or stunted growth</option></select></div>
      <div><label data-i="moisture">Soil moisture</label><select id="moisture"><option value="adequate">Adequate</option><option value="dry">Very dry</option><option value="wet">Waterlogged</option><option value="unknown">Not sure</option></select></div>
    </div>
    <button class="primary" id="diagnose" data-i="diagnose">Check crop</button>
    <div class="result" id="cropResult" aria-live="polite"></div>
  </section>
  <section class="card" id="soilPanel" hidden>
    <h2 data-i="soilTitle">Soil and nutrient guidance</h2><p class="sub" data-i="soilSub">Use field observations to review possible soil constraints.</p>
    <div class="grid">
      <div><label data-i="texture">Soil texture</label><select id="texture"><option value="loam">Loam</option><option value="clay">Clay</option><option value="sandy">Sandy</option></select></div>
      <div><label data-i="history">Previous crop / field history</label><select id="history"><option value="cereal">Cereal crop repeatedly</option><option value="legume">Legume recently grown</option><option value="mixed">Mixed / unknown</option></select></div>
      <div><label data-i="deficiency">Observed plant sign</label><select id="deficiency"><option value="none">No clear sign</option><option value="yellow">Older leaves yellow</option><option value="purple">Purple tint</option><option value="stunted">Stunted growth</option></select></div>
      <div><label data-i="cropsoil">Main crop</label><select id="soilCrop"><option>Maize</option><option>Wheat</option><option>Teff</option><option>Coffee</option></select></div>
    </div>
    <button class="primary" id="soilCheck" data-i="soilCheck">Get soil advice</button>
    <div class="result" id="soilResult" aria-live="polite"></div>
  </section>
  <section class="card"><h2 data-i="offlineTitle">Designed for low connectivity</h2><p class="sub" data-i="offlineText">After the first successful visit, AgriPulse.app can be opened again without an internet connection. Your crop and soil checks run on this device.</p><p class="small" data-i="caution">For serious or spreading crop problems, take clear photos and consult a local agricultural extension officer. Follow local soil-test and fertilizer recommendations.</p></section>
</main>
<footer>AgriPulse.app · Offline-first agricultural guidance</footer>
<script>
const words={
en:{tag:"Practical crop and soil guidance — even offline",language:"Language",cropTab:"Crop diagnosis",soilTab:"Soil advisory",cropTitle:"Crop health check",cropSub:"Select the crop and visible symptoms. This is a preliminary guide, not a laboratory diagnosis.",crop:"Crop",leaf:"Leaf appearance",stem:"Stem / fruit condition",moisture:"Soil moisture",diagnose:"Check crop",soilTitle:"Soil and nutrient guidance",soilSub:"Use field observations to review possible soil constraints.",texture:"Soil texture",history:"Previous crop / field history",deficiency:"Observed plant sign",cropsoil:"Main crop",soilCheck:"Get soil advice",offlineTitle:"Designed for low connectivity",offlineText:"After the first successful visit, AgriPulse.app can be opened again without an internet connection. Your crop and soil checks run on this device.",caution:"For serious or spreading crop problems, take clear photos and consult a local agricultural extension officer. Follow local soil-test and fertilizer recommendations.",result:"Possible issue",confidence:"Symptom match",steps:"Suggested next steps",escalate:"Seek local extension advice if symptoms spread or the crop is deteriorating.",sms:"SMS summary",soilResult:"Soil observations",soilAdvice:"Suggestions",low:"Limited match — gather more information and ask an extension officer.",normal:"Mostly normal",yellow:"Yellowing",purple:"Purple/reddish tint",spots:"Spots or lesions",wilt:"Wilting or curling",damage:"Damage / rotting",weak:"Weak or stunted growth",dry:"Very dry",wet:"Waterlogged",adequate:"Adequate",unknown:"Not sure"},
om:{tag:"Gorsa midhaa fi biyyee — interneetii malee illee",language:"Afaan",cropTab:"Qorannoo midhaa",soilTab:"Gorsa biyyee",cropTitle:"Haala fayyaa midhaa",cropSub:"Midhaa fi mallattoolee mul’atan filadhu. Kun qajeelfama jalqabaa qofa; qorannoo laaboraatorii miti.",crop:"Midhaa",leaf:"Haala baala",stem:"Haala jirmaa / firii",moisture:"Jiidhina biyyee",diagnose:"Midhaa qoradhu",soilTitle:"Gorsa biyyee fi soorata biqiltuu",soilSub:"Mallattoolee dirree irratti argaman fayyadami.",texture:"Gosa biyyee",history:"Midhaa duraan facaafame",deficiency:"Mallattoo biqiltuu",cropsoil:"Midhaa ijoo",soilCheck:"Gorsa biyyee argadhu",offlineTitle:"Interneetii xiqqaa irratti hojjetu",offlineText:"Erga yeroo jalqabaaf banamee booda, AgriPulse.app interneetii malee banamuu danda’a. Qorannoon meeshaa kee irratti raawwatama.",caution:"Rakkoon yoo babal’ate, suuraa kaasiitii ogeessa qonnaa naannoo mari’adhu.",result:"Rakkoo ta’uu danda’u",confidence:"Walsimannaa mallattoo",steps:"Tarkaanfiiwwan gorfaman",escalate:"Mallattooleen yoo babal’atan ogeessa qonnaa mari’adhu.",sms:"Ergaa gabaabaa",soilResult:"Mallattoolee biyyee",soilAdvice:"Yaada",low:"Walsimannaan xiqqaa dha — odeeffannoo dabalataa funaani; ogeessa mari’adhu.",normal:"Idilee",yellow:"Baalli keelloo ta’uu",purple:"Halluu diimaa/diimaa-burtukaanaa",spots:"Tuqaalee baalaa",wilt:"Goguu ykn maramuu",damage:"Miidhaa / tortora",weak:"Guddina laafaa",dry:"Baay’ee gogaa",wet:"Bishaan keessa dhaabbate",adequate:"Ga’aa",unknown:"Hin beekamu"},
am:{tag:"የሰብልና የአፈር ምክር — ከኢንተርኔት ውጭም",language:"ቋንቋ",cropTab:"የሰብል ምርመራ",soilTab:"የአፈር ምክር",cropTitle:"የሰብል ጤና ምርመራ",cropSub:"ሰብሉንና የሚታዩ ምልክቶችን ይምረጡ። ይህ የመጀመሪያ መመሪያ ነው እንጂ የላቦራቶሪ ምርመራ አይደለም።",crop:"ሰብል",leaf:"የቅጠል ሁኔታ",stem:"የግንድ / ፍሬ ሁኔታ",moisture:"የአፈር እርጥበት",diagnose:"ሰብሉን ይመርምሩ",soilTitle:"የአፈርና የንጥረ ነገር ምክር",soilSub:"በእርሻ ላይ የሚታዩ ምልክቶችን ይጠቀሙ።",texture:"የአፈር ዓይነት",history:"የቀድሞ ሰብል",deficiency:"የታየ ምልክት",cropsoil:"ዋና ሰብል",soilCheck:"የአፈር ምክር ያግኙ",offlineTitle:"ደካማ ኔትወርክ ላይ ይሰራል",offlineText:"አንድ ጊዜ ከተከፈተ በኋላ AgriPulse.app ያለ ኢንተርኔት ሊከፈት ይችላል።",caution:"ችግሩ ከተስፋፋ የአካባቢውን የግብርና ባለሙያ ያማክሩ።",result:"ሊኖር የሚችል ችግር",confidence:"የምልክት ተዛማጅነት",steps:"የሚመከሩ እርምጃዎች",escalate:"ምልክቶቹ ከተስፋፉ የግብርና ባለሙያ ያማክሩ።",sms:"የSMS ማጠቃለያ",soilResult:"የአፈር ምልክቶች",soilAdvice:"ምክሮች",low:"ተዛማጅነቱ ዝቅተኛ ነው — ተጨማሪ መረጃ ያሰባስቡ።",normal:"መደበኛ",yellow:"ቢጫ ቅጠል",purple:"ሐምራዊ ቀለም",spots:"የቅጠል ነጠብጣቦች",wilt:"መድረቅ / መጠቅለል",damage:"ጉዳት / መበስበስ",weak:"ደካማ እድገት",dry:"በጣም ደረቅ",wet:"ውሃ የተዘጋ",adequate:"በቂ",unknown:"አይታወቅም"}
};
let lang="en"; const t=k=>words[lang][k]||words.en[k]||k;
document.getElementById("languageSelect").addEventListener("change",e=>{lang=e.target.value;document.querySelectorAll("[data-i]").forEach(el=>el.textContent=t(el.dataset.i));});
const cropTab=document.getElementById("cropTab"),soilTab=document.getElementById("soilTab"),cropPanel=document.getElementById("cropPanel"),soilPanel=document.getElementById("soilPanel");
cropTab.onclick=()=>{cropPanel.hidden=false;soilPanel.hidden=true;cropTab.classList.add("active");soilTab.classList.remove("active")};
soilTab.onclick=()=>{cropPanel.hidden=true;soilPanel.hidden=false;soilTab.classList.add("active");cropTab.classList.remove("active")};
const cropNames={Maize:"maize",Wheat:"wheat",Coffee:"coffee",Teff:"teff"};
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
document.getElementById("diagnose").onclick=()=>{
 const crop=document.getElementById("crop").value,leaf=document.getElementById("leaf").value,stem=document.getElementById("stem").value,moisture=document.getElementById("moisture").value;
 let issue="Several possible causes",score=0,advice=[];
 if(leaf==="yellow"){issue="Possible nutrient stress or water-related stress";score+=2;advice.push("Check whether older or newer leaves are affected; compare several plants.");}
 if(leaf==="purple"){issue="Possible phosphorus uptake stress or cool-condition stress";score+=2;advice.push("Check soil temperature, root condition and soil-test results before adding fertilizer.");}
 if(leaf==="spots"){issue="Possible leaf disease or pest-related damage";score+=3;advice.push("Inspect both sides of leaves; remove neither whole crop nor apply chemicals without local diagnosis.");}
 if(leaf==="wilt"){issue="Possible water stress, root problem or disease";score+=3;advice.push("Check soil moisture and roots; improve drainage if waterlogged.");}
 if(stem==="damage"){issue="Possible stem, fruit or root damage";score+=2;advice.push("Inspect affected and healthy plants and look for patterns across the field.");}
 if(stem==="weak"){issue="Possible nutrient, root or growing-condition stress";score+=2;advice.push("Review planting density, weeds, root health and soil-test information.");}
 if(moisture==="dry"){score+=1;advice.push("If water is available, use appropriate irrigation or moisture-conserving mulch.");}
 if(moisture==="wet"){score+=1;advice.push("Check drainage and avoid working very wet soil.");}
 if(!advice.length){issue="No strong warning sign selected";advice.push("Continue regular field monitoring and maintain good crop and soil practices.");}
 if(crop==="Coffee"&&leaf==="spots")issue="Possible coffee leaf disease or other leaf-spot cause";
 if(crop==="Maize"&&leaf==="purple")issue="Possible phosphorus uptake stress, especially in cool or wet soil";
 let confidence=Math.min(90,35+score*12); if(score===0)confidence=30;
 const r=document.getElementById("cropResult");r.style.display="block";
 const list=advice.map(a=>"<li>"+esc(a)+"</li>").join("");
 const sms=(crop+": "+issue+". Check field conditions; seek extension advice if spreading.").slice(0,160);
 r.innerHTML="<h3>"+t("result")+": "+esc(issue)+"</h3><span class='pill'>"+t("confidence")+": "+confidence+"% heuristic match</span><p><b>"+t("steps")+"</b></p><ul class='actions'>"+list+"</ul><p>"+t("escalate")+"</p><p class='small'>"+t("sms")+"</p><div class='sms'>"+esc(sms)+"</div><p class='small'>This score is a rule-based symptom match, not a measured disease probability.</p>";
};
document.getElementById("soilCheck").onclick=()=>{
 const texture=document.getElementById("texture").value,history=document.getElementById("history").value,def=document.getElementById("deficiency").value,crop=document.getElementById("soilCrop").value;
 let advice=[];
 if(texture==="clay")advice.push("Avoid cultivating when soil is very wet; protect structure and check drainage.");
 if(texture==="sandy")advice.push("Consider organic matter and moisture conservation; split nutrient applications only with local guidance.");
 if(texture==="loam")advice.push("Maintain organic matter and prevent erosion.");
 if(history==="cereal")advice.push("Consider crop rotation with a suitable legume where locally appropriate.");
 if(history==="legume")advice.push("Use field history as context, but do not assume all nutrient needs are met.");
 if(def==="yellow")advice.push("Yellowing has several causes. Check leaf age, waterlogging, roots and soil-test results.");
 if(def==="purple")advice.push("Purple tint can relate to phosphorus uptake, cold or root stress; confirm before applying fertilizer.");
 if(def==="stunted")advice.push("Check weeds, plant spacing, root health, moisture and nutrient status.");
 if(def==="none")advice.push("No clear deficiency sign selected. A soil test is the best basis for nutrient decisions.");
 advice.push("Use recommendations from local agricultural extension services and soil-test results for fertilizer rates.");
 const r=document.getElementById("soilResult");r.style.display="block";
 r.innerHTML="<h3>"+t("soilResult")+": "+esc(crop)+"</h3><b>"+t("soilAdvice")+"</b><ul class='actions'>"+advice.map(a=>"<li>"+esc(a)+"</li>").join("")+"</ul><p class='small'>General guidance only; no fertilizer rate is calculated.</p>";
};
function network(){document.getElementById("network").textContent=navigator.onLine?"Online · offline copy ready":"Offline mode · core tools available";}
window.addEventListener("online",network);window.addEventListener("offline",network);network();
if("serviceWorker" in navigator){window.addEventListener("load",()=>navigator.serviceWorker.register("/service-worker.js").catch(()=>{}));}
</script>
</body></html>"""

MANIFEST = {
  "name": "AgriPulse.app — Crop & Soil Advisory",
  "short_name": "AgriPulse",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "background_color": "#f4f7f2",
  "theme_color": "#174b35",
  "description": "Offline-first crop and soil advisory.",
  "icons": [{"src": "/icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any maskable"}]
}

SW = r"""
const CACHE = "agripulse-app-v1";
const CORE = ["/", "/manifest.json", "/icon.svg"];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", event => {
  const req = event.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;
  event.respondWith(caches.match(req).then(cached => {
    if (cached) return cached;
    return fetch(req).then(response => {
      if (response && response.ok) {
        const copy = response.clone();
        caches.open(CACHE).then(cache => cache.put(req, copy));
      }
      return response;
    }).catch(() => caches.match("/"));
  }));
});
"""

ICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><rect width="128" height="128" rx="28" fill="#174b35"/><path d="M64 100V57" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M64 69C29 69 25 42 27 25c27-1 48 11 37 44Z" fill="#8fe0a8"/><path d="M65 57c1-25 18-39 39-38 2 25-10 43-39 38Z" fill="#d2ef9e"/><path d="M43 101h42" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>"""

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def dispatch(path):
    # Vercel rewrites all public paths to this function.
    if path in ("", "api/index"):
        return Response(HTML, mimetype="text/html")
    if path in ("manifest.json", "api/index/manifest.json"):
        return Response(json.dumps(MANIFEST), mimetype="application/manifest+json")
    if path in ("service-worker.js", "api/index/service-worker.js"):
        return Response(SW, mimetype="application/javascript", headers={"Service-Worker-Allowed": "/"})
    if path in ("icon.svg", "api/index/icon.svg"):
        return Response(ICON, mimetype="image/svg+xml")
    return Response("Not found", status=404)

if __name__ == "__main__":
    app.run(debug=True)
