"""Password prompt shared by every page.

The site is a GitHub Pages site on a personal account, so GitHub cannot limit
who opens it. This prompt keeps out casual visitors who open a link directly.
It is a client-side gate, not access control: the content is still in the HTML
and in the repository.

Only a PBKDF2-SHA256 hash of the password is stored here, never the password.
To change the password, run:

    python3 src/gate.py 'new password'

and paste the printed SALT and HASH below, then rebuild every page.

An unlock is remembered until the browser is closed (a session cookie, shared
by every tab of the site, with sessionStorage as a fallback for file:// pages).
"""

SALT = "6a9561c1737f1f3cefc861be1ecfb831"
HASH = "d1d90ec85b6544b1f53eaecc808ac166e7e2c158cf6c64fb6035812d64dc9ca5"
ITER = 200000

_CSS = """html.gl body{overflow:hidden!important}
html.gl body>*:not(#gate){visibility:hidden!important}
#gate{position:fixed;inset:0;z-index:2147483647;display:flex;align-items:center;justify-content:center;background:#001d6c;font-family:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;color:#161616}
#gate form{background:#fff;width:min(400px,calc(100vw - 32px));padding:32px 32px 24px;box-sizing:border-box;border-top:4px solid #0f62fe}
#gate h1{font-size:20px;font-weight:400;margin:0 0 8px;line-height:1.3}
#gate p{font-size:14px;color:#525252;margin:0 0 24px;line-height:1.45}
#gate label{display:block;font-size:12px;color:#525252;margin-bottom:8px}
#gate input{display:block;width:100%;box-sizing:border-box;height:40px;padding:0 16px;font:inherit;font-size:14px;background:#f4f4f4;border:0;border-bottom:1px solid #8d8d8d;outline:2px solid transparent;outline-offset:-2px;color:#161616}
#gate input:focus{outline-color:#0f62fe}
#gate input[aria-invalid=true]{outline-color:#da1e28}
#gate .gm{min-height:20px;font-size:12px;color:#da1e28;margin:6px 0 16px}
#gate button{height:48px;width:100%;border:0;background:#0f62fe;color:#fff;font:inherit;font-size:14px;text-align:left;padding:0 16px;cursor:pointer}
#gate button:hover{background:#0050e6}
#gate button:focus-visible{outline:2px solid #0f62fe;outline-offset:1px;box-shadow:inset 0 0 0 2px #fff}
#gate button[disabled]{background:#c6c6c6;cursor:wait}"""

_JS = """(function(){
var S="%(salt)s",H="%(hash)s",N=%(iter)d,K="awb_gate";
function ok(){try{if(sessionStorage.getItem(K)===H)return true}catch(e){}
return document.cookie.split(/;\\s*/).indexOf(K+"="+H)>=0}
if(ok())return;
var d=document.documentElement;d.classList.add("gl");
function hex(b){return Array.prototype.map.call(new Uint8Array(b),function(x){return(x<16?"0":"")+x.toString(16)}).join("")}
function derive(pw){var s=new Uint8Array(S.match(/../g).map(function(h){return parseInt(h,16)}));
return crypto.subtle.importKey("raw",new TextEncoder().encode(pw),"PBKDF2",false,["deriveBits"]).then(function(k){
return crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt:s,iterations:N},k,256)}).then(hex)}
function show(){
var g=document.createElement("div");g.id="gate";g.setAttribute("role","dialog");g.setAttribute("aria-modal","true");g.setAttribute("aria-labelledby","gate-h");
g.innerHTML='<form autocomplete="on"><h1 id="gate-h">Password required</h1><p>This site is private. Enter the password to continue.</p>'
+'<input type="text" name="username" value="architecture-whiteboard" autocomplete="username" hidden>'
+'<label for="gate-pw">Password</label><input id="gate-pw" type="password" autocomplete="current-password" required>'
+'<div class="gm" role="alert"></div><button type="submit">Continue</button></form>';
document.body.insertBefore(g,document.body.firstChild);
var f=g.querySelector("form"),i=g.querySelector("#gate-pw"),m=g.querySelector(".gm"),b=g.querySelector("button");
g.addEventListener("keydown",function(e){e.stopPropagation()});g.addEventListener("keyup",function(e){e.stopPropagation()});
if(!(window.crypto&&crypto.subtle)){m.textContent="Open this site over https to sign in.";b.disabled=true;return}
i.focus();
f.addEventListener("submit",function(e){e.preventDefault();if(!i.value)return;b.disabled=true;m.textContent="";
derive(i.value).then(function(v){b.disabled=false;
if(v!==H){i.setAttribute("aria-invalid","true");m.textContent="That password is not right. Try again.";i.select();return}
try{sessionStorage.setItem(K,H)}catch(x){}
document.cookie=K+"="+H+"; SameSite=Lax"+(location.protocol==="https:"?"; Secure":"");
g.remove();d.classList.remove("gl");window.dispatchEvent(new Event("resize"))},
function(){b.disabled=false;m.textContent="Could not check the password in this browser."})})}
if(document.body)show();else document.addEventListener("DOMContentLoaded",show)})();"""

HEAD = (f"<style>{_CSS}</style>\n"
        f"<script>{_JS % {'salt': SALT, 'hash': HASH, 'iter': ITER}}</script>\n"
        "<noscript><style>body>*{display:none!important}body::before{content:\"This site needs JavaScript.\";display:block;padding:32px;font-family:sans-serif}</style></noscript>\n")


def gate(page):
    """Insert the password prompt at the end of the page's <head>."""
    assert page.count("</head>") == 1, "page needs exactly one </head>"
    return page.replace("</head>", HEAD + "</head>", 1)


if __name__ == "__main__":
    import hashlib, secrets, sys
    if len(sys.argv) != 2:
        sys.exit("usage: python3 src/gate.py 'new password'")
    salt = secrets.token_hex(16)
    print(f'SALT = "{salt}"')
    print(f'HASH = "{hashlib.pbkdf2_hmac("sha256", sys.argv[1].encode(), bytes.fromhex(salt), ITER).hex()}"')
