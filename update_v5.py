
from pathlib import Path

p = Path("www/index.html")
s = p.read_text()

if "COLOR_DROP_V5" in s:
    raise SystemExit("Versi 5.0 sudah terpasang.")

changes = [
(
'<button onclick="showShop()">🛒 TOKO KOIN</button>',
'<button onclick="showShop()">🛒 TOKO KOIN</button>\n <button onclick="showLeaderboard()">🏆 LEADERBOARD</button>\n <button onclick="changePlayerName()">👤 GANTI NAMA</button>'
),
(
'<!-- AREA PERMAINAN -->',
'''<!-- LEADERBOARD -->
<section id="leaderboard" class="panel hidden">
 <h2>🏆 LEADERBOARD</h2>
 <p id="leaderPlayer">Pemain: Pemain</p>
 <p id="leaderScore">Total skor: 0</p>
 <div id="leaderList"></div>
 <button onclick="showHome()">⬅ Kembali</button>
</section>

<!-- AREA PERMAINAN -->'''
),
(
'["home","levels","game"]',
'["home","levels","game","shop","leaderboard"]'
),
(
'let totalStars=Object.values(levelStars).reduce((a,b)=>a+(+b||0),0);',
'''let totalStars=Object.values(levelStars).reduce((a,b)=>a+(+b||0),0);
let playerName=localStorage.playerName||"Pemain";
let totalScore=+(localStorage.totalScore||0);
let leaderboard=[];
try{
 leaderboard=JSON.parse(localStorage.leaderboard||"[]")||[];
}catch(e){leaderboard=[];}'''
),
(
'function showHome(){',
'''function changePlayerName(){
 const answer=prompt("Masukkan nama pemain:",playerName);
 if(answer===null)return;
 const clean=answer.trim().slice(0,18);
 if(!clean)return alert("Nama tidak boleh kosong.");
 playerName=clean;
 localStorage.playerName=playerName;
 alert("Nama pemain berhasil diubah menjadi "+playerName);
}

function showLeaderboard(){
 hideScreens();
 document.getElementById("leaderboard").classList.remove("hidden");
 renderLeaderboard();
}

function renderLeaderboard(){
 document.getElementById("leaderPlayer").textContent="Pemain: "+playerName;
 document.getElementById("leaderScore").textContent="Total skor: "+totalScore;
 const list=document.getElementById("leaderList");
 list.innerHTML="";
 if(!leaderboard.length){
  list.textContent="Belum ada skor. Selesaikan level untuk masuk peringkat!";
  return;
 }
 leaderboard.slice(0,10).forEach((item,index)=>{
  const row=document.createElement("div");
  row.className="info";
  const name=document.createElement("b");
  name.textContent=(index+1)+". "+item.name;
  const score=document.createElement("span");
  score.textContent=item.score+" poin";
  row.appendChild(name);
  row.appendChild(score);
  list.appendChild(row);
 });
}

function recordScore(stars){
 const earnedScore=Math.max(50,level*100+stars*50-moves*5);
 totalScore+=earnedScore;
 localStorage.totalScore=totalScore;
 leaderboard.push({
  name:playerName,
  score:earnedScore,
  level:level,
  date:new Date().toLocaleDateString("id-ID")
 });
 leaderboard.sort((a,b)=>b.score-a.score);
 leaderboard=leaderboard.slice(0,10);
 localStorage.leaderboard=JSON.stringify(leaderboard);
}

function showHome(){'''
),
(
'document.getElementById("starMessage").textContent=\n    "Kamu mendapat "+earned+" bintang! Rekor level: "+levelStars[level];',
'''document.getElementById("starMessage").textContent=
    "Kamu mendapat "+earned+" bintang! Rekor level: "+levelStars[level];
   recordScore(earned);'''
)
]

for old, new in changes:
    count = s.count(old)
    if count != 1:
        raise SystemExit(
            "GAGAL: bagian kode tidak ditemukan atau tidak unik: " + old[:100]
        )
    s = s.replace(old, new, 1)

s = s.replace("</style>", "/* COLOR_DROP_V5 */\n</style>", 1)
p.write_text(s)

print("Berhasil! Color Drop versi 5.0 sudah dipasang.")
