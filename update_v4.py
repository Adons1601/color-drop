
from pathlib import Path

p = Path("www/index.html")
s = p.read_text()

if "COLOR_DROP_V4" in s:
    raise SystemExit("Versi 4.0 sudah pernah dipasang.")

changes = [
(
"</style>",
"""
/* COLOR_DROP_V4 */
body{
 background:radial-gradient(circle at top,#263e5b 0%,#101827 65%);
}
h1{
 text-shadow:0 0 22px #75e0c177;
 letter-spacing:2px;
}
.panel{
 background:linear-gradient(145deg,#263951dd,#172538ee);
 border:1px solid #ffffff18;
 box-shadow:0 15px 40px #0005;
 backdrop-filter:blur(10px);
}
button{
 transition:transform .18s,background .18s,box-shadow .18s;
 box-shadow:0 4px 12px #0003;
}
button:hover{
 background:#49617e;
 transform:translateY(-2px);
}
button.primary:hover{
 background:#9af5dc;
 box-shadow:0 0 18px #75e0c177;
}
.tube{
 background:linear-gradient(90deg,#263951,#172538);
 box-shadow:inset 0 0 12px #0005,0 7px 15px #0003;
}
.tube.selected{
 box-shadow:0 0 18px #75e0c177;
}
.ball{
 animation:ballDrop .3s cubic-bezier(.2,.8,.3,1);
}
@keyframes ballDrop{
 0%{transform:translateY(-18px) scale(.7);opacity:.2}
 70%{transform:translateY(3px) scale(1.06);opacity:1}
 100%{transform:translateY(0) scale(1)}
}
#winArea{
 margin:20px auto;
 padding:20px;
 border:1px solid #75e0c1;
 border-radius:20px;
 background:linear-gradient(145deg,#254c4a,#1b293b);
 animation:winAppear .5s ease-out;
}
@keyframes winAppear{
 from{transform:scale(.8);opacity:0}
 to{transform:scale(1);opacity:1}
}
#earnedStars{
 font-size:32px;
 letter-spacing:6px;
 color:#ffd166;
 text-shadow:0 0 15px #ffd16688;
}
#totalStars{
 color:#ffd166;
}
""" + "\n</style>"
),
(
'<span>💡 <b id="hints">0</b></span>',
'<span>💡 <b id="hints">0</b></span>\n <span>⭐ <b id="totalStars">0</b></span>'
),
(
'<p>Hebat! Kamu mendapatkan 10 koin.</p>',
'<p>Hebat! Kamu mendapatkan 10 koin.</p>\n  <div id="earnedStars">⭐⭐⭐</div>\n  <p id="starMessage">Bintang level berhasil diperoleh!</p>'
),
(
'let hints=+(localStorage.hints||0);',
'''let hints=+(localStorage.hints||0);
let levelStars={};
try{
 levelStars=JSON.parse(localStorage.levelStars||"{}")||{};
}catch(e){levelStars={};}
let totalStars=Object.values(levelStars).reduce((a,b)=>a+(+b||0),0);'''
),
(
'document.getElementById("hints").textContent=hints;',
'document.getElementById("hints").textContent=hints;\n document.getElementById("totalStars").textContent=totalStars;'
),
(
'function checkWin(){',
'''function calculateStars(){
 const colorCount=tubes.length-2;
 if(moves<=colorCount*8)return 3;
 if(moves<=colorCount*14)return 2;
 return 1;
}

function checkWin(){'''
),
(
'''   completed=true;
   coins+=10;
   unlocked=Math.max(unlocked,level+1);
   save();
   sound(800,.3);''',
'''   completed=true;
   const earned=calculateStars();
   const previous=+(levelStars[level]||0);
   levelStars[level]=Math.max(previous,earned);
   totalStars=Object.values(levelStars).reduce((a,b)=>a+(+b||0),0);
   localStorage.levelStars=JSON.stringify(levelStars);
   coins+=10;
   unlocked=Math.max(unlocked,level+1);
   save();

   document.getElementById("earnedStars").textContent=
    "⭐".repeat(earned);
   document.getElementById("starMessage").textContent=
    "Kamu mendapat "+earned+" bintang! Rekor level: "+levelStars[level];

   sound(800,.3);'''
)
]

for old, new in changes:
    count = s.count(old)
    if count != 1:
        raise SystemExit(
            "GAGAL: bagian kode tidak ditemukan atau tidak unik:\n" + old[:100]
        )
    s = s.replace(old, new, 1)

s = s.replace("</style>", "/* COLOR_DROP_V4 */\n</style>", 1) if "COLOR_DROP_V4" not in s else s

p.write_text(s)
print("Berhasil! Color Drop versi 4.0 sudah dipasang.")
