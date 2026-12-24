// Run the literal client script with a minimal DOM. No browser rendering required.
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
const code=fs.readFileSync("firmware/lab/ui.h","utf8").split("<script>")[1].split("</script>")[0];
const inputs=[],dom={rows:{insertAdjacentHTML(_,html){
 for(const m of html.matchAll(/name=(\w+) value=(\d+)/g)) inputs.push({name:m[1],value:m[2]});
}},curve:{setAttribute(k,v){this[k]=v}},recipe:{},result:{},status:{}};
const mock={document:{getElementById:id=>dom[id],querySelectorAll:()=>inputs},
 location:{protocol:"file:"},FormData:class{constructor(){return inputs.map(x=>[x.name,x.value])}},
 URLSearchParams,fetch:async(url,params)=>{
 assert.equal(url,'/recipe');assert.equal(params.headers['X-Lab'],'1');
 assert.equal(String(params.body),'t0=3&d0=0&t1=12&d1=80&t2=6&d2=50');
 return {text:async()=>'saved'};
 }};
vm.runInNewContext(code,mock);
assert.equal(inputs.length,6);inputs[1].value='0';dom.recipe.oninput();
assert.match(dom.curve.d,/^M0 105/);
dom.recipe.onsubmit({preventDefault(){}}).then(()=>{
 assert.equal(dom.result.textContent,"saved");console.log("PASS UI inputs, preview and submission");
});
