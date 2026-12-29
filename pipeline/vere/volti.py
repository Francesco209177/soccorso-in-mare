"""Le facce: forme del viso (sullo stesso cranio e collo), miscela di pelli fotografiche, iride, sopracciglia, capelli e barba di partenza."""
from mhdati import due
M='macrodetails/';C_={'u':'caucasian-male-','d':'caucasian-female-'};G_={'u':'universal-male-','d':'universal-female-'}
CORPI={'u':({M+'caucasian-male-young':.8,M+'caucasian-male-old':.2,M+'universal-male-young-averagemuscle-averageweight':.5,M+'universal-male-young-maxmuscle-averageweight':.5},1.74),
 'd':({M+'caucasian-female-young':.85,M+'caucasian-female-old':.15,M+'universal-female-young-averagemuscle-averageweight':.65,M+'universal-female-young-maxmuscle-averageweight':.35},1.65)}
def faccia(se,mac={},uni={},**f):  # mac: eta' e origine; uni: peso e muscoli del viso. Si toglie quello che il corpo ha gia'
    D={k:-w for k,w in CORPI[se][0].items() if 'universal' not in k or uni}
    for k,w in mac.items():n=M+('' if '-male-' in k or '-female-' in k else C_[se])+k;D[n]=D.get(n,0)+w
    for k,w in uni.items():n=M+G_[se]+k;D[n]=D.get(n,0)+w
    for k,w in f.items():
        a,b=k.split('__');b=b.replace('_','-')
        if a in('cheek','ears','eyes'):D.update(due(a+'/'+b,w))
        else:D[a+'/'+b]=w
    return D
V=dict
VOLTI={
 'u1':V(viso=faccia('u',{'young':.62,'old':.38},head__head_square=.30,nose__nose_hump_incr=.22,cheek__cheek_bones_incr=.30,chin__chin_width_incr=.15,chin__chin_cleft_incr=.25,eyes__eye_height2_decr=.12),pelli=[('young_caucasian_male2',.45),('middleage_caucasian_male',.55)],tinta=(.97,.90,.84),iride='brown',sop='eyebrow009',csop=(.085,.060,.045),cap='mossi',ccap='#2b1c13'),
 'u2':V(viso=faccia('u',{'young':.18,'old':.82},{'old-averagemuscle-averageweight':.7,'old-averagemuscle-maxweight':.3},nose__nose_volume_incr=.35,nose__nose_hump_incr=.25,eyes__eye_bag_incr=.35,cheek__cheek_volume_incr=.15,forehead__forehead_temple_decr=.15),pelli=[('old_caucasian_male',.62),('middleage_caucasian_male',.38)],tinta=(.95,.88,.82),iride='grey',sop='eyebrow011',csop=(.34,.32,.30),cap='corti',ccap='#8f8a82'),
 'u3':V(viso=faccia('u',{'african-male-young':.85,'african-male-old':.15},cheek__cheek_bones_incr=.2,head__head_oval=.2),pelli=[('young_african_male',.5),('middleage_african_male',.5)],tinta=(1.18,1.05,.98),iride='brown',sop='eyebrow010',csop=(.03,.022,.018),cap=None,ccap='#120d0a'),
 'u4':V(viso=faccia('u',{'young':1.},{'young-averagemuscle-averageweight':.8,'young-averagemuscle-minweight':.2},head__head_oval=.3,nose__nose_point_up=.35,ears__ear_wing_incr=.30,mouth__mouth_upperlip_volume_decr=.2),pelli=[('toigo_light_skin_male_freckles',.8),('young_caucasian_male',.2)],tinta=(1.,.94,.90),iride='green',sop='eyebrow004',csop=(.36,.17,.075),cap='frangia',ccap='#8a3f17'),
 'u5':V(viso=faccia('u',{'asian-male-young':.9,'asian-male-old':.1},head__head_round=.12,cheek__cheek_bones_incr=.2),pelli=[('young_asian_male',1.)],tinta=(1.,.93,.84),iride='brown',sop='eyebrow008',csop=(.035,.028,.025),cap='lisci',ccap='#14100e'),
 'u6':V(viso=faccia('u',{'young':.05,'old':.95},{'old-averagemuscle-averageweight':.5,'old-averagemuscle-maxweight':.5},head__head_square=.45,nose__nose_volume_incr=.5,nose__nose_hump_incr=.35,nose__nose_point_width_incr=.3,neck__neck_double_incr=.3,eyes__eye_bag_incr=.45,ears__ear_scale_incr=.3),pelli=[('old_asian_male',.55),('old_caucasian_male',.45)],tinta=(.98,.88,.80),iride='blue',sop='eyebrow009',csop=(.44,.43,.41),cap=None,ccap='#b9b5ad'),
 'u7':V(viso=faccia('u',{'young':.62,'child':.38},{'young-averagemuscle-averageweight':.6,'young-averagemuscle-minweight':.4},head__head_oval=.25),pelli=[('young_caucasian_male',.75),('young_asian_male',.25)],tinta=(1.,.93,.87),iride='brownlight',sop='eyebrow005',csop=(.12,.08,.055),cap='spettinati',ccap='#3d2817'),
 'd1':V(viso=faccia('d',{'young':.80,'old':.20},cheek__cheek_bones_incr=.35,nose__nose_point_up=.12,chin__chin_width_incr=.1,mouth__mouth_lowerlip_volume_incr=.15),pelli=[('young_caucasian_female2',.6),('middleage_caucasian_female',.4)],tinta=(.98,.91,.86),iride='brownlight',sop='eyebrow006',csop=(.12,.075,.05),cap='coda',ccap='#4a2c1a'),
 'd2':V(viso=faccia('d',{'african-female-young':.9,'african-female-old':.1},cheek__cheek_bones_incr=.25),pelli=[('young_african_female',.65),('middleage_african_female',.35)],tinta=(1.04,1.04,1.02),iride='brown',sop='eyebrow003',csop=(.03,.02,.017),cap='treccia',ccap='#140e0b'),
 'd3':V(viso=faccia('d',{'young':.52,'old':.48},head__head_square=.15,nose__nose_hump_incr=.12,eyes__eye_bag_incr=.15),pelli=[('middleage_caucasian_female',.75),('young_caucasian_female',.25)],tinta=(.99,.92,.87),iride='bluegreen',sop='eyebrow001',csop=(.36,.25,.15),cap='caschetto',ccap='#a57c48'),
 'd4':V(viso=faccia('d',{'young':.05,'old':.95},{'old-averagemuscle-averageweight':.75,'old-averagemuscle-maxweight':.25},eyes__eye_bag_incr=.3,cheek__cheek_volume_incr=.2),pelli=[('old_caucasian_female',.75),('middleage_caucasian_female',.25)],tinta=(1.,.93,.89),iride='grey',sop='eyebrow002',csop=(.48,.46,.44),cap='cortid',ccap='#c2bdb6'),
 'd5':V(viso=faccia('d',{'asian-female-young':.95,'asian-female-old':.05},head__head_oval=.15),pelli=[('young_asian_female',.8),('middleage_asian_female',.2)],tinta=(1.,.94,.87),iride='brown',sop='eyebrow012',csop=(.04,.03,.026),cap='lunghi',ccap='#17110e')}
