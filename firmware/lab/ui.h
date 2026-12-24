#pragma once
const char page[] PROGMEM=R"HTML(<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VCF125 · Bench</title>
<style>
body{background:#161b1b;color:#faf4e9;font:17px system-ui;margin:6vh auto;padding:0 6%;max-width:620px}
small,output{color:#94dbbf}h1{font-size:38px;letter-spacing:-1px}
section{padding:18px 0;border-top:1px solid #495654;display:flex;align-items:center;gap:14px}
input{display:block;width:85%;color:inherit;background:#24302f;border:1px solid #607371;border-radius:8px;font:inherit;padding:9px}
label{flex:1}button{border:none;border-radius:9px;padding:14px;background:#a0e9ca;font:bold 16px system-ui}
svg{width:100%;background:#213030;margin:18px 0}p{line-height:1.55}
</style><small>VCF125 LAB　 /　 SIMULATION ONLY</small><h1>Cycle profile</h1>
<p>Commanded pump duty after factory handover. No appliance output. Pressure and flow unavailable.</p>
<form id="recipe"><div id="rows"></div><svg viewBox="0 0 500 110"><path id="curve" fill="none" stroke="#a0e9ca" stroke-width="3"/></svg>
<button>Save to RAM</button> <output id="result"></output></form>
<p id="status">Offline preview</p>
<script>
const el=id=>document.getElementById(id);
[40,80,50].forEach((v,i)=>el('rows').insertAdjacentHTML('beforeend',
'<section><b>0'+(i+1)+'</b><label>Seconds<input required type=number min=1 max=60 name=t'+i+' value='+[3,12,6][i]+'></label><label>Duty %<input required type=number min=0 max=100 name=d'+i+' value='+v+'></label></section>'));
const fields=Array.from(document.querySelectorAll('input'));
function draw(){
 const [a,b,c,d,e,f]=fields.map(x=>+x.value),total=a+c+e;
 el('curve').setAttribute('d','M0 '+(105-b)+' H'+500*a/total+' V'+(105-d)+' H'+500*(a+c)/total+' V'+(105-f)+' H500');
 el('result').textContent=total+' s · '+(total>60?'Too long':'Preview');
}
el('recipe').oninput=draw;draw();
el('recipe').onsubmit=async ev=>{
 ev.preventDefault();
 try{const r=await fetch('/recipe',{method:'POST',headers:{'X-Lab':'1'},body:new URLSearchParams(new FormData(ev.target))});
 el('result').textContent=await r.text()}catch{el('result').textContent='Offline · unsaved'}
};
async function poll(){try{
 const s=await (await fetch('/state')).json();el('status').textContent=s.status;
 if(!window.loadedRecipe){window.loadedRecipe=true;fields.forEach((v,i)=>v.value=s.values[i]);draw()}
}catch{el('status').textContent='Offline preview'}}
if(location.protocol==='http:'){poll();setInterval(poll,700)}
</script></html>)HTML";
