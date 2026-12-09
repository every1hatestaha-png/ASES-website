'use strict';
document.documentElement.classList.add('js');
const menu=document.querySelector('.menu'),nav=document.querySelector('#navigation');
function toggle(open,returnFocus=false){nav.classList.toggle('open',open);menu.setAttribute('aria-expanded',String(open));if(returnFocus)menu.focus();}
menu.addEventListener('click',()=>toggle(menu.getAttribute('aria-expanded')!=='true'));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.getAttribute('aria-expanded')==='true')toggle(false,true)});
nav.addEventListener('click',e=>{if(e.target.closest('a'))toggle(false)});
matchMedia('(max-width:900px)').addEventListener('change',()=>toggle(false));
const form=document.querySelector('#rfq');
if(form){const cap=new URLSearchParams(location.search).get('capability');if([...form.capability.options].some(o=>o.value===cap))form.capability.value=cap;form.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;const data=new FormData(form),labels={name:'Full name',company:'Company',email:'Business email',phone:'Phone',product:'Component',quantity:'Quantity',capability:'Capability',requirements:'Requirements',specs:'Specifications'};const message=['ASES quotation inquiry',...Array.from(data,([key,value])=>value.trim()?`${labels[key]}: ${value.trim()}`:'').filter(Boolean)].join('\n');const result=document.querySelector('#rfq-result');const note=document.createElement('p');note.textContent='Your inquiry is prepared, not sent. Review it in WhatsApp before sending. Avoid confidential drawings or sensitive specifications.';const a=document.createElement('a');a.className='button outline';a.href='https://wa.me/923151446111?text='+encodeURIComponent(message);a.textContent='Open WhatsApp';result.replaceChildren(note,a);});form.addEventListener('input',()=>document.querySelector('#rfq-result').replaceChildren());}
