(function(){
  var t=document.querySelector('.nav-toggle'),n=document.getElementById('nav');
  if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)});}
  var f=document.getElementById('quote-form');
  if(!f)return;
  var TO='kwickdraw@gmail.com';
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var ok=true;
    ['name','email','details'].forEach(function(k){
      var el=f.elements[k];var bad=!el.value.trim()||(k==='email'&&!/^\S+@\S+\.\S+$/.test(el.value.trim()));
      el.classList.toggle('err',bad);if(bad&&ok){el.focus();ok=false;}
    });
    if(!ok)return;
    var v=function(k){return (f.elements[k].value||'').trim()};
    var svc=[].slice.call(f.querySelectorAll('input[name=svc]:checked')).map(function(c){return c.value}).join(', ');
    var lines=['Quote request from the Kwick Graphics website','',
      'Name: '+v('name'),'Business: '+v('business'),'Email: '+v('email'),'Phone: '+v('phone'),
      'Best way to reach me: '+v('contact'),'Location: '+v('location'),'',
      'Services needed: '+svc,'Quantity / size: '+v('qty'),'Existing logo or artwork: '+v('art'),'Deadline: '+v('deadline'),'',
      'Project details:',v('details')];
    var body=lines.join('\n');
    var subj='Quote request'+(v('business')?' - '+v('business'):' - '+v('name'));
    var fb=document.getElementById('form-fallback');
    document.getElementById('fallback-text').value='To: '+TO+'\nSubject: '+subj+'\n\n'+body;
    fb.hidden=false;
    window.location.href='mailto:'+TO+'?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(body);
  });
  var cb=document.getElementById('copy-btn');
  if(cb)cb.addEventListener('click',function(){
    var ta=document.getElementById('fallback-text');ta.select();
    try{(navigator.clipboard?navigator.clipboard.writeText(ta.value):Promise.reject()).then(function(){cb.textContent='Copied'},function(){document.execCommand('copy');cb.textContent='Copied'})}catch(x){document.execCommand('copy');cb.textContent='Copied'}
  });
})();
