"""Generic share block (copy link / X / Reddit) used by the news pages."""
from urllib.parse import quote
def block(url,txt,slug,label,pitch):
    return f'''<section class="share" aria-label="{label}"><h2>{label}</h2><p>{pitch}</p>
<div class="share-row"><button type="button" class="btn" id="share-copy" data-goatcounter-click="share-{slug}-copy">Copy link</button>
<a class="btn ghost" href="https://x.com/intent/post?text={quote(txt)}&amp;url={quote(url,safe='')}" target="_blank" rel="noopener" data-goatcounter-click="share-{slug}-x">Share on X</a>
<a class="btn ghost" href="https://www.reddit.com/submit?url={quote(url,safe='')}&amp;title={quote(txt)}" target="_blank" rel="noopener" data-goatcounter-click="share-{slug}-reddit">Share on Reddit</a></div>
<p class="fine" id="share-msg" aria-live="polite"></p></section>
<script>(function(){{var b=document.getElementById("share-copy"),m=document.getElementById("share-msg"),u="{url}",t="{txt}";
function copied(){{m.textContent="Link copied. Paste it anywhere."}}
function fallback(){{if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(u).then(copied,manual)}}else manual()}}
function manual(){{var i=document.createElement("input");i.value=u;document.body.appendChild(i);i.select();try{{document.execCommand("copy");copied()}}catch(e){{m.textContent="Copy this link: "+u}}i.remove()}}
b.addEventListener("click",function(){{if(navigator.share){{navigator.share({{title:document.title,text:t,url:u}}).catch(function(e){{if(e&&e.name!=="AbortError")fallback()}})}}else fallback()}})}})();</script>'''
