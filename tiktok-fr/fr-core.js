// TikTok FR: translates on-screen Russian text to French (window.FR dictionary) and shrinks long lines to fit.
(function(){const D=window.FR||{};
 const tr=svg=>svg.replace(/(<text\b[^>]*font-size=")([\d.]+)("[^>]*>)([^<]*)(<\/text>)/g,(m,a,size,b,txt,c)=>{
  let fr=D[txt.trim()]; if(fr===undefined){const t=txt.trim();const r=t.replace(/ СМ$/,' CM').replace(/ КМ\/Ч$/,' KM/H').replace(/ МИН$/,' MIN').replace(/ КМ$/,' KM').replace(/ м$/,' m');if(r===t)return m;fr=r}
  let s=+size; const fit=1180/(fr.length*0.7); if(s>fit) s=Math.max(s*0.55,fit);
  return a+s.toFixed(1)+b+fr+c});
 for(const k of Object.keys(SC)){const f=SC[k];SC[k]=(...a)=>tr(f(...a))}
})();
