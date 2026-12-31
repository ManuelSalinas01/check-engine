// Every sound is made here while the app runs: no files, no samples. The galaxy and the garage share it.
const SOUND=(()=>{
  const PENTA=[0,2,4,7,9,12,14,16,19,21,24],hz=n=>523.25*2**(n/12); // five-note scale: any order of notes sounds right; 0 is the C above middle C

  // Builds the instruments in an audio context and returns play(name, {x, y}, start time) and wind(0..1)
  function make(c){
    const master=c.createGain(),limit=c.createDynamicsCompressor(),room=c.createConvolver(),wet=c.createGain(),rate=c.sampleRate;
    master.gain.value=.7;Object.entries({threshold:-12,knee:8,ratio:12,attack:.002,release:.18}).forEach(([k,v])=>limit[k].value=v);
    wet.gain.value=.5;room.connect(wet).connect(master);master.connect(limit).connect(c.destination);
    const noise=c.createBuffer(1,rate*2,rate),tail=c.createBuffer(2,rate*2.4,rate);
    {const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
    for(let ch=0;ch<2;ch++){const d=tail.getChannelData(ch);let soft=0;for(let i=0;i<d.length;i++){const f=i/d.length;soft+=(Math.random()*2-1-soft)*(.55*(1-f)+.05);d[i]=soft*(1-f)**3.2}} // a big dark hall
    room.buffer=tail;
    function voice(src,out,t,d,{g=.2,at=.004,pan=0,far=.35}){
      const e=c.createGain(),p=c.createStereoPanner(),s=c.createGain();e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(g,t+at);e.gain.exponentialRampToValueAtTime(.0001,t+Math.max(d,at+.02));
      p.pan.value=Math.max(-.8,Math.min(.8,pan));s.gain.value=far;out.connect(e).connect(p);p.connect(master);p.connect(s).connect(room);src.start(t);src.stop(t+Math.max(d,at+.02)+.03);
    }
    const note=(f,t,d,o={})=>{const s=c.createOscillator();s.type=o.wave||'sine';s.frequency.setValueAtTime(f,t);if(o.to)s.frequency.exponentialRampToValueAtTime(o.to,t+d*(o.bend||.8));voice(s,s,t,d,o)};
    const hiss=(t,d,from,to,o={})=>{const s=c.createBufferSource(),b=c.createBiquadFilter();s.buffer=noise;s.loop=true;b.type='bandpass';b.Q.value=o.q||1.2;b.frequency.setValueAtTime(from,t);b.frequency.exponentialRampToValueAtTime(to,t+d);s.connect(b);voice(s,b,t,d,o)};
    const S={
      // moving over things: a short glass tick whose note follows the place, so a sweep plays a little run
      move:(t,{x=.5,y=.5})=>{const f=hz(PENTA[Math.round(Math.max(0,Math.min(1,(x+1-y)/2))*10)])*2,pan=x*1.4-.7;note(f,t,.09,{g:.24,pan,far:.5});note(f*2.01,t,.04,{g:.096,pan});hiss(t,.018,7000,5000,{g:.16,at:.001,pan,far:.1})},
      // one voice for each kind of star
      symptom:t=>{note(hz(-9),t,.34,{g:.2,wave:'triangle',to:hz(-10)});note(hz(-12)+3,t+.13,.6,{g:.2,wave:'triangle',to:hz(-15)});note(96,t,.4,{g:.3,to:42});hiss(t,.5,300,1400,{g:.07,at:.05})},
      cause:t=>{[0,3,7].forEach((n,i)=>note(hz(n-12),t+i*.075,.42,{g:.14,wave:'triangle'}));hiss(t,.35,900,2600,{g:.045,at:.03})},
      fix:t=>[0,4,7,12,16].forEach((n,i)=>note(hz(n),t+i*.062,.55-i*.03,{g:.13,far:.6})),
      part:t=>[1,2.76,5.4,8.93].forEach((m,i)=>note(415*m,t,.75/(i+1),{g:.225/(i+1),at:.001,far:.5})),
      code:t=>[12,7,19,14,24,19].forEach((n,i)=>note(hz(n),t+i*.042,.07,{g:.108,wave:'square',pan:i%2?.4:-.4,far:.5})),
      topic:t=>{note(hz(7),t,.9,{g:.13,at:.02,far:.8});note(hz(14)*1.002,t+.11,1,{g:.1,at:.02,far:.8})},
      system:t=>{note(65,t,.9,{g:.26,at:.06,to:98});[-12,-5,0,4].forEach((n,i)=>note(hz(n),t+.05+i*.05,1,{g:.075,at:.09,far:.8,pan:i*.4-.6}));hiss(t,.7,250,3200,{g:.08,at:.25})},
      // controls
      press:t=>{note(hz(9),t,.08,{g:.204});note(hz(14),t+.05,.2,{g:.204,far:.5})},
      back:t=>{[14,9,2].forEach((n,i)=>note(hz(n),t+i*.055,.18,{g:.165,far:.5}));hiss(t,.4,2400,300,{g:.068,at:.02})},
      open:t=>[2,9,14].forEach((n,i)=>note(hz(n),t+i*.035,.1,{g:.153,far:.4})),
      close:t=>[14,9,2].forEach((n,i)=>note(hz(n),t+i*.035,.08,{g:.142,far:.3})),
      on:t=>note(hz(0),t,.16,{g:.416,to:hz(7),far:.4}),
      off:t=>note(hz(0),t,.18,{g:.416,to:hz(-12),far:.3}),
      zoomIn:t=>{note(420,t,.17,{g:.408,to:980});hiss(t,.16,900,4200,{g:.136,at:.03})},
      zoomOut:t=>{note(880,t,.19,{g:.36,to:330});hiss(t,.18,3600,700,{g:.12,at:.03})},
      key:t=>{note(hz(PENTA[Math.random()*6|0]+12),t,.035,{g:.175,far:.15});hiss(t,.014,5200,4200,{g:.225,at:.001,far:.05})},
      error:t=>{note(196,t,.13,{g:.17,wave:'triangle'});note(185,t+.14,.26,{g:.17,wave:'triangle'})},
      // journeys
      warp:t=>{note(110,t,.7,{g:.28,at:.05,to:660});hiss(t,.75,300,6000,{g:.182,at:.4,q:.8});note(hz(12),t+.16,.6,{g:.112,far:.9})},
      arrive:t=>{hiss(t,1.3,4200,220,{g:.1,at:.12,q:.8});note(131,t,1.7,{g:.16,at:.3});[-12,-5,2,4,11].forEach((n,i)=>note(hz(n),t+.15+i*.09,1.8,{g:.06,at:.25,far:1,pan:i*.35-.7}))},
      launch:t=>{note(55,t,1.1,{g:.28,at:.1,to:220});hiss(t,1.2,200,5000,{g:.13,at:.7});[0,4,7,12,16,19].forEach((n,i)=>note(hz(n),t+.25+i*.085,.8,{g:.09,far:.8}))},
      remove:t=>{note(620,t,.75,{g:.2,to:46});hiss(t,.7,5000,120,{g:.12,at:.02});note(58,t+.62,.5,{g:.34,to:38})},
    };
    // the wind of flying: silent when the view rests
    const w=c.createBufferSource(),wf=c.createBiquadFilter(),wg=c.createGain(),hum=c.createOscillator(),hg=c.createGain();w.buffer=noise;w.loop=true;wf.type='bandpass';wf.Q.value=.9;wf.frequency.value=220;hum.frequency.value=52;wg.gain.value=hg.gain.value=0;
    w.connect(wf).connect(wg).connect(master);wg.connect(room);hum.connect(hg).connect(master);w.start();hum.start();
    return{names:Object.keys(S),play:(name,o={},t=c.currentTime+.004)=>S[name](t,o),
      wind(v,t=c.currentTime){wg.gain.setTargetAtTime(v*.15,t,.09);hg.gain.setTargetAtTime(v*.13,t,.12);wf.frequency.setTargetAtTime(220+v*1500,t,.1);hum.frequency.setTargetAtTime(52+v*40,t,.12)}};
  }

  let ctx,kit,on=true,moved=0,gust=0;
  try{on=localStorage.getItem('sound')!=='off'}catch{}
  // Browsers stay silent until the first click or key. A sound asked for before that is dropped, not saved up.
  function wake(){const A=window.AudioContext||window.webkitAudioContext;if(!on||!A)return;if(!ctx){ctx=new A({latencyHint:'interactive'});kit=make(ctx)}if(ctx.state!=='running')return ctx.resume()}
  function play(name,o){
    if(!on)return;const asked=performance.now();if(name==='move'){if(asked-moved<45)return;moved=asked} // a fast sweep is a run, not a rattle
    const late=wake();if(!ctx)return;
    if(!late)kit.play(name,o);else late.then(()=>{if(on&&performance.now()-asked<400)kit.play(name,o)},()=>{});
  }
  function wind(v){v=on&&!document.hidden?Math.max(0,Math.min(1,v)):0;if(!kit||ctx.state!=='running'||Math.abs(v-gust)<.004&&v)return;if(!v&&!gust)return;gust=v<.004?0:v;kit.wind(gust)}
  const at=(x,y)=>({x:x/innerWidth,y:y/innerHeight});
  for(const e of ['pointerdown','pointerup','keydown'])addEventListener(e,()=>wake()?.catch(()=>{}),{capture:true,passive:true});
  document.addEventListener('visibilitychange',()=>document.hidden&&wind(0));

  // Buttons, links and menus. data-sound names another sound, or "" for none; entries and systems sound when they open.
  const CONTROL='button,a,summary,select';let under=null;
  document.addEventListener('pointerover',e=>{const b=e.target.closest?.(CONTROL)||null;if(b!==under&&b&&e.pointerType!=='touch')play('move',at(e.clientX,e.clientY));under=b});
  document.addEventListener('focusin',e=>{if(e.target.matches(CONTROL)&&e.target.matches(':focus-visible')){const r=e.target.getBoundingClientRect();play('move',at(r.x+r.width/2,r.y))}});
  document.addEventListener('input',e=>{if(e.target.matches('input'))play('key')});
  document.addEventListener('click',e=>{
    const b=e.target.closest?.(CONTROL);if(!b||b.matches('[data-go],[data-sys],#mute,select'))return;
    const name=b.dataset.sound??(b.matches('summary')?(b.parentElement.open?'close':'open'):b.hasAttribute('aria-pressed')?(b.getAttribute('aria-pressed')==='true'?'off':'on'):'press');if(name)play(name);
  },true);
  const mute=document.getElementById('mute'),show=()=>{mute.setAttribute('aria-pressed',on);mute.title=on?'Sound is on':'Sound is off'};
  if(mute){show();mute.addEventListener('click',()=>{if(on){play('off');wind(0);on=false}else{on=true;play('on')}try{localStorage.setItem('sound',on?'on':'off')}catch{}show()})}
  return{play,wind,make,at,get on(){return on},get state(){return ctx?.state}};
})();
