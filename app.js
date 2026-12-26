const form=document.getElementById("chat-form"), promptBox=document.getElementById("prompt"), messages=document.getElementById("messages"), mic=document.getElementById("mic"), subtitle=document.getElementById("subtitle"), connection=document.getElementById("connection");
let history=[];
function addMessage(who,text){const el=document.createElement("div");el.className="msg "+who;const label=document.createElement("small");label.textContent=who==="user"?"YOU":"J.A.R.V.I.S.";const body=document.createElement("div");body.textContent=text;el.append(label,body);messages.appendChild(el);messages.scrollTop=messages.scrollHeight;}
function speak(text){if(!("speechSynthesis" in window))return;window.speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang="tr-TR";u.rate=1;window.speechSynthesis.speak(u);}
async function send(text){text=(text||"").trim();if(!text)return;addMessage("user",text);history.push({role:"user",content:text});promptBox.value="";subtitle.textContent="İŞLENİYOR...";connection.textContent="CONNECTED";
 const wait=document.createElement("div");wait.className="msg";wait.textContent="JARVIS yanıt hazırlıyor...";messages.appendChild(wait);
 try{const res=await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message:text,history:history.slice(-10,-1)})});const data=await res.json();wait.remove();if(!res.ok)throw new Error(data.error||"Bağlantı hatası");addMessage("assistant",data.reply);history.push({role:"assistant",content:data.reply});history=history.slice(-12);subtitle.textContent="SİSTEM HAZIR · KOMUTUNUZU BEKLİYORUM";speak(data.reply);}
 catch(e){wait.remove();addMessage("assistant",e.message);subtitle.textContent="BAĞLANTI KONTROLÜ GEREKİYOR";connection.textContent="ERROR";}
}
form.addEventListener("submit",e=>{e.preventDefault();send(promptBox.value);});
document.querySelectorAll(".quick").forEach(b=>b.addEventListener("click",()=>send(b.dataset.msg)));
function updateClock(){document.getElementById("clock").textContent=new Intl.DateTimeFormat("tr-TR",{hour:"2-digit",minute:"2-digit"}).format(new Date());}updateClock();setInterval(updateClock,15000);
const SpeechRecognition=window.SpeechRecognition||window.webkitSpeechRecognition;
if(SpeechRecognition){const rec=new SpeechRecognition();rec.lang="tr-TR";rec.interimResults=false;rec.maxAlternatives=1;mic.addEventListener("click",()=>{try{rec.start();mic.textContent="🔴";subtitle.textContent="SİZİ DİNLİYORUM...";}catch(e){}});rec.onresult=e=>{promptBox.value=e.results[0][0].transcript;mic.textContent="🎙";send(promptBox.value);};rec.onerror=()=>{mic.textContent="🎙";subtitle.textContent="MİKROFON İZNİNİ KONTROL EDİN";};rec.onend=()=>{mic.textContent="🎙";};}
else{mic.disabled=true;mic.title="Bu tarayıcı ses tanımayı desteklemiyor. Android Chrome deneyin.";}
