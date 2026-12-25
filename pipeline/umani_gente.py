"""L'equipaggio: otto persone, ognuna con la sua faccia, il suo mestiere e la sua roba addosso (letto da umani.py)."""
SW,TU,SC='clothes/male_casualsuit02/male_casualsuit02','clothes/male_worksuit01/male_worksuit01','clothes/shoes03/shoes03'
ISO={'male_casualsuit02':lambda a,b:not(b[1]<.6 and b[0]<.78),'male_worksuit01':lambda a,b:not(a[0]>.3 and b[0]<.7 and a[1]>.6)}
ISJ={}  # maglione coi calzoni dello stesso completo
_c=lambda **k:dict(dict(neutri=1,tinte={},ciglia='eyebrows/eyebrow009/eyebrow009',capelli='hair/short04/short04',vesti=[SW,TU,SC],isole=ISO,satp=.95,tpel=(1.0,.90,.82),sorriso={'LeftUpperLidOpen':.18,'RightUpperLidOpen':.18}),**k)
_s=lambda k:{'MouthLeftPullUp':k,'MouthRightPullUp':k*1.1,'LeftCheekUp':k,'RightCheekUp':k,'LeftUpperLidOpen':.2,'RightUpperLidOpen':.2}
GENTE.update(
 # Gigin, mozzo di diciotto anni: rosso, lentiggini, cerata e cappello di tela gialla
 moz=_c(alt=1.74,forme={M+'caucasian-male-young':1.0,M+'universal-male-young-averagemuscle-minweight':.55,M+'universal-male-young-averagemuscle-averageweight':.45,'nose/nose-point-up':.45,'nose/nose-scale-horiz-incr':.15,**due('ears/ear-scale-incr',.45),**due('ears/ear-wing-incr',.5),'head/head-oval':.3},
  pelle='young_lightskinned_male_diffuse',iride='green',ciglia='eyebrows/eyebrow011/eyebrow011',csop=(.42,.20,.09),capelli='hair/short02/short02',tcap=(.9,3.6,(1.0,.42,.16)),lentiggini=1,falda=1,dolcevita=1,tpel=(1.04,.93,.86),sorriso=_s(.42)),
 # Cicchin, il cuoco: barba bianca, berrettone, fazzoletto rosso, grembiule
 cuo=_c(alt=1.70,forme={M+'caucasian-male-old':.85,M+'caucasian-male-young':.15,M+'universal-male-old-averagemuscle-maxweight':.62,M+'universal-male-old-averagemuscle-averageweight':.38,'head/head-fat-incr':.55,'head/head-round':.4,'nose/nose-volume-incr':.65,'nose/nose-point-width-incr':.5,**due('cheek/cheek-volume-incr',.55),'neck/neck-double-incr':.45},
  pelle='old_lightskinned_male_diffuse',iride='brown',csop=(.78,.77,.74),tcap=(.04,16.,(.97,.97,.95)),tbarba=(.90,.89,.86),barba=dict(l=.80,n=2500),berretto=dict(alto=.075),fazzoletto=1,vesti=[SW,SC],isole=ISJ,grembiule=1,tpel=(1.03,.88,.80),sorriso=_s(.50)),
 # Catainin, la vedetta: treccia rossa e berretto blu con la visiera
 ved=_c(alt=1.67,forme={M+'caucasian-female-young':1.0,M+'universal-female-young-averagemuscle-averageweight':.75,M+'universal-female-young-averagemuscle-minweight':.25,'nose/nose-point-up':.25,**due('cheek/cheek-bones-incr',.35)},
  pelle='young_lightskinned_female_diffuse2',iride='brownlight',ciglia='eyebrows/eyebrow006/eyebrow006',csop=(.36,.17,.08),capelli='hair/braid01/braid01',tcap=(.9,8.0,(1.0,.36,.12)),visiera=1,dolcevita=1,tpel=(1.0,.90,.83)),
 # Baciccia, il motorista: calvo, baffoni grigi, cuffie da sala macchine
 mot=_c(alt=1.71,forme={M+'caucasian-male-old':.75,M+'caucasian-male-young':.25,M+'universal-male-old-maxmuscle-averageweight':.45,M+'universal-male-old-averagemuscle-maxweight':.35,M+'universal-male-old-averagemuscle-averageweight':.20,'head/head-square':.5,'nose/nose-volume-incr':.45,'nose/nose-hump-incr':.35,'chin/chin-width-incr':.45,'neck/neck-scale-horiz-incr':.45},
  pelle='old_lightskinned_male_diffuse2',iride='grey',csop=(.46,.45,.43),capelli=None,calvo=1,tbarba=(.56,.55,.53),barba=dict(l=1.15,n=560,solo='baffi'),cuffie=1,dolcevita=1,tpel=(.98,.89,.83),sorriso={'LeftBrowDown':.25,'RightBrowDown':.25,'LeftUpperLidOpen':.1,'RightUpperLidOpen':.1}),
 # Steva, la guida: biondo, barba corta, dolcevita nero
 gui=_c(alt=1.82,forme={M+'caucasian-male-young':.80,M+'caucasian-male-old':.20,M+'universal-male-young-maxmuscle-averageweight':.75,M+'universal-male-young-averagemuscle-averageweight':.25,'head/head-square':.35,'chin/chin-width-incr':.25,**due('cheek/cheek-bones-incr',.30)},
  pelle='young_lightskinned_male_diffuse2',iride='bluegreen',csop=(.52,.38,.20),capelli='hair/short02/short02',tcap=(.75,6.2,(1.0,.74,.42)),tbarba=(.72,.55,.33),barba=dict(l=.34,n=1900),dolcevita=1,vesti=[SW,SC],isole=ISJ,tpel=(1.0,.88,.79),sorriso=_s(.12)),
 # Togno, il nostromo: barba nera, berretto rosso, salopette arancio
 nos=_c(alt=1.80,forme={M+'caucasian-male-old':.55,M+'caucasian-male-young':.45,M+'universal-male-young-maxmuscle-maxweight':.45,M+'universal-male-old-maxmuscle-averageweight':.55,'head/head-square':.6,'nose/nose-volume-incr':.55,'nose/nose-hump-incr':.45,'nose/nose-width2-incr':.3,'chin/chin-width-incr':.4,'neck/neck-scale-horiz-incr':.6},
  pelle='old_lightskinned_male_diffuse',iride='brown',csop=(.09,.065,.05),tcap=(.8,1.1,(1.0,.80,.62)),tbarba=(.20,.145,.105),barba=dict(l=1.05,n=2700),berretto=1,dolcevita=1,tpel=(.98,.82,.72),sorriso={'LeftBrowDown':.22,'RightBrowDown':.22,'LeftUpperLidOpen':.1,'RightUpperLidOpen':.1}),
 # Texin, la carpentiera: capelli grigi corti, occhiali tondi, matita all'orecchio
 car=_c(alt=1.66,forme={M+'caucasian-female-old':.45,M+'caucasian-female-young':.55,M+'universal-female-old-averagemuscle-averageweight':.55,M+'universal-female-young-averagemuscle-averageweight':.45,'nose/nose-hump-incr':.25,**due('cheek/cheek-bones-incr',.40)},
  pelle='middleage_lightskinned_female_diffuse',iride='brown',ciglia='eyebrows/eyebrow001/eyebrow001',csop=(.40,.39,.37),capelli='hair/short01/short01',tcap=(.05,24.,(.97,.97,.97)),occhiali=1,matita=1,dolcevita=1,vesti=[SW,SC],isole=ISJ,tpel=(1.0,.89,.81),sorriso=_s(.38)),
 # Manena, la fiociniera: pelle scura di sole, berretto nero, coda, sciarpa verde mare
 fio=_c(alt=1.72,forme={M+'caucasian-female-young':.60,M+'african-female-young':.22,M+'caucasian-female-old':.18,M+'universal-female-young-maxmuscle-averageweight':.65,M+'universal-female-young-averagemuscle-averageweight':.35,**due('cheek/cheek-bones-incr',.55),'chin/chin-width-incr':.15},
  pelle='middleage_lightskinned_female_diffuse2',iride='brown',ciglia='eyebrows/eyebrow002/eyebrow002',csop=(.05,.04,.035),capelli='hair/ponytail01/ponytail01',tcap=(.6,.75,(1.0,.90,.82)),berretto=1,sciarpa=1,tpel=(.80,.60,.47),sorriso={'MouthLeftPullUp':.10,'RightUpperLidOpen':.14,'LeftUpperLidOpen':.14}))
