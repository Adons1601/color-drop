
from pathlib import Path

p = Path("www/index.html")
s = p.read_text()

changes = [
(
'<span>🪙 <b id="coins">0</b></span>',
'<span>🪙 <b id="coins">0</b></span>\n <span>💡 <b id="hints">0</b></span>'
),
(
'<button onclick="showLevels()">🎯 PILIH LEVEL</button>',
'<button onclick="showLevels()">🎯 PILIH LEVEL</button>\n <button onclick="showShop()">🛒 TOKO KOIN</button>'
),
(
'for(let i=1;i<=30;i++){',
'for(let i=1;i<=100;i++){'
),
(
'<!-- AREA PERMAINAN -->',
'''<!-- TOKO KOIN -->
<section id="shop" class="panel hidden">
 <h2>🛒 TOKO KOIN</h2>
 <p id="shopCoins">Saldo koin: 0</p>
 <p>5 bantuan — 75 koin</p>
 <button class="primary" onclick="buyHints(5,75)">BELI 5 BANTUAN</button>
 <p>10 bantuan — 130 koin</p>
 <button class="primary" onclick="buyHints(10,130)">BELI 10 BANTUAN</button>
 <p id="shopMessage"></p>
 <button onclick="showHome()">⬅ Kembali</button>
</section>

<!-- AREA PERMAINAN -->'''
),
(
'let coins=+(localStorage.coins||0);',
'let coins=+(localStorage.coins||0);\nlet hints=+(localStorage.hints||0);'
),
(
'localStorage.coins=coins;',
'localStorage.coins=coins;\n localStorage.hints=hints;'
),
(
'document.getElementById("coins").textContent=coins;',
'document.getElementById("coins").textContent=coins;\n document.getElementById("hints").textContent=hints;'
),
(
'function showLevels(){',
'''function showShop(){
 hideScreens();
 document.getElementById("shop").classList.remove("hidden");
 document.getElementById("shopCoins").textContent="Saldo koin: "+coins;
 document.getElementById("shopMessage").textContent="Bantuan tersedia: "+hints;
}

function buyHints(amount,cost){
 if(coins<cost){
  document.getElementById("shopMessage").textContent="Koin tidak cukup.";
  return;
 }
 coins-=cost;
 hints+=amount;
 save();
 document.getElementById("shopCoins").textContent="Saldo koin: "+coins;
 document.getElementById("shopMessage").textContent="Berhasil membeli "+amount+" bantuan!";
 sound(700);
}

function showLevels(){'''
),
(
'''function hint(){
 if(completed)return;
 if(coins<20)return msg("Koin tidak cukup.");

 for(let i=0;i<tubes.length;i++){
  for(let j=0;j<tubes.length;j++){
   if(i!==j&&tubes[i].length&&tubes[j].length<4&&
    (!tubes[j].length||
    tubes[j][tubes[j].length-1]===tubes[i][tubes[i].length-1])){
    coins-=20;
    selected=i;
    render();
    sound(700);
    return msg("Tabung asal disorot. Cari tabung tujuan yang cocok.");
   }
  }
 }
 msg("Tidak ada petunjuk tersedia.");
}''',
'''function hint(){
 if(completed)return;
 let found=-1;
 for(let i=0;i<tubes.length;i++){
  for(let j=0;j<tubes.length;j++){
   if(i!==j&&tubes[i].length&&tubes[j].length<4&&
    (!tubes[j].length||tubes[j][tubes[j].length-1]===tubes[i][tubes[i].length-1])){
    found=i;break;
   }
  }
  if(found!==-1)break;
 }
 if(found===-1)return msg("Tidak ada petunjuk tersedia.");
 if(hints>0)hints--;
 else if(coins>=20)coins-=20;
 else return msg("Bantuan habis dan koin tidak cukup. Kunjungi toko koin.");
 selected=found;
 save();
 render();
 sound(700);
 msg("Tabung asal disorot. Cari tabung tujuan yang cocok.");
}'''
)
]

for old, new in changes:
    if s.count(old) != 1:
        raise SystemExit("GAGAL: bagian tidak ditemukan atau tidak unik: " + old[:80])
    s = s.replace(old, new, 1)

p.write_text(s)
print("Berhasil! Toko koin dan sistem bantuan telah dipasang.")
