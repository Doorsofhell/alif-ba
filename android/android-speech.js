/* Android WebView does not expose browser speech synthesis on all devices.
   Bridge only exists in the signed APK and only for its bundled HTTPS origin. */
(()=>{'use strict';if(!window.AlifAndroid||location.origin!=='https://appassets.androidplatform.net')return;
 let seq=0,current=null,queue=[],recognizer=null;
 class Utterance extends EventTarget{constructor(text=''){super();this.text=text;this.lang='ar-SA';this.rate=1;this.volume=1} }
 const voices=[{name:'Android arabe',lang:'ar-SA',default:false,localService:true,voiceURI:'android-ar'},{name:'Android français',lang:'fr-FR',default:true,localService:true,voiceURI:'android-fr'}];
 const synth=new EventTarget();synth.getVoices=()=>voices;synth.speaking=false;synth.pending=false;
 function fire(o,n,extra={}){const e=new Event(n);Object.assign(e,extra);o.dispatchEvent(e);if(typeof o['on'+n]==='function')o['on'+n](e)}
 function next(){if(current||!queue.length)return;current=queue.shift();synth.pending=queue.length>0;synth.speaking=true;const u=current.u;AlifAndroid.speak(current.id,String(u.text),String(u.lang),Number(u.rate)||1,Math.max(0,Math.min(1,Number(u.volume))));}
 synth.speak=u=>{queue.push({id:'s'+(++seq),u});next()};
 synth.cancel=()=>{const old=current;current=null;queue=[];synth.speaking=synth.pending=false;AlifAndroid.cancel();if(old)fire(old.u,'error',{error:'canceled'})};
 Object.defineProperty(window,'SpeechSynthesisUtterance',{value:Utterance,configurable:true});Object.defineProperty(window,'speechSynthesis',{value:synth,configurable:true});
 class Recognition{start(){if(recognizer)throw Error('Recognition already active');this.id='r'+(++seq);recognizer=this;AlifAndroid.recognize(this.id)}abort(){if(recognizer===this){AlifAndroid.cancelRecognition();recognizer=null;this.onend?.()}}stop(){this.abort()}}
 window.SpeechRecognition=Recognition;window.webkitSpeechRecognition=Recognition;
 window.__alifNativeEvent=(type,id,value)=>{if(type==='ready'){synth.dispatchEvent(new Event('voiceschanged'));return}
  if(type.startsWith('recognition-')){const r=recognizer;if(!r||r.id!==id)return;if(type==='recognition-result')r.onresult?.({results:[[{transcript:value,confidence:1}]]});if(type==='recognition-error')r.onerror?.({error:value});if(type==='recognition-end'){recognizer=null;r.onend?.()}return}
  if(!current||current.id!==id)return;const u=current.u;if(type==='start'){fire(u,'start');return}if(type==='end'||type==='error'){current=null;synth.speaking=false;fire(u,type==='end'?'end':'error',{error:value});next()}};
 document.addEventListener('alifba:native-pause',()=>{synth.cancel();window.AlifAudio?.pause?.()});
})();
