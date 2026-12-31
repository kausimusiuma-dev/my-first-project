// TikTok FR: translates on-screen Russian text to French (window.FR dictionary) and shrinks long lines to fit.
(function(){const D=window.FR||{};
 const tr=svg=>svg.replace(/(<text\b[^>]*font-size=")([\d.]+)("[^>]*>)([^<]*)(<\/text>)/g,(m,a,size,b,txt,c)=>{
  const fr=D[txt.trim()]; if(fr===undefined) return m;
  let s=+size; const fit=1180/(fr.length*0.7); if(s>fit) s=Math.max(s*0.55,fit);
  return a+s.toFixed(1)+b+fr+c});
 for(const k of Object.keys(SC)){const f=SC[k];SC[k]=(...a)=>tr(f(...a))}
})();
