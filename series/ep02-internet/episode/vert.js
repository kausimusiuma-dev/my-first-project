// Vertical 9:16 layout for Shorts: ?vert&h=Header text. Scene sits in the middle, header on top, subtitles below.
(function(){if(!location.search.includes('vert'))return;
 const q=new URLSearchParams(location.search), st=$('stage'), W=540, H=960, VIS=1300, sc=W*1920/VIS/960;
 const css=document.createElement('style');css.textContent=`
 html,body,#stage{width:${W}px;height:${H}px}
 #stage{background:linear-gradient(#0a1838,#05081c 45%,#0a1838)}
 #frame{position:absolute;left:${(W-960*sc)/2}px;top:250px;width:960px;height:540px;transform:scale(${sc});transform-origin:0 0;overflow:hidden;border-radius:6px}
 #vhead{position:absolute;left:22px;right:22px;top:58px;text-align:center;font-family:'Rubik Mono One',Nunito;font-size:31px;line-height:1.2;color:#ffd23f;
  text-shadow:0 4px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 -3px 0 #000}
 #vhead small{display:block;font-family:Nunito;font-weight:900;font-size:22px;color:#fff;margin-top:10px;letter-spacing:.5px}
 #sub{left:22px;right:22px;bottom:auto;top:${250+540*sc+34}px}
 #sub.norm{font-size:34px}#sub.whisper{font-size:32px}#sub.big{font-size:40px}#sub.happy{font-size:40px}#sub.shock{font-size:40px}
 #vtag{position:absolute;left:0;right:0;bottom:56px;text-align:center;font-weight:900;font-size:20px;color:#9fb4dd}`;
 document.head.appendChild(css);
 const fr=document.createElement('div');fr.id='frame';
 ['sv','title1','title2','cardT','listH','label','vig'].forEach(id=>fr.appendChild($(id)));
 st.insertBefore(fr,st.firstChild);
 const h=document.createElement('div');h.id='vhead';h.innerHTML=q.get('h')||'';st.appendChild(h);
 const g=document.createElement('div');g.id='vtag';g.textContent=q.get('tag')||'';st.appendChild(g);
 st.appendChild($('flash'));st.appendChild($('fade'));
})();
