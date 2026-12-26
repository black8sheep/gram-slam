D='"Pixelify Sans",system-ui,sans-serif'; B='"Atkinson Hyperlegible",system-ui,sans-serif'
css="""
:root{color-scheme:dark;--ink:#0d1526;--paper:#e9eef6;--glass:#19253de6;--line:#34496b;--panel:#19253d;--edge:#34496b;--shadow:#0b1220;--deep:#0d1526;--mint:#86c5be;--sun:#f0c674;--pink:#f28fbd;--red:#e07a6e;--soft:#a3b1c8;--air:#2a1a28;--hz:#f0c674;--on:#0d1526;--u:1;
--st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px);--sl:env(safe-area-inset-left,0px);--sr:env(safe-area-inset-right,0px)}
*{box-sizing:border-box;min-width:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%;overscroll-behavior:none;-webkit-text-size-adjust:100%;text-size-adjust:100%}
#c,#title>*{opacity:0;transition:opacity .4s}.ready #c,.ready #title>*{opacity:1}
body{margin:0;background:var(--air);color:var(--paper);font:600 calc(15px*var(--u))/1.4 BB;overflow:hidden;position:fixed;inset:0;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
h1,h2,b.n{font-family:DD;font-weight:600;line-height:1.1;margin:0;letter-spacing:.02em;color:var(--sun)}
button{font:inherit;color:inherit;border:0;cursor:pointer;touch-action:manipulation;background:none}
button:focus-visible,input:focus-visible{outline:3px solid var(--mint);outline-offset:3px}
[hidden]{display:none!important}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
#c{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:none}
.screen{position:absolute;inset:0;z-index:20;display:flex;overflow:auto;-webkit-overflow-scrolling:touch;padding:calc(18px + var(--st)) calc(18px + var(--sr)) calc(18px + var(--sb)) calc(18px + var(--sl))}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.5em;background:var(--deep);box-shadow:inset 0 0 0 3px var(--c,var(--edge)),0 4px 0 var(--shadow);min-height:max(48px,calc(48px*var(--u)));padding:0 1.1em;border-radius:10px;font:500 calc(16px*var(--u))/1.1 DD;letter-spacing:.04em;color:var(--t,var(--paper))}
.btn:active{transform:translateY(3px);box-shadow:inset 0 0 0 3px var(--c,var(--edge)),0 1px 0 var(--shadow)}
.btn.big{background:var(--hz);--c:var(--hz);--t:var(--on);--shadow:#8a6a2c;font-size:calc(19px*var(--u));min-height:max(56px,calc(56px*var(--u)))}
.btn[disabled]{opacity:.5;cursor:default}
.row{display:flex;flex-wrap:wrap;gap:calc(10px*var(--u));align-items:center}
/* start page, in the family of Black Sheep and Constellation: title and two framed buttons on top, the scene below */
.chipb{position:absolute;z-index:2;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border-radius:10px;background:var(--glass);color:var(--paper);box-shadow:inset 0 0 0 2px var(--line);font:500 max(15px,calc(15px*var(--u)))/1 DD;letter-spacing:.06em}
#sndL{left:max(16px,calc(var(--sl) + 12px));top:max(14px,calc(var(--st) + 10px))}#menuB{right:max(16px,calc(var(--sr) + 12px));top:max(14px,calc(var(--st) + 10px))}#menuB svg{width:15px;height:12px}
#title{flex-direction:column;align-items:center;overflow:hidden;text-align:center;padding:calc(clamp(64px,10vh,96px) + var(--st)) calc(16px + var(--sr)) 0 calc(16px + var(--sl));background:linear-gradient(#19253df5,#19253dd9 24%,#19253d00 50%)}
#title h1{color:#e9eef6;font-size:clamp(40px,min(12.6vw,11vh),84px);letter-spacing:.02em;text-shadow:0 .06em 0 #8a6a2c}
.two{display:flex;justify-content:center;gap:calc(20px*var(--u));margin-top:calc(12px*var(--u));width:min(94vw,calc(620px*var(--u)))}
.frame{flex:1.45;display:inline-flex;align-items:center;justify-content:center;gap:.55em;min-height:max(56px,calc(60px*var(--u)));padding:0 .7em;border-radius:12px;background:var(--deep);border:3px solid var(--c);color:var(--paper);box-shadow:0 4px 0 var(--shadow);font:500 calc(18px*var(--u))/1.1 DD;letter-spacing:.06em}
.frame.g{--c:var(--hz);background:var(--hz);color:var(--on);box-shadow:0 4px 0 #8a6a2c}.frame.k{--c:#f28fbd;color:#ffd3e6;flex:1}.frame:active{transform:translateY(3px)}.frame svg{width:1.15em;height:1.15em;flex:none;shape-rendering:crispEdges;fill:currentColor}
@media (max-width:480px){.two{gap:14px}.frame{font-size:calc(15px*var(--u));letter-spacing:.03em}}
.frame svg.syr{width:auto!important;height:1.15em!important;aspect-ratio:22/9;shape-rendering:geometricPrecision;overflow:visible}@media (min-aspect-ratio:1/1) and (max-height:520px){#title{padding-top:calc(16px + var(--st))}.two{width:min(56vw,440px)}#title h1{font-size:min(6.4vw,14vh)}}
.mrow{--c:#34496b;--t:var(--paper);display:grid;gap:3px;width:100%;padding:12px 16px;text-align:left;background:var(--deep);box-shadow:inset 0 0 0 3px var(--c),0 5px 0 var(--shadow);border-radius:10px}.mrow b{font:500 calc(18px*var(--u))/1.15 DD;letter-spacing:.04em;color:var(--t)}.mrow small{color:var(--soft);font-size:calc(14px*var(--u))}.mrow:active{transform:translateY(3px)}
.c2{--c:#86c5be;--t:#c8f0e9}.c3{--c:#7fc0f0;--t:#cfeaff}.c4{--c:#f0c674;--t:#ffe2a6}.c5{--c:#f28fbd;--t:#ffd3e6}.c6{--c:#f0a070;--t:#ffd9c2}
#big{display:none;position:absolute;left:50%;transform:translateX(-50%);bottom:calc(16px + var(--sb));padding:7px 13px;border-radius:8px;background:var(--glass);color:var(--soft);font:700 13px/1.2 BB;white-space:nowrap}
@media (max-width:599px),(max-height:520px){#big{display:block}}body:not(.touch) #big{display:block}@media (min-aspect-ratio:1/1) and (max-height:520px){#big{bottom:calc(6px + var(--sb));padding:5px 11px;font-size:12.5px}}
/* in play */
#hud{position:absolute;inset:0;z-index:5;pointer-events:none}#hud>*{position:absolute}
.tag{background:var(--glass);border-radius:9px;padding:.28em .65em}
#tl{left:calc(12px + var(--sl));top:calc(12px + var(--st));display:flex;gap:calc(10px*var(--u));align-items:flex-start}
#map{width:calc(80px*var(--u));height:calc(80px*var(--u));border-radius:50%;background:var(--ink);box-shadow:0 0 0 1px var(--line),0 0 0 4px #0d152680;pointer-events:auto;padding:0;overflow:hidden;flex:none}
#map canvas{width:100%;height:100%;display:block}
.bars{width:calc(132px*var(--u));display:grid;gap:calc(6px*var(--u));padding-top:2px}
.lab{color:#fff;font:500 calc(14px*var(--u))/1 DD;letter-spacing:.03em;line-height:1;text-shadow:0 1px 3px #0d1526}
.bar{height:calc(9px*var(--u));background:#0d1526b3;border-radius:99px;overflow:hidden}
.bar i{display:block;height:100%;width:100%;border-radius:99px;background:#e07a6e;transform-origin:left}
.bar.f{height:calc(5px*var(--u))}.bar.f i{background:#e9eef6}
#shR{display:flex;align-items:center;gap:calc(5px*var(--u))}#shR svg{width:calc(16px*var(--u));height:calc(16px*var(--u));flex:none;margin:-4px 0}#shR .bar{flex:1}.bar.s i{background:linear-gradient(#a9dcff,#58b4f2)}#shR.out{opacity:.55}
#atp{position:relative}#atp::after{content:attr(data-pay);position:absolute;right:calc(10px*var(--u));top:100%;font:700 calc(15px*var(--u))/1 BB;color:#ffd3e6;text-shadow:0 1px 0 #0d1526,0 0 4px #0d1526;opacity:0;pointer-events:none}#atp.pay::after{animation:pay 1.3s ease-out}@keyframes pay{0%{opacity:0;transform:none}15%,65%{opacity:1;transform:translateY(8px)}100%{opacity:0;transform:translateY(16px)}}
.secn{margin:-6px 0 0!important}
#obj{white-space:nowrap;font-size:calc(12px*var(--u));justify-self:start;font-weight:700}
#tr{right:calc(12px + var(--sr));top:calc(12px + var(--st));display:flex;gap:calc(8px*var(--u));align-items:flex-start}
#atp{pointer-events:auto;display:flex;align-items:baseline;gap:.28em;min-height:max(44px,calc(42px*var(--u)));padding:.62em .85em;border-radius:8px;font:500 calc(18px*var(--u))/1 DD;background:var(--glass);box-shadow:inset 0 0 0 2px var(--line);color:var(--sun)}
#atp svg{width:1.15em;height:1.15em;align-self:center;flex:none}#atp b{font-weight:800}#atp small{font-size:.68em}#atp i{font:700 calc(12.5px*var(--u))/1 BB;color:var(--paper);margin-left:.7em;padding-left:.8em;border-left:1px solid var(--line)}
#pause{pointer-events:auto;width:max(44px,calc(42px*var(--u)));height:max(44px,calc(42px*var(--u)));border-radius:8px;background:var(--glass);box-shadow:inset 0 0 0 2px var(--line);display:grid;place-items:center}
#pause::before{content:"";width:28%;height:34%;border:solid var(--paper);border-width:0 .22em}
#rank{right:calc(16px + var(--sr));top:calc(66px*var(--u) + var(--st));font:600 calc(44px*var(--u))/1 DD;color:var(--hz);text-shadow:0 2px 0 #0d1526;transition:transform .12s}
@media (max-width:520px) and (max-aspect-ratio:1/1){#tr{flex-direction:column-reverse;align-items:flex-end}#rank{top:calc(118px*var(--u) + var(--st))}}
#cross{left:50%;top:50%;width:calc(34px*var(--u));height:calc(34px*var(--u));margin:calc(-17px*var(--u));border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #0d152699,inset 0 0 0 1px #0d152699;transition:transform .08s}
#cross::after{content:"";position:absolute;left:50%;top:50%;width:4px;height:4px;margin:-2px;border-radius:50%;background:#fff;box-shadow:0 0 0 1px #0d152699}
#cross.on{border-color:var(--hz)}#cross.hit{transform:scale(.72)}
#guns{right:calc(14px + var(--sr));bottom:calc(14px + var(--sb));display:flex;gap:calc(7px*var(--u));align-items:flex-end}
.gun{pointer-events:auto;position:relative;width:calc(66px*var(--u));min-width:54px;height:max(54px,calc(56px*var(--u)));padding:0;border-radius:8px;background:var(--glass);box-shadow:inset 0 0 0 2px var(--line);text-align:center;line-height:1;touch-action:none;display:grid;place-content:center;justify-items:center;overflow:hidden}
.gun::before{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;transform:scaleX(var(--f,1));transform-origin:left;background:var(--g)}
.gun>*{position:relative}.gun b{font:500 calc(18px*var(--u))/1 DD}.gun span{font-size:max(9.5px,calc(9.5px*var(--u)));font-weight:700;margin-top:4px;letter-spacing:-.01em;white-space:nowrap}
.gun.bm{grid-auto-flow:column;align-items:center;gap:calc(6px*var(--u));color:var(--g)}.gun.bm[hidden]{display:none}.gun.bm svg{width:calc(24px*var(--u));height:calc(24px*var(--u))}.gun.bm b{color:var(--paper)}.gun.bm b::before{display:none!important}.gun.bm::before{display:none}.gun.bm.on{box-shadow:inset 0 0 0 2px var(--g)}
.gun b::before{content:"";display:inline-block;width:.42em;height:.42em;border-radius:50%;background:var(--g);margin-right:.28em;vertical-align:.12em}
.gun.on{background:#2c3f63;box-shadow:inset 0 0 0 2px var(--g)}.gun.on::before{height:5px}.gun.no b{color:var(--red)}
.gun.kit{width:calc(76px*var(--u));margin-left:calc(5px*var(--u));--g:#8fa3af}.gun.kit b::before{display:none}.gun.kit b::after{content:" shots"}.gun.kit b{font:700 12px/1.1 BB;margin-top:5px}.gun.kit b{white-space:nowrap}.gun.kit svg{width:calc(44px*var(--u));height:calc(21px*var(--u))}
.gun.chg{--g:#0000;width:calc(58px*var(--u));order:5}.gun.chg::before{display:none}.gun.chg svg{width:calc(24px*var(--u));height:calc(24px*var(--u))}.gun.chg em{font:700 max(10px,calc(10px*var(--u)))/1 BB;font-style:normal;margin-top:2px}.gun.kit{order:6}
.gun.nudge{animation:ng .5s 5}@keyframes ng{50%{background:var(--hz);color:var(--on);transform:translateY(-6px)}}
#goal{left:0;top:0;font-size:calc(11.5px*var(--u));font-weight:700;white-space:nowrap;will-change:transform}
#goal::before{content:"";display:block;width:calc(11px*var(--u));height:calc(11px*var(--u));margin:calc(2px*var(--u)) auto calc(4px*var(--u));background:var(--mint);transform:rotate(45deg)}
#toast{left:50%;top:31%;transform:translate(-50%,0);text-align:center;font:500 calc(18px*var(--u))/1.3 DD;width:max-content;max-width:min(86vw,24em);background:var(--glass);border-radius:8px;padding:.6em 1em;opacity:0;transition:opacity .25s}#toast.show{opacity:1}
#boss{left:50%;top:calc(112px*var(--u) + var(--st));transform:translateX(-50%);width:min(82vw,calc(420px*var(--u)));text-align:center;display:grid;gap:7px}#boss .n{color:#fff;font-size:calc(15px*var(--u));text-shadow:0 1px 5px #0d1526}#boss .bar i{background:var(--hz)}
@media (min-aspect-ratio:1/1){#boss{top:calc(14px + var(--st));width:min(38vw,460px)}}
#dmg{inset:0;overflow:hidden}#dmg>*{position:absolute;left:50%;top:50%;opacity:0;will-change:transform,opacity}
.dir{width:calc(104px*var(--u));height:calc(38px*var(--u));margin:calc(-19px*var(--u)) 0 0 calc(-52px*var(--u))}.dir svg{width:100%;height:100%;overflow:visible}.dir path{fill:#ff5a5a;stroke:#0d1526;stroke-width:3;paint-order:stroke;stroke-linejoin:round}
#dmg>i{width:90vmin;height:90vmin;margin:-45vmin 0 0 -45vmin;border-radius:50%;background:radial-gradient(closest-side,#f0243fd9,#ff5a5a73 45%,#ff5a5a00)}
#vig{inset:0;opacity:0;transition:opacity .18s}
#vig.hurt{opacity:1;transition:none;box-shadow:inset 0 0 calc(110px*var(--u)) calc(20px*var(--u)) #e8364fb3}#vig.heal{opacity:1;box-shadow:inset 0 0 calc(110px*var(--u)) calc(24px*var(--u)) #e9fff499}#vig.slow{opacity:1;box-shadow:inset 0 0 calc(130px*var(--u)) calc(34px*var(--u)) #0d1526b3}
.num{left:0;top:0;font:500 calc(17px*var(--u))/1 DD;color:#fff;text-shadow:0 0 3px #0d1526,0 1px 4px #0d1526;will-change:transform,opacity;white-space:nowrap}
.num.crit{font-size:calc(25px*var(--u));color:#ffe2a6}.num.block{font-size:calc(14px*var(--u));color:#d6e0e5}.num.atp{color:#ffd58a;font-size:calc(16px*var(--u))}
#touch{inset:0}#touch>*{position:absolute}
#stick{width:calc(116px*var(--u));height:calc(116px*var(--u));margin:calc(-58px*var(--u));border-radius:50%;background:#0d152640;box-shadow:inset 0 0 0 1.5px #ffffff66}
#stick i{position:absolute;left:50%;top:50%;width:calc(48px*var(--u));height:calc(48px*var(--u));margin:calc(-24px*var(--u));border-radius:50%;background:#ffffffd9}
.tb{pointer-events:auto;border-radius:50%;background:#0d152659;box-shadow:inset 0 0 0 1.5px #ffffff8c;display:grid;place-items:center;touch-action:none;padding:0;--d:62px;width:max(48px,calc(var(--d)*var(--u)*var(--k,1)));height:max(48px,calc(var(--d)*var(--u)*var(--k,1)))}
.tb svg{width:42%;height:42%}.tb.dn{background:#f0c674b3}
#bFire{--d:88px;right:calc(16px + var(--sr));bottom:calc(20px + var(--sb));background:#e07a6eb3}
#bDash{--d:66px;right:calc(114px*var(--u) + var(--sr));bottom:calc(16px + var(--sb));background:conic-gradient(#19253d80 calc(var(--p,1)*360deg),#0d152659 0)}
#bJump{right:calc(100px*var(--u) + var(--sr));bottom:calc(92px*var(--u) + var(--sb))}
#bFocus{--d:58px;right:calc(20px*var(--u) + var(--sr));bottom:calc(120px*var(--u) + var(--sb))}
body.touch:not(.btns) .tb{display:none}
/* left thumb: move, with jump just above it. Right thumb: look, with the vials in the corner below it. The top corner keeps only shop and pause */
body.touch #guns{left:auto;top:auto;right:calc(12px + var(--sr));bottom:calc(12px + var(--sb));display:grid;grid-template-columns:repeat(6,1fr);width:min(calc(206px*var(--u)),56vw);gap:calc(7px*var(--u))}
#foW{left:50%;top:calc(50% + 34px*var(--u));width:calc(64px*var(--u));height:calc(5px*var(--u));transform:translateX(-50%)}#foW[hidden]{display:none}#foW i{background:#e9eef6}
#map{padding:calc(6px*var(--u))!important;background:repeating-conic-gradient(from -2.5deg,#0d1526 0 5deg,#0000 5deg calc(360deg/var(--kq,6))),conic-gradient(var(--hz) calc(var(--kn,0)/var(--kq,6)*1turn),#34496b 0)!important;box-shadow:0 0 0 2px #0d1526!important}#map canvas{border-radius:50%;box-shadow:0 0 0 2px #0d1526}#map.open{background:#86c5be!important}#map.hit{animation:mh .45s ease-out}@keyframes mh{35%{transform:scale(1.1)}}#map.glow{animation:gl .9s infinite}
.gun:not(.chg)>em{display:none}.gun.bag{box-shadow:inset 0 0 0 2px #cfe5f3!important}.gun.bag>b,.gun.bag>span{display:none!important}.gun.bag:not(.chg)>em{display:grid;grid-auto-flow:column;align-items:center;gap:3px;font:700 max(12px,calc(13px*var(--u)))/1 BB;font-style:normal}.gun.bag>em svg{width:calc(22px*var(--u));height:calc(26px*var(--u))}.gun.press{animation:pr .32s linear}@keyframes pr{from{box-shadow:inset 0 0 0 2px var(--line),inset 0 0 0 0 #cfe5f388}to{box-shadow:inset 0 0 0 2px #cfe5f3,inset 0 -60px 0 0 #cfe5f388}}.gun.nope{animation:np .32s}@keyframes np{20%,60%{transform:translateX(-4px)}40%,80%{transform:translateX(4px)}}
@media (max-width:520px) and (max-aspect-ratio:1/1){.bars{width:calc(112px*var(--u))}#atp i{margin-left:.45em!important;padding-left:.55em!important}}
body.dying #c{filter:grayscale(1) contrast(1.12) brightness(.62);transition:filter 1.2s ease-in}#fall{position:absolute;inset:0;z-index:28;pointer-events:none;overflow:hidden}#fall::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,#0000 30%,#000a 78%,#000 118%);opacity:0;transition:opacity 1.1s}#fall.on::before{opacity:1}#fall::after{content:"";position:absolute;inset:0;background:#05070b;opacity:0;transition:opacity .55s}#fall.out::after{opacity:1}
#fall .band{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%) scaleY(0);background:#05070bd9;padding:clamp(14px,3.4vh,34px) 0;text-align:center;transition:transform .16s cubic-bezier(.2,1.3,.4,1)}#fall.word .band{transform:translateY(-50%) scaleY(1)}#fall .band b{display:inline-block;font:700 clamp(38px,min(12.4vw,25vh),128px)/1 DD;letter-spacing:.02em;color:#d8434e;text-shadow:0 .05em 0 #000;transform:scale(1.7);opacity:0;white-space:nowrap}#fall.word .band b{animation:slam 3s forwards}@keyframes slam{0%{transform:scale(1.7);opacity:0}7%{transform:scale(.97);opacity:1}10%{transform:scale(1)}100%{transform:scale(1.06);opacity:1}}
#end{padding:0;display:block;animation:fdin .7s}#end[hidden]{display:none}#end.lost{background:#05070b}#end.won{background:#0d1526}@keyframes fdin{from{opacity:0}}
.ep{min-height:100%;box-sizing:border-box;padding:calc(18px + var(--st)) calc(22px + var(--sr)) calc(20px + var(--sb)) calc(22px + var(--sl));display:grid;grid-template-columns:minmax(0,1fr);align-content:center;justify-items:center;gap:clamp(12px,2.2vh,22px)}
.ep figure{margin:0;display:grid;justify-items:center;gap:8px}#endPic{display:block;height:min(47vh,520px);width:auto;max-width:100%;aspect-ratio:4/5;border-radius:12px;box-shadow:0 0 0 2px #ffffff26;-webkit-touch-callout:default;user-select:auto;-webkit-user-select:auto;pointer-events:auto}.ep figcaption{color:#8d98a8;font-size:13px}
.ep>div{width:min(100%,440px);display:grid;gap:clamp(10px,1.7vh,16px)}.ep p{margin:0;font-size:max(16px,calc(16px*var(--u)));line-height:1.42;color:#d5dce7}.ep p b{color:#fff}#endT{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#endBest{color:#f0c674!important;font-weight:700;font-size:max(14px,calc(14px*var(--u)))!important}
#vit.glow{box-shadow:0 0 0 3px #f0c674;border-radius:8px;outline:6px solid #0d1526b0}#dream{position:absolute;inset:0;z-index:41;overflow:hidden;pointer-events:auto}#dream[hidden]{display:none}#dream.out{pointer-events:none}#dream.out.fast{opacity:0;transition:opacity .35s ease}#ecg{position:absolute;left:0;top:0;pointer-events:none}#dream.on #ecg{animation:ecg 18s linear both}@keyframes ecg{0%{opacity:1}18.33%{opacity:1}20%{opacity:0}77.22%{opacity:0}79.44%{opacity:1}100%{opacity:1}}#dream .blk{position:absolute;inset:0;background:#05080f}#dream.on .blk{animation:blk 18s ease-in-out both}@keyframes blk{0%{opacity:1}13.33%{opacity:1}18.89%{opacity:0}77.78%{opacity:0}84.44%{opacity:1}100%{opacity:1}}/* into the mouth: the trace and the black go together, the trace a touch ahead so it never sits on the new scene */#dream.out{background:#05080f}#dream.out:not(.fast){animation:gone 1.9s ease-in-out .35s both}@keyframes gone{from{opacity:1}to{opacity:0}}#dream.out .blk{display:none}#dream.out #ecg{animation:last .85s ease-out both}@keyframes last{from{opacity:1}to{opacity:0}}#dream.out .vg,#dream.out #skipDream{opacity:0;transition:opacity .5s}#dream .vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,#05080f00 35%,#05080fd9 100%)}#skipDream{position:absolute;right:calc(16px + var(--sr,0px));bottom:calc(16px + var(--sb));z-index:2}#end.down figure,#end.down .shr{display:none}#end.down .ep{grid-template-columns:minmax(0,440px)!important}#end.down #endT{position:static;width:auto;height:auto;clip-path:none;margin:0;color:#f2f4f7;font:500 clamp(26px,calc(28px*var(--u)),40px)/1.15 DD;text-wrap:balance}#pStat{color:#f0c674;font-weight:700;margin:-4px 0 2px!important}#pStat:empty{display:none}.shr{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px}.shr button{min-height:48px;border-radius:10px;background:none;box-shadow:inset 0 0 0 2px #55657f;color:#e9eef6;font:700 15.5px/1.1 BB;padding:0 .5em}.shr button:active{background:#ffffff1a}#again{border-radius:12px;min-height:56px;font:600 max(21px,calc(22px*var(--u)))/1.15 DD;background:#f0c674;color:#0d1526}#end.lost #again{background:#d8434e;color:#fff}
.dLinks{display:grid;grid-template-columns:repeat(3,1fr)}.dLinks button{background:none;border-radius:8px;min-height:44px;padding:4px;color:#aeb7c4;font:700 max(14.5px,calc(14.5px*var(--u)))/1.2 BB;position:relative}.dLinks button+button::before{content:"";position:absolute;left:0;top:32%;bottom:32%;width:1px;background:#39424f}.dLinks button:active,.dLinks button:focus-visible{color:#fff;background:#ffffff12;outline:none}
@media (min-aspect-ratio:1/1){.ep{grid-template-columns:auto minmax(0,440px);justify-content:center;align-items:center;gap:clamp(24px,5vw,72px)}#endPic{height:min(calc(100vh - 64px),720px)}}
#mode .card{width:min(100%,calc(440px*var(--u)));--edge:#f0c674}#mode h2{text-align:center;color:#f0c674;font:500 max(20px,calc(20px*var(--u)))/1.2 DD}#mode .opt{display:grid;gap:9px;text-align:left;background:#0d1526;border-radius:10px;padding:15px 16px 16px;box-shadow:inset 0 0 0 3px var(--o)}#mode .f{--o:#f0c674;--t:#ffe2a6}#mode .o{--o:#7fc0f0;--t:#cfe8fb}#mode .opt b{display:flex;align-items:center;gap:11px;color:var(--t);font:600 max(24px,calc(24px*var(--u)))/1 DD}#mode .opt svg{height:.86em;fill:currentColor;shape-rendering:crispEdges;flex:none}#mode .opt span{color:#fff;font:400 max(16px,calc(16px*var(--u)))/1.4 BB}#mode .opt:active{background:#22304f}#mode .btn{width:100%;--edge:#34496b;--line:#34496b;box-shadow:inset 0 0 0 3px #34496b,0 3px 0 #0b1220}#mode .btn:focus-visible,#mode .opt:focus-visible{outline:3px solid #86c5be;outline-offset:3px}
#tapL{position:absolute;left:0;top:42%;bottom:0;width:46%;border-radius:0 26px 26px 0;background:#f0c67433;box-shadow:inset 0 0 0 3px #f0c67499;animation:tl 1.1s ease-in-out infinite;display:grid;place-content:center;color:#fff;font:600 calc(20px*var(--u))/1 DD;text-shadow:0 2px 0 #0d1526}@keyframes tl{50%{opacity:.45}}
body.touch #rank{right:auto;left:calc(16px + var(--sl));top:calc(108px*var(--u) + var(--st))}
/* two rows of equal width: three vials on top, then change drugs and shots left */
body.touch .gun,body.touch .gun.on{width:auto;min-width:0;margin:0;padding:0 2px;height:max(48px,calc(48px*var(--u)));border-radius:8px;grid-column:span 2;grid-row:2}
body.touch .gun.bm{grid-row:1}body.touch [data-n="1"] .bm{grid-column:span 6}body.touch [data-n="2"] .bm{grid-column:span 3}
body.touch .gun b{font-size:calc(15px*var(--u))}body.touch .gun span{display:block;margin-top:3px;font-size:clamp(9px,calc(9.6px*var(--u)),15px);line-height:1;letter-spacing:-.02em;white-space:normal}
body.touch .gun.chg,body.touch .gun.kit{grid-row:3;grid-column:span 3;height:max(44px,calc(44px*var(--u)));grid-auto-flow:column;align-items:center;gap:calc(6px*var(--u))}
body.touch .gun.chg em,body.touch .gun.kit b{margin:0;font:700 max(12px,calc(12.5px*var(--u)))/1.1 BB;letter-spacing:0}body.touch .gun.chg em{width:min-content;text-align:left}@media (min-width:360px){body.touch .gun.chg em{width:auto;white-space:nowrap;font-size:max(11px,calc(11px*var(--u)));letter-spacing:-.02em}}body.touch .gun.chg svg{width:calc(17px*var(--u));height:calc(17px*var(--u))}body.touch .gun.kit svg{display:block;width:calc(32px*var(--u));height:calc(16px*var(--u))}
body.btns #guns{bottom:calc(192px*var(--u) + var(--sb))}
@media (min-aspect-ratio:1/1){body.btns #guns{bottom:calc(12px + var(--sb));right:calc(190px*var(--u) + var(--sr))}}
#load{left:50%;top:50%;width:calc(58px*var(--u));height:calc(58px*var(--u));margin:calc(-29px*var(--u));border-radius:50%;background:conic-gradient(var(--hz) calc(var(--p,1)*360deg),#0d152666 0);-webkit-mask:radial-gradient(closest-side,#0000 86%,#000 88%);mask:radial-gradient(closest-side,#0000 86%,#000 88%)}
#region{left:50%;top:22%;transform:translate(-50%,-50%);width:92vw;text-align:center;font:600 calc(36px*var(--u))/1.1 DD;letter-spacing:.03em;color:#fff;text-shadow:0 2px 0 #0d1526,0 2px 16px #0d1526cc;opacity:0;transition:opacity .5s}#region.show{opacity:1}
.vial h3 span,.gun b,#atp b,#qzN,.item em,.stats b,.chip b,.num{font-family:BB!important;font-weight:700!important;letter-spacing:0!important}
#title,#title.screen{background:none!important}#title h1{color:#f0c674;text-shadow:0 .075em 0 #0d1526,.03em 0 0 #0d1526,-.03em 0 0 #0d1526,0 -.03em 0 #0d1526}
/* start page buttons: dark glass with a colored frame, as in Black Sheep */
.frame{background:#0d15268c;box-shadow:none;text-shadow:0 2px 0 #0a101c}.frame.g{background:#0d15268c;color:#ffe2a6;box-shadow:none;outline:3px solid #86c5be;outline-offset:2px}.frame.k{color:#ffd3e6}.frame:active{background:#0d1526cc}
.chipb{background:#0a101c8c;box-shadow:none;color:#fff}#big{background:#0a101c8c;color:#dfe6f2}
#lost{position:absolute;inset:0;z-index:60;display:grid;place-content:center;justify-items:center;gap:16px;padding:24px;text-align:center;background:#0d1526f2}#lost p{margin:0;max-width:26ch;font-size:17px}
body:has(.modal:not([hidden])) #tut{visibility:hidden}#tutI .keys{flex-wrap:nowrap}#tut #tutI:has(.keys){width:auto}#skipTut kbd{margin-left:.7em;font-size:max(12px,calc(12px*var(--u)));background:#0d1526;color:#e9eef6;padding:.35em .55em}#tut.info #skipTut{background:var(--hz);color:var(--on);border-radius:9px;padding:0 1.3em;font:500 calc(15px*var(--u))/1 DD}.gun.chg.glow,#obj.glow{animation:gl .9s infinite}
#flash{inset:0;opacity:0;background:radial-gradient(closest-side at 50% 50%,#e8364f66,#e8364f99 70%,#d61f3cd9 140%)}
#tut{grid-template-columns:auto 1fr auto}#tut>div:nth-child(2){grid-column:2/4}#tutD{grid-column:1/3}#skipTut{grid-column:3}#tut #tutI{width:calc(50px*var(--u))}
#stage{inset:0;display:grid;place-content:center;justify-items:center;gap:calc(8px*var(--u));text-align:center;opacity:0;pointer-events:none;background:radial-gradient(closest-side at 50% 50%,#0b12208c,#0b1220e0 130%);transition:opacity .16s ease}#stage.on{opacity:1}#stage.out{opacity:0;transition:opacity .3s ease .1s}#stage.out span{opacity:0;animation:none;transition:opacity .18s}
#stage span{font:500 calc(16px*var(--u))/1.2 DD;color:var(--sun);letter-spacing:.06em}#stage b{font:600 min(calc(44px*var(--u)),10.4vw)/1.1 DD;color:#fff;letter-spacing:.03em}#stage.on span,#stage.on b{animation:stg .22s ease both}#fly{position:absolute;z-index:40;pointer-events:none;transform-origin:0 0;white-space:nowrap;font:600 40px/1.1 DD;letter-spacing:.03em;color:#fff}#stage b{white-space:nowrap}
@keyframes stg{from{opacity:0;transform:translateY(12px)}}
/* cards */
.modal{background:#0a101ca6;z-index:30}
.card{margin:auto;background:var(--panel);padding:calc(20px*var(--u));width:min(100%,calc(560px*var(--u)));box-shadow:0 -4px 0 var(--edge),0 4px 0 var(--edge),-4px 0 0 var(--edge),4px 0 0 var(--edge);display:grid;gap:calc(14px*var(--u))}
.card.s{width:min(100%,calc(380px*var(--u)))}
.card h2{font-size:calc(23px*var(--u))}.card h3.s{margin:0;font:500 calc(16px*var(--u))/1.2 DD;color:var(--sun)}.card p{margin:0;max-width:60ch}.dim{color:var(--soft)}
.head{display:flex;justify-content:space-between;align-items:center;gap:12px}
.items{display:grid;grid-template-columns:repeat(auto-fill,minmax(calc(138px*min(var(--u),1.25)),1fr));gap:9px}
.item{position:relative;background:var(--deep);box-shadow:inset 0 0 0 2px var(--line);border-radius:10px;padding:0 0 9px;display:grid;grid-template-rows:auto auto 1fr auto;gap:4px;text-align:left;overflow:hidden;line-height:1.25}.item>*{margin:0 10px}.item:active{background:#22304f}
.item .pic{margin:0;height:calc(74px*min(var(--u),1.2));background:linear-gradient(#22304f,#1a2540);display:grid;place-items:center;font-style:normal;margin-bottom:5px}.item .pic svg{height:78%;width:auto}.item .pic img{height:88%;width:auto;max-width:94%;object-fit:contain}
.item span{font-weight:700;font-size:max(13.5px,calc(14px*var(--u)))}.item small{color:var(--soft);font-size:max(12px,calc(12px*var(--u)))}.item em{font-style:normal;font-weight:800;color:var(--sun);display:flex;align-items:center;gap:.35em;margin-top:4px;font-size:max(14px,calc(14.5px*var(--u)))}.item em svg,#shopAtp svg{width:1.1em;height:1.1em}
.item u{position:absolute;left:7px;top:7px;margin:0!important;text-decoration:none;font:700 max(10.5px,calc(10.5px*var(--u)))/1 BB;color:var(--paper);background:#0d1526b3;border-radius:5px;padding:.3em .5em}.item.short .pic,.item.short span,.item.short small{opacity:.55}.item.short em{color:#e07a6e}.item.have em{color:var(--mint)}.item[disabled]{cursor:default}
@media (max-width:460px){.item:last-child:nth-child(odd){grid-column:1/-1}}
.page{display:grid;gap:clamp(11px,1.6vh,16px);align-content:start;max-width:560px;margin:0 auto;width:100%}.page #itBack{justify-self:start;min-height:44px;padding:0 1em;font-size:16px}.pic.big{position:relative;height:clamp(110px,19vh,190px)!important;border-radius:10px;background:linear-gradient(#22304f,#1a2540);display:grid;place-items:center;font-style:normal}.pic.big svg{height:80%;width:auto}.pic.big img{height:90%;max-width:92%;object-fit:contain}.pic.big u{position:absolute;left:10px;top:10px;text-decoration:none;font:700 13px/1 BB;color:var(--paper);background:#0d1526b3;border-radius:5px;padding:.35em .55em}.page h3.s{font-size:calc(21px*var(--u))!important}
.how{background:var(--deep);border-radius:10px;padding:11px 14px}.how h4{margin:0 0 3px;color:var(--mint);font:700 max(13px,calc(13px*var(--u)))/1.3 BB}.how p{margin:0;font-size:max(14.5px,calc(15px*var(--u)));line-height:1.4}.stats2{display:grid;gap:7px}.stat{display:grid;grid-template-columns:5.6em 1fr;align-items:center;font-size:max(13.5px,calc(14px*var(--u)))}.stat i{height:9px;border-radius:9px;background:var(--deep);overflow:hidden}.stat b{display:block;height:100%;background:var(--hz);border-radius:9px}.page #itBuy{position:sticky;bottom:6px;z-index:2;opacity:1;box-shadow:inset 0 0 0 3px var(--hz),0 4px 0 #8a6a2c,0 0 0 8px var(--panel);margin:4px 0 10px;width:min(100%,340px);justify-self:center}.page #itBuy[disabled]{background:#34496b;color:var(--paper);box-shadow:0 0 0 8px var(--panel)}.page #itBuy svg{width:1.05em;height:1.05em}
#shop .card{width:min(100%,calc(720px*var(--u)));height:100%}#items{gap:calc(18px*var(--u))!important;padding-right:4px;flex:1!important}#items section{display:grid;gap:8px}#shopAtp{display:inline-flex;align-items:center;gap:.3em;margin-left:.5em;color:var(--sun);font:700 .82em/1 BB;vertical-align:.02em}.dot{display:inline-block;width:.7em;height:.7em;border-radius:50%;margin-right:.45em}
label.opt{display:flex;justify-content:space-between;align-items:center;gap:14px;min-height:50px;border-top:1px solid var(--line)}label.opt:first-of-type{border:0}label.opt small{display:block;color:var(--soft);font-size:.85em}
input[type=checkbox]{appearance:none;-webkit-appearance:none;margin:0;flex:none;width:50px;height:30px;border-radius:99px;background:#34496b;position:relative;cursor:pointer}
input[type=checkbox]::after{content:"";position:absolute;width:24px;height:24px;border-radius:50%;background:#fff;left:3px;top:3px;transition:left .12s}
input[type=checkbox]:checked{background:var(--mint)}input[type=checkbox]:checked::after{left:23px}
input[type=range]{width:min(46vw,190px);height:44px;accent-color:var(--mint);font-size:16px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(calc(98px*var(--u)),1fr));gap:calc(12px*var(--u))}.stats div{line-height:1.25;color:var(--soft);font-size:.88em}.stats b{font-size:calc(23px*var(--u));font-weight:800;display:block;color:var(--paper)}
#bigmap canvas{width:min(100%,62vh);justify-self:center;border-radius:16px;background:#0d1526}
/* cards that must fit any screen: the middle scrolls if it has to, the button never leaves */
.fit{overflow:hidden;padding:calc(12px + var(--st)) calc(12px + var(--sr)) calc(12px + var(--sb)) calc(12px + var(--sl))}
.fit .card{display:flex;flex-direction:column;max-height:100%;padding:clamp(12px,2.2vh,22px) clamp(14px,4vw,24px);gap:clamp(8px,1.4vh,14px)}
.fit .card>*{flex:none}.fit .mid{flex:0 1 auto;min-height:0;overflow:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;display:grid;gap:clamp(8px,1.5vh,14px);align-content:start}
.fit p{font-size:clamp(14px,calc(15px*var(--u)),18px);line-height:1.38}.fit .btn.big{min-height:50px}.half{display:grid;gap:clamp(7px,1.3vh,14px);align-content:start}
.fit .vial{gap:5px}.fit .seg button{min-height:clamp(42px,6.4vh,56px);font-size:clamp(11px,3.05vw,calc(13px*var(--u)));overflow-wrap:normal;hyphens:manual}
.fit #qzO button{min-height:clamp(44px,6.6vh,56px)}
@media (min-aspect-ratio:1/1) and (max-height:600px){.fit .card{width:min(100%,900px)}.fit .mid{grid-template-columns:1fr 1.15fr;gap:18px}#chart .mid{gap:22px}#chart .foot{padding:9px 16px 13px}#chart .head{padding:10px 18px 6px}.fit .seg button{font-size:12px}.fit .btn.big{min-height:44px;font-size:17px}}
@media (max-height:600px) and (max-aspect-ratio:1/1){.fit p{font-size:13.5px;line-height:1.32}.fit .pt{padding:7px 10px;font-size:14px}.fit .seg button{min-height:40px}.fit .btn.big{min-height:46px}}
@media (min-aspect-ratio:1/1) and (max-height:360px){.fit .card{gap:6px;padding:10px 16px}.fit .half{gap:5px}.fit .vial{gap:3px}.fit .vial h3{font-size:14px}.fit .seg button{min-height:36px}.fit .pt{padding:6px 10px}.fit p{font-size:14px;line-height:1.32}.fit .btn.big{min-height:42px}.fit .card h2{font-size:19px}#chart h3.s{display:none}#chart .head{padding:7px 18px 5px}#chart .mid{padding-bottom:9px}#chart .foot{padding:6px 16px 10px}#chart .foot .btn{min-height:38px}#chart .btn.hint{min-height:36px}.vials{gap:5px}}
/* case card: title, then the case, then the vials, then the button on its own strip */
#chart .card{padding:0;gap:0;overflow:hidden}#chart .head{padding:clamp(12px,2vh,18px) clamp(14px,4vw,22px) clamp(8px,1.2vh,12px)}#chart .mid{padding:clamp(2px,.6vh,6px) clamp(14px,4vw,22px) clamp(14px,2.4vh,22px);gap:clamp(14px,2.3vh,22px)}
#chart .half{gap:clamp(7px,1.1vh,11px)}#chart h3.s{font-size:clamp(14px,calc(15px*var(--u)),18px)}.box{background:var(--deep);border-radius:10px;padding:clamp(10px,1.5vh,14px) 13px;display:grid;gap:clamp(6px,1vh,9px)}.who{display:grid;gap:2px;font-size:clamp(13.5px,calc(14.5px*var(--u)),17px);line-height:1.3;padding-bottom:clamp(6px,1vh,9px);border-bottom:1.5px solid var(--edge)}
.vials{display:grid;gap:clamp(9px,1.5vh,14px)}#chart .foot{background:#121b2e;border-top:2px solid var(--edge);padding:clamp(12px,1.9vh,18px) clamp(14px,4vw,22px) clamp(15px,2.2vh,21px);display:grid;justify-items:center}#chart .foot .btn{width:min(100%,320px)}
.btn.hint{min-height:44px;padding:0 1em;font-size:16px}.fit .head{min-height:0}
#chX{display:flex;flex-wrap:wrap;gap:5px 7px;font-size:13.5px;line-height:1.25}#chX b{width:100%;color:var(--sun);font:500 15px/1.2 DD}#chX span{background:var(--deep);border-radius:7px;padding:5px 9px;font-weight:700}
.mid1{text-align:center;justify-items:stretch;gap:calc(12px*var(--u))}.mid1 h2{font-size:calc(27px*var(--u));margin-bottom:2px}.mid1 p{margin:0 auto}.mid1 .btn{width:100%;padding:0 .5em}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:calc(10px*var(--u))}.btn.plain{background:none;box-shadow:none;color:var(--soft);min-height:44px}.mid1 #keys{font-size:max(12.5px,calc(13px*var(--u)));line-height:1.45;padding-top:calc(10px*var(--u));border-top:1px solid var(--line)}body.touch #keys{display:none}
/* chart before each area */
.pt{background:var(--deep);box-shadow:inset 4px 0 0 var(--hz);border-radius:8px;padding:10px 12px}.pt b{display:block}
.vial{display:grid;gap:7px}.vial h3{margin:0;font:500 calc(16px*var(--u))/1.2 DD;color:var(--paper);display:flex;justify-content:space-between}.vial h3 span{color:var(--soft);font-weight:600}
.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.seg button{box-shadow:inset 0 0 0 1.5px var(--line);min-height:50px;border-radius:8px;background:var(--deep);padding:4px 5px;font-size:max(11.5px,calc(12px*var(--u)));font-weight:700;line-height:1.2;overflow-wrap:anywhere}
.seg button[aria-pressed=true]{background:#24324d;color:#fff;box-shadow:inset 0 0 0 3px var(--g)}
/* lymph node question */
#qzB{height:6px;border-radius:9px;background:#2a3a59;overflow:hidden}#qzB i{display:block;height:100%;background:var(--mint);transform-origin:left}#qzB.low i{background:var(--red)}
#qzQ{font-size:calc(16px*var(--u));line-height:1.45}
#qzO,.rv{display:grid;gap:8px}
#qzO button{text-align:left;min-height:52px;border-radius:8px;background:var(--deep);box-shadow:inset 0 0 0 2px var(--line);padding:10px 14px;font-weight:700}#qzO button:active{background:#22304f}#qzO .ok{background:#86c5be;color:var(--on)}#qzO .bad{background:var(--red);color:#1f0a05}
/* cheat sheet and review */
.entry{padding:calc(13px*var(--u)) 0;border-top:1px solid var(--line);display:grid;gap:5px}.entry:first-child{border:0;padding-top:0}
.entry h3{margin:0;font:500 calc(19px*var(--u))/1.2 DD;display:flex;align-items:center}.entry p{font-size:calc(14px*var(--u))}.entry .best{color:#ffe2a6;font-weight:800;font-size:calc(16px*var(--u))}.entry .no{color:#f0a08f}
.lockd{color:var(--soft)}
#veil{position:absolute;inset:0;z-index:40;background:#0a101c;opacity:0;pointer-events:none;transition:opacity .75s ease}#veil.on{opacity:1;pointer-events:auto;transition:opacity .5s ease}#title.gone{pointer-events:none}.ready #title.gone>*{opacity:0;transition:opacity .4s}#hud.in>*:not(#toast):not(#region):not(#stage){animation:hin .8s ease .35s backwards}#hud.in>#tut{animation:tin .6s cubic-bezier(.2,.8,.3,1) .95s backwards!important}@keyframes hin{from{opacity:0}}@keyframes tin{from{opacity:0;transform:translateX(-50%) translateY(-14px)}}#cine{position:absolute;inset:0;z-index:12}
#cine::before,#cine::after{content:"";position:absolute;left:0;right:0;height:9%;background:#0a101c;transition:transform 1s cubic-bezier(.4,0,.2,1)}
#cine::before{top:0;transform:translateY(-100%)}#cine::after{bottom:0;transform:translateY(100%)}#cine.on::before,#cine.on::after{transform:none}
#skipIntro{position:absolute;z-index:2;right:calc(16px + var(--sr));bottom:calc(14px + var(--sb));background:var(--glass)}#cine:not(.on) #skipIntro{display:none}
#tut{left:50%;top:calc(19% + var(--st));transform:translateX(-50%);width:min(92vw,calc(390px*var(--u)));background:#19253df5;border-radius:18px;box-shadow:inset 0 0 0 2px var(--line);display:grid;grid-template-columns:auto 1fr;gap:4px calc(12px*var(--u));padding:calc(12px*var(--u)) calc(14px*var(--u));align-items:center;transition:background .15s}#tut.ok{background:#2f5f63f5}
#tutI{grid-row:1;width:calc(56px*var(--u));text-align:center}#tutI svg{width:100%;display:block;overflow:visible}
#tutT{font:500 calc(20px*var(--u))/1.1 DD;color:var(--sun)}#tutP{font-size:calc(14px*var(--u));color:#cfd8e8;line-height:1.35;margin-top:3px}
#tutD{display:flex;gap:5px;align-items:center}#tutD i{width:6px;height:6px;border-radius:50%;background:#34496b}#tutD .d{background:var(--mint)}#tutD .c{background:var(--paper)}
#skipTut{pointer-events:auto;justify-self:end;color:var(--soft);min-height:44px;padding:0 .4em;font-weight:700;font-size:calc(13.5px*var(--u))}
@media (min-width:760px){body:not(.touch) #paused .card{width:min(100%,780px);grid-template-columns:1fr 1fr;column-gap:30px;align-items:start}body:not(.touch) #paused :is(h2,#pStat){grid-column:1/-1}body:not(.touch) #paused .card>:is(.btn,.grid2){grid-column:1}body:not(.touch) #paused #keys{grid-column:2;grid-row:3/span 3;align-self:center;border:0;padding:0;margin:0}}#keys.kl{display:grid;grid-template-columns:auto 1fr;gap:7px 12px;align-items:center;text-align:left;width:100%}#keys.kl .keys{justify-content:end}
body:not(.touch) [data-k]::after{content:attr(data-k);position:absolute;left:4px;top:4px;font:700 11px/1 BB;color:#0d1526;background:#c9d5e6;border-radius:4px;padding:2px 4px;pointer-events:none}#pause{position:relative}#pause[data-k]::after{left:50%!important;top:100%!important;transform:translate(-50%,4px)}
.keys{display:flex;flex-wrap:wrap;gap:4px;justify-content:center}kbd{font:700 calc(12.5px*var(--u))/1 BB;white-space:nowrap;background:#2a3a59;border-radius:7px;padding:.5em .6em}
@keyframes sw{0%,100%{transform:translateX(-9px)}50%{transform:translateX(9px)}}@keyframes up{0%{transform:translateY(12px)}60%,100%{transform:translateY(-8px)}}@keyframes fl{0%,40%{transform:translateX(12px)}55%,100%{transform:translateX(-14px)}}@keyframes pu{0%{opacity:.9;transform:scale(.4)}100%{opacity:0;transform:scale(1.7)}}
.sw{animation:sw 1.5s ease-in-out infinite}.up{animation:up 1.1s ease-out infinite}.fl{animation:fl 1.1s ease-in infinite}.pulse{fill:none;stroke:var(--mint);stroke-width:3;transform-origin:30px 22px;animation:pu 1.1s ease-out infinite}
@keyframes gl{50%{box-shadow:0 0 0 3px var(--mint)}}#atp.glow,#guns.glow .gun:not(.kit){animation:gl .9s infinite}
@media (min-aspect-ratio:1/1) and (max-height:520px){#tut{top:calc(8px + var(--st))}}
""".replace('DD',D).replace('BB',B)
opt=lambda t,i,s='':f'<label class="opt"><span>{t}{"<small>"+s+"</small>" if s else ""}</span><input type="checkbox" id="{i}"></label>'
def modal(i,body,s='',head=None,close='Close'):
    h=f'<div class="head"><h2>{head}</h2><button class="btn" data-close>{close}</button></div>' if head else ''
    return f'<section class="screen modal{' fit' if i in ('chart','quiz','shop') else ''}" id="{i}" hidden><div class="card{s}">{h}{body}</div></section>\n'
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Gram Slam</title>
<meta name="claude:search" content="A cartoon 3D first-person action game set inside a mouth, throat and lung at microscopic scale. The player wears a yellow decontamination suit, dodges microbes, loads three vials with the right antibiotic for each pathogen, and answers infectious disease questions at lymph nodes to heal. Plays with touch on phones and tablets or with a mouse. A medical education shooter about antibiotic stewardship.">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Pixelify+Sans:wght@400;500;600&display=swap">
<style>{css}</style>
</head>
<body>
<canvas id="c" aria-label="Game view"></canvas>
<section class="screen" id="title">
  <button class="chipb" id="sndL" aria-pressed="true">&#9834; ON</button><button class="chipb" id="menuB"><svg viewBox="0 0 15 12" fill="currentColor"><path d="M0 0h15v2H0zM0 5h15v2H0zM0 10h15v2H0z"/></svg>MENU</button>
  <h1>GRAM SLAM</h1>
  <div class="two"><button class="frame g" id="play" disabled><svg class="syr" viewBox="0 0 22 9" aria-hidden="true"><path fill-rule="evenodd" d="M0 1h1v7H0zM1 4h3v1H1zM4 0h1v9H4zM5 1h10v1H5zM5 7h10v1H5zM15 1h1v7h-1zM8 3h6v3H8zM16 3h2v3h-2zM18 4h4v1h-4z"/></svg><span id="playT">LOADING</span></button><button class="frame k" id="tutHome" disabled>TUTORIAL</button></div>
  <small id="big">Plays best on a tablet or computer</small>
</section>
<div id="hud" hidden>
  <div id="vig"></div><div id="flash"></div><div id="dmg" aria-hidden="true"></div><div id="goal" class="tag"></div><div id="nums" style="inset:0"></div><div id="load"></div><div id="foW" class="bar" hidden role="img" aria-label="Slow time left"><i id="fo"></i></div><div id="cross"></div>
  <div id="tl"><button id="map" aria-label="Open map"><canvas width="224" height="224"></canvas></button>
    <div class="bars" id="vit"><span class="lab">Immunity</span><div class="bar" role="img" aria-label="Immunity"><i id="hp"></i></div><div id="shR" hidden role="img" aria-label="Antibody shield"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.5 21.5 5v7c0 5.5-4 9-9.5 10.5C6.500 21 2.500 17.500 2.500 12V5z" fill="#7fc0f0" stroke="#0d1526" stroke-width="2"/><path d="M12 18.500v-6M12 12.500 8 8M12 12.500 16 8" fill="none" stroke="#0d1526" stroke-width="2.600" stroke-linecap="round"/></svg><div class="bar s"><i id="sh"></i></div></div></div></div>
  <div id="tr"><button id="atp" aria-label="Open the shop"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#f09a00"/><circle cx="12" cy="12" r="8.6" fill="#ffdb3d"/><g fill="#e08600"><circle cx="12" cy="12" r="3"/><circle cx="12" cy="6.4" r="1.4"/><circle cx="16.9" cy="9.2" r="1.4"/><circle cx="16.9" cy="14.8" r="1.4"/><circle cx="12" cy="17.6" r="1.4"/><circle cx="7.1" cy="14.8" r="1.4"/><circle cx="7.1" cy="9.2" r="1.4"/></g></svg><b id="atpN">0</b><small>Ag</small><i>Shop</i></button><button id="pause" data-k="Tab" aria-label="Pause"></button></div>
  <div id="rank"></div>
  <div id="boss" hidden><b class="n">MRSA abscess</b><div class="bar"><i id="bhp"></i></div></div>
  <div id="toast" role="status"></div>
  <div id="tut" hidden><div id="tutI"></div><div><div id="tutT"></div><div id="tutP" role="status"></div></div><div id="tutD"></div><button id="skipTut">Skip tutorial</button></div>
  <div id="touch" hidden><div id="tapL" hidden>Tap</div><div id="stick" hidden><i></i></div><button class="tb" id="bFocus" aria-label="Slow"></button><button class="tb" id="bJump" aria-label="Jump"></button><button class="tb" id="bDash" aria-label="Dash"></button><button class="tb" id="bFire" aria-label="Fire"></button></div>
  <div id="guns"></div><div id="region"></div><div id="stage" aria-live="polite"><span id="stN"></span><b id="stT"></b></div>
</div>
<b id="fly" hidden aria-hidden="true"></b><div id="veil" aria-hidden="true"></div><div id="dream" hidden><div class="blk"></div><canvas id="ecg" aria-hidden="true"></canvas><div class="vg"></div><button class="btn" id="skipDream">Skip</button></div>
<div id="lost" hidden><p>Your phone paused the graphics. Your progress is saved.</p><button class="btn big" id="lostGo">Reload</button></div>
<div id="cine" hidden><button class="btn" id="skipIntro">Skip</button></div>
'''
html+=modal('chart','<div class="head"><h2 id="chT"></h2><button class="btn hint" id="chH">Hint</button></div><div class="mid" id="chB"><div class="half case"><h3 class="s">The case</h3><div class="box"><div class="who"><b id="chP"></b><span class="dim" id="chA"></span></div><p id="chC"></p></div><div id="chX" hidden></div></div><div class="half"><h3 class="s">Fill your vials</h3><div id="chV" class="vials"></div></div></div><div class="foot"><button class="btn big" id="chGo">Load vials</button></div>')
html+=modal('quiz','<div class="head"><h2>Lymph node</h2><b class="n" id="qzN" style="font-size:calc(20px*var(--u))"></b></div><div id="qzB"><i></i></div><div class="mid" id="qzS"><p id="qzQ"></p><div id="qzO"></div></div><p id="qzR" role="status"></p><button class="btn big" id="qzGo" hidden>Continue</button>')
html+=modal('drilled','<h2 id="drT"></h2><p class="dim" id="drP"></p><button class="btn big" id="drPlay">Start playing</button><div class="grid2"><button class="btn" id="drAgain">Again</button><button class="btn" id="drMenu">Main menu</button></div>',' s mid1')
html+='''<div id="fall" hidden aria-live="assertive"><div class="band"><b>SEPTIC SHOCK</b></div></div>
<section class="screen modal" id="mode" hidden><div class="card s"><h2>HOW WILL YOU PLAY?</h2><button class="opt f" id="mFull"><b><svg viewBox="0 0 11 9" style="aspect-ratio:11/9" aria-hidden="true"><path fill-rule="evenodd" d="M1 0h3v1h1v1h1V1h1V0h3v1h1v3h-1v1H9v1H8v1H7v1H6v1H5V8H4V7H3V6H2V5H1V4H0V1h1zM5 3v1H4v1h1v1h1V5h1V4H6V3z"/></svg>FULL CODE</b><span>Get revived whenever you go down. Clear the most, revive the least.</span></button><button class="opt o" id="mOne"><b><svg viewBox="0 0 22 9" style="aspect-ratio:22/9" aria-hidden="true"><path fill-rule="evenodd" d="M0 1h1v7H0zM1 4h3v1H1zM4 0h1v9H4zM5 1h10v1H5zM5 7h10v1H5zM15 1h1v7h-1zM8 3h6v3H8zM16 3h2v3h-2zM18 4h4v1h-4z"/></svg>ONE SHOT</b><span>One down ends the run. Reach as deep as you can.</span></button><button class="btn" data-close>CLOSE</button></div></section>
<section class="screen modal" id="end" hidden><div class="ep"><figure><img id="endPic" alt=""><figcaption id="shHint">Press and hold the card to send it</figcaption></figure><div><h2 id="endT"></h2><p id="endP"></p><p id="endWhy"></p><p id="endBest"></p><div class="shr"><button id="shSend" hidden>Share</button><button id="shSave">Save image</button><button id="shCopy">Copy message</button></div><button id="again">New patient</button><div class="dLinks"><button id="endGuide">Cheat sheet</button><button id="endRev">Review</button><button id="endMenu">Home</button></div></div></div></section>
'''
html+=modal('review','<div id="rvL"></div>',head='Question review')
html+=modal('shop','<div id="items" class="mid"></div>',head='Shop <span id="shopAtp"></span>',close='Done')
html+=modal('guide','<p class="dim" id="chkN"></p><div id="bugs"></div><p class="dim" style="font-size:.88em">A study game, not treatment advice. Real choices depend on susceptibilities and the patient.</p>',head='Cheat sheet')
html+=modal('opts',opt('Aim assist','oAssist')+opt('Auto-fire','oAuto','Shoots when you are on target')+opt('Slower microbes','oSlow')+opt('Walking motion','oBob','Turn off if camera movement bothers you')+opt('Tutorial','oTut','Shown when you start a new game')+opt('Light graphics','oLight','Softer picture. Runs cooler on a laptop')+opt('Sound','oSound')+opt('On-screen buttons','oBtns','Adds fire, dash, jump and slow buttons')+opt('Mouse only','oMouse','Hold right button to run, double-click it to dash, wheel swaps vials')+'<label class="opt"><span>Button size</span><input type="range" id="oSize" min="0.8" max="1.35" step="0.05"></label><label class="opt"><span>Look speed</span><input type="range" id="oSens" min="0.4" max="2" step="0.1"></label>',head='Options',close='Done')
row=lambda i,c,t,s,x='':f'<button class="mrow {c}" id="{i}"{x}><b>{t}</b><small>{s}</small></button>'
html+=modal('menu','<h2 style="text-align:center">Menu</h2>'+row('newg','c4','New game','Start over from the mouth',' hidden')+row('revBtn','c2','Question review','Every question you answered, explained')+row('optBtn','c5','Options','Controls, aim, sound')+row('guideBtn','c3','Cheat sheet','The right drug for every microbe you have met')+'<button class="btn" data-close>Close</button>',' s')
html+=modal('paused','<h2>Paused</h2><p id="pStat"></p><button class="btn big" id="resume">Resume</button><div class="grid2"><button class="btn" id="pVials">Change vials</button><button class="btn" id="pShop">Shop</button><button class="btn" id="pMap">Map</button><button class="btn" id="pGuide">Cheat sheet</button><button class="btn" id="pRev">Review</button><button class="btn" id="pOpt">Options</button></div><button class="btn plain" id="quit">Save and quit</button><p id="keys" class="dim"></p>',' s mid1')
html+=modal('bigmap','<canvas width="640" height="640"></canvas>',head='The lung')
html+='''
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="med.js"></script>
<script src="sim.js"></script>
<script src="art.js"></script>
<script src="city.js"></script>
<script src="card.js"></script><script src="ward.js"></script>
<script src="view.js"></script>
</body>
</html>
'''
open(__import__('sys').argv[1] if len(__import__('sys').argv) > 1 else '/home/claude/game/index.html','w').write(html)
