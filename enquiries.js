(()=>{
 const projects=PROJECT_MAP;
 function clean(raw){
   if(!raw)return '';
   const u=new URL(raw);
   for(const k of [...u.searchParams.keys()])if(!/^(utm_\w+|gclid|gbraid|wbraid|fbclid|msclkid|dev|q|type|location)$/i.test(k))u.searchParams.delete(k);
   return u.href;
 }
 const external=document.referrer && new URL(document.referrer).origin!==location.origin;
 let first={landing:clean(location.href),referrer:external?document.referrer.split(/[?#]/)[0]:''};
 try{
   const stored=sessionStorage.getItem('hc_source');
   if(stored&&!external&&!/[?&](utm_source|gclid|fbclid|msclkid)=/.test(location.search))first=JSON.parse(stored);
   sessionStorage.setItem('hc_source',JSON.stringify(first));
 }catch{}
 const params=new URL(first.landing).searchParams;
 const ad={};
 for(const k of ['source','medium','campaign','term','content','utm_id','gclid','gbraid','wbraid','fbclid','msclkid'])ad[k]=params.get(['source','medium','campaign','term','content'].includes(k)?'utm_'+k:k)||'';
 const host=first.referrer?new URL(first.referrer).hostname:'';
 const paid=ad.gclid||ad.gbraid||ad.wbraid?'google':ad.msclkid?'bing':'';
 ad.source ||= paid||(ad.fbclid?'facebook':host||'direct');
 ad.medium ||= paid?'cpc':ad.fbclid?'social':host?(/(^|\.)(google|bing|yahoo)\./.test(host)?'organic':'referral'):'(none)';
 const orig=visit;
 window.visit=function(i,custom=false,quoteLayout=""){
   orig(i);
   const [project,developer]=data[i];
   const [path,locality,fields]=projects[project+'|'+developer]||[location.pathname,''];
   const el=id=>document.getElementById(id);
   const msg=el('note'),time=el('when');
   el('leadMount').insertAdjacentHTML('afterbegin',`<form id="sendLead">
   <label>Name<input name="fullName" required maxlength="100" autocomplete="name"></label>
   <label>Phone with country code<input name="phone" required type="tel" autocomplete="tel" maxlength="24" placeholder="+91 98765 43210"></label>
   <label>Email · Optional<input name="email" type="email" maxlength="200" autocomplete="email"></label>
   <input name="trap" hidden autocomplete="off">
   <label style="display:flex;align-items:start;gap:9px"><input type="checkbox" required name="agree" style="width:18px;height:18px;flex:none">I agree to Housing Compass recording my details and referral information and contacting me about this project.</label>
   <button>Send enquiry →</button><p role="status"></p></form>`);
   const f=el('sendLead'),status=f.querySelector('p'),button=f.querySelector('button');
   let layout,interest;
   if(fields){
     const top=custom && el('choice');
     const select=(field,name,value)=>{
       const label=document.createElement('label');
       label.textContent=field[0];
       const input=document.createElement('select');
       input.name=name;
       for(const item of field[1])input.add(new Option(item,item));
       if(field[1].includes(value))input.value=value;
       label.append(input);
       return input;
     };
     layout=select(fields[0],'layout',quoteLayout||(top?top.value:''));
     interest=select(fields[1],'interest',quoteLayout?fields[1][1][0]:top?el('purpose').value:'Site visit');
     time.closest('label').firstChild.textContent=fields[2][0];
     time.value=top?el('slot').value:'';
     panel.querySelector('h2').textContent=quoteLayout?'Request a quote':custom?'Your enquiry':'Plan a visit';
     const details=document.createElement('details');
     details.innerHTML='<summary>Review or edit message</summary>';
     details.append(msg.closest('label'));
     f.prepend(layout.parentElement,interest.parentElement,time.closest('label'),details);
     let generated='';
     const refresh=()=>{
       if(msg.value!==generated && generated)return;
       generated='Hello, I am interested in '+layout.value+' at '+project+'. Please share details about '+interest.value.toLowerCase()+'.'+(time.value?' Could you confirm a visit on '+time.value.replace('T',' at ')+' IST?':'');
       msg.value=generated;
     };
     layout.onchange=interest.onchange=time.onchange=refresh;
     refresh();
     box.scrollTop=0;
   }
   const id=crypto.randomUUID();
   f.onsubmit=async event=>{
     event.preventDefault();
     if(button.disabled)return;
     const v=Object.fromEntries(new FormData(f));
     if(fields&&!msg.value.trim())msg.closest('details').open=true;
     if(!v.fullName.trim()||!msg.value.trim()||!/^[+0-9 ()-]{7,24}$/.test(v.phone)||v.phone.replace(/\D/g,'').length<7){status.textContent='Check your name, phone number and message.';return}
     const lead={...first,...ad,id,name:v.fullName,phone:v.phone,email:v.email,trap:v.trap,consent:!!v.agree,project,developer,location:locality,layout:layout?.value||'',interest:interest?.value||'Site visit',visit:time.value,message:msg.value,projectUrl:location.origin+path,url:clean(location.href),form:quoteLayout?'Configuration quote':custom?'Project enquiry':'Plan visit'};
     button.disabled=true;status.textContent='Sending…';
     try{
       const result=await fetch('https://script.google.com/macros/s/AKfycbyr6kTnxRyeuXpQbkuTgZzwqJ5Fh9vgIMF-t4FEvdSf-7Yz5Kz7Do_O9F6_63kZl0qR/exec',{method:'POST',body:JSON.stringify(lead),credentials:'omit',signal:AbortSignal.timeout(30000)});
       if(!result.ok||!(await result.json()).ok)throw Error();
     }catch{button.disabled=false;status.textContent='Delivery unconfirmed. Please try sending again.';return}
     if(!box.open || !f.isConnected)return;
     show(`<div style="text-align:center;padding:18px 0 12px">
       <svg aria-hidden="true" viewBox="0 0 64 64" width="64" height="64" style="display:block;margin:0 auto 20px"><circle cx="32" cy="32" r="32" fill="#e3f5ec"/><path d="M18 32l9 9 19-20" fill="none" stroke="#14754e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
       <h2 tabindex="-1" style="margin:0 0 14px;font-size:clamp(26px,5vw,36px);line-height:1.15;outline:none">Thanks for enquiring!</h2>
       <p role="status" style="margin:0 auto 24px;line-height:1.6">We’ve received your enquiry about <strong></strong>.<br>Our team will reach out to you shortly.</p>
       <button type="button">Done</button>
     </div>`);
     panel.querySelector('strong').textContent=project;
     panel.querySelector('button').onclick=()=>box.close();
     panel.querySelector('h2').focus();
   };
 };
})();
