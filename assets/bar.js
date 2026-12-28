/* Review bar for the example pages. Not part of any style: delete the two script tags to remove it.
   Add ?bare to the address to hide it. */
(()=>{
if(window.top!==window||/[?&]bare/.test(location.search)||!window.STYLES)return;
const slug=location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop(),i=STYLES.findIndex(s=>s.slug===slug);if(i<0)return;
const s=STYLES[i],n=STYLES.length,to=k=>'../'+STYLES[(k+n)%n].slug+'/index.html';
const host=document.createElement('div');host.style.cssText='position:fixed;left:0;right:0;bottom:12px;z-index:2147483647;pointer-events:none';
const r=host.attachShadow({mode:'open'});
r.innerHTML=`<style>
*{box-sizing:border-box;font:500 15px/1.2 system-ui,sans-serif;letter-spacing:0;text-transform:none}
.b{pointer-events:auto;margin:auto;width:max-content;max-width:calc(100vw - 16px);display:flex;background:#fff;color:#000;border:2px solid #000;box-shadow:0 3px 14px #0005}
.b>*{all:unset;box-sizing:border-box;cursor:pointer;padding:0 13px;min-height:42px;display:flex;align-items:center;border-left:1px solid #000;white-space:nowrap;color:#000}.b>*:first-child{border:0}
.b>span{cursor:default;font-weight:700;min-width:0;overflow:hidden;text-overflow:ellipsis;display:block;line-height:42px}
.b a:hover,.b button:hover,.b .p{background:#000;color:#fff}.b .p:hover{background:#0a43ff}
:focus-visible{outline:3px solid #0a43ff!important;outline-offset:-3px}
dialog{border:2px solid #000;padding:0;width:min(760px,calc(100vw - 20px));color:#000;background:#fff;pointer-events:auto}dialog::backdrop{background:#000a}
pre{margin:0;padding:18px;white-space:pre-wrap;max-height:70vh;overflow:auto;font:400 15px/1.55 system-ui,sans-serif}
.f{display:flex;border-top:2px solid #000}.f button{all:unset;box-sizing:border-box;cursor:pointer;flex:1;text-align:center;padding:14px;font-weight:600}.f button:first-child{background:#000;color:#fff}.f button:hover{background:#0a43ff;color:#fff}
@media(max-width:520px){.b>*{padding:0 11px}.b>span{max-width:33vw}}
</style><div class="b"><a href="../../index.html#${s.slug}">All</a><a href="${to(i-1)}" aria-label="Previous style">&#8249;</a><span></span><a href="${to(i+1)}" aria-label="Next style">&#8250;</a><button class="p">Prompt</button><button class="x" aria-label="Hide this bar">&#215;</button></div><dialog><pre tabindex="0"></pre><div class="f"><button>Copy prompt</button><button>Close</button></div></dialog>`;
const q=x=>r.querySelector(x),d=q('dialog');q('span').textContent=s.name;q('pre').textContent=s.full;
q('.p').onclick=()=>d.showModal();q('.x').onclick=()=>host.remove();
const[c,x]=r.querySelectorAll('.f button');x.onclick=()=>d.close();
c.onclick=async()=>{try{await navigator.clipboard.writeText(s.full)}catch{const t=document.createElement('textarea');t.value=s.full;d.append(t);t.select();document.execCommand('copy');t.remove()}c.textContent='Copied'};
document.body.append(host);
})();
