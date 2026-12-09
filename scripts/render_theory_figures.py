#!/usr/bin/env python3
"""Original scientific figures for AI Sociology.

Requires matplotlib and numpy. No external or empirical datasets are used.
Exports editable SVG, vector PDF and 300-dpi PNG. See theory/figures/README.md.

  python3 scripts/render_theory_figures.py            # English: fig0N-<name>.svg/.pdf/.png
  python3 scripts/render_theory_figures.py --lang zh  # Chinese: fig0N-<name>.zh-CN.png

Chinese mode needs Noto Sans SC (static or variable). Pass --zh-font PATH if it
is not found automatically. A variable font is pinned to Regular and Bold
instances with fontTools (a matplotlib dependency) and cached in the temp dir.
"""
import argparse
import os
import tempfile
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

parser=argparse.ArgumentParser(description='Render the four theory figures.')
parser.add_argument('--lang',choices=['en','zh'],default='en',help='label language (default: en)')
parser.add_argument('--zh-font',help='path to a Noto Sans SC font file for --lang zh')
parser.add_argument('--outdir',help='output directory (default: theory/figures)')
ARGS=parser.parse_args()
LANG=ARGS.lang

OUT=Path(ARGS.outdir) if ARGS.outdir else Path(__file__).resolve().parents[1]/'theory/figures'
OUT.mkdir(parents=True,exist_ok=True)
BLUE='#0072B2'; TEAL='#009E73'; ORANGE='#D55E00'; GOLD='#E69F00'
INK='#22272E'; GRAY='#66717E'; LIGHT='#DDE2E7'; PURPLE='#8875A5'
plt.rcParams.update({'font.family':'sans-serif','font.sans-serif':['Arial','DejaVu Sans'],
 'font.size':7,'axes.titlesize':8,'axes.labelsize':7,'xtick.labelsize':6.5,'ytick.labelsize':6.5,
 'axes.linewidth':0.6,'lines.linewidth':1.3,'text.color':INK,'axes.labelcolor':INK,
 'xtick.color':INK,'ytick.color':INK,'svg.fonttype':'none','pdf.fonttype':42,'savefig.facecolor':'white'})

# Chinese labels. Terms follow theory/*.zh-CN.md captions and theory/figures/README.md;
# the 16 domain names are the headings of theory/02-variable-atlas.zh-CN.md.
ZH={
 'From constraints and institutions to conditional outcomes':'从约束与制度到有条件的结果',
 'Human constraints\nTime · attention · recovery':'人的条件\n时间 · 注意 · 恢复',
 'Technical possibilities\nCapability · cost · deployment':'技术供给\n能力 · 成本 · 部署',
 'Social arrangements\nGoals · rights · institutions':'制度安排\n目标 · 权利 · 规则',
 'Allocation\nSelection · prices · access':'资源分配\n选择 · 价格 · 可及性',
 'Delegation\nAuthority · verification · exit':'委托\n权限 · 核验 · 退出',
 'Adaptation\nLearning · comparison · feedback':'适应\n学习 · 比较 · 反馈',
 'Time and agency':'时间与自主',
 'Work and distribution':'工作与分配',
 'Trust and relationships':'信任与关系',
 'Proposed links; effects depend on context. The diagram is selective, not a complete causal graph.':
  '箭头为待研究的联系，效应取决于具体情境。图中只选取部分联系，不是完整的因果图。',
 'Construct coverage: 16 domains, 8 variables per domain':'变量覆盖：16 个领域，每域 8 个变量',
 'Time & embodiment':'时间与身体','Attention & cognition':'注意与认知',
 'Affect & motivation':'情绪与动机','Desire & status':'欲望与地位',
 'Skills & learning':'技能与学习','AI & deployment':'AI能力与部署',
 'Costs & engineering':'成本与工程','Content & aesthetics':'内容与审美',
 'Truth & trust':'真实与信任','Relationships & networks':'关系与社会网络',
 'Labor & organization':'劳动与组织','Markets & capital':'市场与资本',
 'Platforms & delegation':'平台与委托','Institutions & governance':'制度与治理',
 'Space & ecology':'空间与生态','Meaning & generations':'意义与代际',
 'Research architecture: distinguish definitions, models and evidence':'研究结构：区分定义、模型与证据',
 '16 principles':'16 项原则','128 variables':'128 个变量','64 hypotheses':'64 条假说',
 '8 models':'8 个模型','Empirical inquiry':'经验研究',
 'Conceptual architecture · no empirical effect sizes':'概念结构 · 不含经验效应量',
 'Conditional labor-demand regimes':'劳动需求的条件区间',
 r'Task price ratio, $p_1/p_0$':r'任务价格比 $p_1/p_0$',
 r'Demand elasticity, $\varepsilon$':r'需求弹性 $\varepsilon$',
 'Less labor':'人工减少','More labor':'人工增加',
 'Total labor-hours ratio (logarithmic color scale)':'总人工小时比（色阶为对数刻度）',
 'Same labor saving, different demand':'同样节省人工，需求不同',
 r'Total labor-hours ratio, $L_1/L_0$':r'总人工小时比 $L_1/L_0$',
 'Curve above 4 is clipped':'高于 4 的部分已截去',
 'M05 model calculation · labor per task is halved · fixed demand form · hours are not jobs or wages':
  'M05 模型计算 · 每项任务所需人工减半 · 需求函数形式不变 · 人工小时不等于岗位数量或工资',
 'Stimulation game (M02)':'刺激竞赛博弈（M02）',
 'Producer 2':'生产者 2','Producer 1':'生产者 1',
 'E, E: unique equilibrium':'(E, E)：唯一均衡',
 'R = restraint; E = escalation\nAssumed private utility, not measured welfare':
  'R = 克制；E = 升级\n收益为假设的私人效用，不是实测福利',
 'Changing incentives':'激励改变',
 'Added escalation cost, p':'升级的附加代价 p',
 'Payoff advantage of E over R':'E 相对 R 的收益优势',
 'E dominates':'E 占优','R dominates':'R 占优',
 'Coordination (M03)':'协调（M03）',
 'Open: 4q':'开放：4q','Proprietary: 2':'专有：2',
 'Expected open adoption, q':'对他方采用开放标准的预期 q',
 'Expected private payoff':'私人期望收益',
 'Illustrative games · equilibrium depends on specified payoffs · Nash equilibrium does not imply social optimality':
  '示意博弈 · 均衡取决于设定的收益 · 纳什均衡不等于社会最优',
 'A causal identification problem':'因果识别问题',
 'Baseline loneliness':'既有孤独','AI use':'AI 使用','Later loneliness':'后续孤独',
 'Support and resources':'支持与资源','Target effect':'目标效应',
 'Delegation and governance':'委托与治理',
 'User goals and authorization':'用户目标与授权',
 'Provider / application / model':'服务商 / 应用 / 模型',
 'Actions and consequences':'行动与后果',
 'Audit · appeal · exit':'审核 · 申诉 · 退出',
 'Control requires information, capacity and authority':'控制需要信息、能力和权限',
 'Competing feedback paths under expanded generation':'生成扩张下相互竞争的反馈路径',
 'Cheaper\ngeneration':'生成\n成本下降','More tasks\nand content':'任务与\n内容增多',
 'Verification\ncapacity':'核验\n能力','Unverified\nexposure':'未核验\n信息暴露',
 'Trust and\nusable outcomes':'信任与\n可用结果',
 'May support':'可能增强','May undermine':'可能削弱',
 'Trust can alter subsequent adoption; all directions require testing.':'信任可能改变后续采用；各方向均待检验。',
 'Conceptual causal hypotheses · solid: proposed link · dashed: governance or feedback · no estimated causal effects':
  '概念性因果假说 · 实线：假定联系 · 虚线：治理或反馈 · 未估计因果效应',
}
def t(s):
 """Return the label in the selected language (English strings are the keys)."""
 return ZH[s] if LANG=='zh' else s

ZH_FAMILY='Noto Sans SC (AI Sociology)'
def _zh_source():
 if ARGS.zh_font:return Path(ARGS.zh_font)
 cands=[Path(r'C:\Windows\Fonts\NotoSansSC-VF.ttf'),
  Path(os.environ.get('LOCALAPPDATA',''))/'Microsoft/Windows/Fonts/NotoSansSC-VF.ttf']
 cands+=[Path(f) for f in font_manager.findSystemFonts()
  if Path(f).name.replace('-','').lower().startswith(('notosanssc','notosanscjksc','notosanscjk-'))]
 for c in cands:
  if c.is_file():return c
 raise SystemExit('Noto Sans SC not found; pass --zh-font PATH')
def setup_zh_font():
 """Register Noto Sans SC Regular/Bold; pin a variable font to static instances."""
 from fontTools.ttLib import TTFont
 src=_zh_source()
 if src.suffix.lower()=='.ttc' or 'fvar' not in TTFont(src,lazy=True):
  font_manager.fontManager.addfont(str(src))
  family=font_manager.FontProperties(fname=str(src)).get_name()
 else:
  from fontTools.varLib import instancer
  cache=Path(tempfile.gettempdir())/'ai-sociology-fonts'
  cache.mkdir(exist_ok=True)
  for weight,style in [(400,'Regular'),(700,'Bold')]:
   path=cache/f'{src.stem}-{weight}.ttf'
   if not path.exists() or path.stat().st_mtime<src.stat().st_mtime:
    font=instancer.instantiateVariableFont(TTFont(src),{'wght':weight})
    names=font['name']
    for nid in (16,17,21,22):names.removeNames(nameID=nid)
    for nid,value in [(1,ZH_FAMILY),(2,style),(4,f'{ZH_FAMILY} {style}'),
                      (6,f'NotoSansSC-AISociology-{style}')]:names.setName(value,nid,3,1,0x409)
    font['OS/2'].usWeightClass=weight
    font['OS/2'].fsSelection=(font['OS/2'].fsSelection&~0b1100001)|(0b100000 if weight==700 else 0b1000000)
    font['head'].macStyle=1 if weight==700 else 0
    font.save(path)
   font_manager.fontManager.addfont(str(path))
  family=ZH_FAMILY
 plt.rcParams.update({'font.sans-serif':[family,'DejaVu Sans'],'axes.unicode_minus':True})
if LANG=='zh':setup_zh_font()

def canvas(fig,rect):
 ax=fig.add_axes(rect);ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off');return ax
def label(ax,letter,title):
 ax.text(0,1.035,letter,transform=ax.transAxes,fontsize=9,fontweight='bold',va='bottom')
 ax.text(.055,1.035,t(title),transform=ax.transAxes,fontsize=8,fontweight='bold',va='bottom')
def box(ax,x,y,w,h,text,color=BLUE,fs=7,fill=True):
 p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.008,rounding_size=0.015',
    linewidth=.65,edgecolor=color,facecolor=color+'12' if fill else 'white',zorder=3)
 p.set_clip_on(False)
 ax.add_patch(p);ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,zorder=4,linespacing=1.3)
def arrow(ax,start,end,color=GRAY,style='-',rad=0,lw=.8):
 ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=7,linewidth=lw,
   color=color,linestyle=style,connectionstyle=f'arc3,rad={rad}',zorder=2,clip_on=False))
def tidy(ax):
 ax.spines[['top','right']].set_visible(False);ax.tick_params(width=.6,length=3)
def save(fig,stem):
 if LANG=='zh':
  fig.savefig(OUT/f'{stem}.zh-CN.png',dpi=300);plt.close(fig);return
 for ext in ['svg','pdf','png']:fig.savefig(OUT/f'{stem}.{ext}',dpi=300)
 svg=OUT/f'{stem}.svg'
 svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
 plt.close(fig)

# Figure 1: logical architecture and a complete domain map.
fig=plt.figure(figsize=(7.2,6.15))
a=canvas(fig,[.045,.585,.91,.35]);label(a,'a','From constraints and institutions to conditional outcomes')
xs=[.01,.36,.71]; w=.28
for x,text,color in zip(xs,['Human constraints\nTime · attention · recovery','Technical possibilities\nCapability · cost · deployment','Social arrangements\nGoals · rights · institutions'],[BLUE,TEAL,ORANGE]):
 box(a,x,.74,w,.22,t(text),color)
for x,text in zip(xs,['Allocation\nSelection · prices · access','Delegation\nAuthority · verification · exit','Adaptation\nLearning · comparison · feedback']):
 box(a,x,.39,w,.19,t(text),GRAY)
for x,text in zip(xs,['Time and agency','Work and distribution','Trust and relationships']):
 box(a,x,.05,w,.16,t(text),GRAY,fill=False)
for x in xs:
 arrow(a,(x+w/2,.73),(x+w/2,.59));arrow(a,(x+w/2,.38),(x+w/2,.22))
arrow(a,(.30,.48),(.345,.48));arrow(a,(.65,.48),(.695,.48))
fig.text(.045,.545,t('Proposed links; effects depend on context. The diagram is selective, not a complete causal graph.'),fontsize=6.3,color=GRAY)
b=canvas(fig,[.045,.205,.91,.295]);label(b,'b','Construct coverage: 16 domains, 8 variables per domain')
domains=['Time & embodiment','Attention & cognition','Affect & motivation','Desire & status',
 'Skills & learning','AI & deployment','Costs & engineering','Content & aesthetics',
 'Truth & trust','Relationships & networks','Labor & organization','Markets & capital',
 'Platforms & delegation','Institutions & governance','Space & ecology','Meaning & generations']
for i,name in enumerate(domains):
 row,col=divmod(i,4);x=col*.255;y=.755-row*.25
 color=[BLUE,TEAL,PURPLE,ORANGE][row]
 box(b,x,y,.235,.19,f'{i+1:02d}  {t(name)}\nV{i*8+1:03d}–V{i*8+8:03d}',color,fs=6.3)
c=canvas(fig,[.045,.045,.91,.10]);label(c,'c','Research architecture: distinguish definitions, models and evidence')
for i,(text,color) in enumerate([('16 principles',BLUE),('128 variables',TEAL),('64 hypotheses',PURPLE),('8 models',ORANGE),('Empirical inquiry',GRAY)]):
 x=i*.205;box(c,x,.14,.175,.5,t(text),color,fs=6.8)
 if i<4:arrow(c,(x+.18,.39),(x+.20,.39))
fig.text(.045,.014,t('Conceptual architecture · no empirical effect sizes'),fontsize=6,color=GRAY)
save(fig,'fig01-framework')

# Figure 2: phase boundary and response curves from exactly the M05 equation.
fig=plt.figure(figsize=(7.2,3.9))
ax=fig.add_axes([.09,.30,.37,.59]);label(ax,'a','Conditional labor-demand regimes')
p=np.linspace(.2,1,250);eps=np.linspace(0,2.5,250);P,E=np.meshgrid(p,eps)
ratio=.5*P**(-E)
cmap=LinearSegmentedColormap.from_list('balanced',[BLUE,'#F7F7F4',ORANGE])
im=ax.pcolormesh(P,E,np.log2(ratio),cmap=cmap,norm=TwoSlopeNorm(vmin=-1,vcenter=0,vmax=3),shading='auto',rasterized=True)
ax.contour(P,E,ratio,levels=[1],colors=INK,linewidths=.85)
ax.set(xlabel=t(r'Task price ratio, $p_1/p_0$'),ylabel=t(r'Demand elasticity, $\varepsilon$'),xlim=(.2,1),ylim=(0,2.5))
ax.text(.78,.35,t('Less labor'),ha='center',fontsize=6.5)
ax.text(.31,2.12,t('More labor'),ha='center',fontsize=6.5)
ax.text(.52,1.28,r'$L_1/L_0=1$',rotation=44,fontsize=6.5,bbox=dict(facecolor='white',edgecolor='none',alpha=.8,pad=1))
tidy(ax)
cax=fig.add_axes([.09,.14,.37,.032]);cb=fig.colorbar(im,cax=cax,orientation='horizontal',ticks=[-1,0,1,2,3]);cb.ax.set_xticklabels(['0.5','1','2','4','8']);cb.set_label(t('Total labor-hours ratio (logarithmic color scale)'),fontsize=6)
bx=fig.add_axes([.615,.30,.34,.59]);label(bx,'b','Same labor saving, different demand')
for elastic,col,ls in [(0.5,BLUE,'-'),(1,GRAY,'--'),(2,ORANGE,'-.')]:
 bx.plot(p,.5*p**(-elastic),color=col,ls=ls,label=fr'$\varepsilon={elastic:g}$')
 bx.plot([.5],[.5*.5**(-elastic)],'o',color=col,ms=3)
bx.axhline(1,color=GRAY,lw=.65,ls=':');bx.axvline(.5,color=LIGHT,lw=.7)
bx.set(xlabel=t(r'Task price ratio, $p_1/p_0$'),ylabel=t(r'Total labor-hours ratio, $L_1/L_0$'),xlim=(.2,1),ylim=(0,4))
bx.legend(frameon=False,fontsize=6.5,loc='upper right',handlelength=2.7);tidy(bx)
bx.text(.99,.02,t('Curve above 4 is clipped'),transform=bx.transAxes,ha='right',fontsize=6,color=GRAY)
fig.text(.615,.145,r'$L_1/L_0=0.5\,(p_1/p_0)^{-\varepsilon}$',fontsize=9)
fig.text(.045,.02,t('M05 model calculation · labor per task is halved · fixed demand form · hours are not jobs or wages'),fontsize=6,color=GRAY)
save(fig,'fig02-conditional-labor')

# Figure 3: explicit payoff structure and two different equilibrium mechanisms.
fig=plt.figure(figsize=(7.2,3.2))
a=canvas(fig,[.045,.22,.285,.64]);label(a,'a','Stimulation game (M02)')
a.text(.6,.89,t('Producer 2'),ha='center',fontsize=7)
a.text(.03,.45,t('Producer 1'),ha='center',va='center',rotation=90,fontsize=7)
for j,s in enumerate(['R','E']):a.text(.40+j*.32,.77,s,ha='center',fontsize=7)
for i,s in enumerate(['R','E']):a.text(.16,.60-i*.29,s,ha='center',va='center',fontsize=7)
for i,row in enumerate([[(3,3),(1,4)],[(4,1),(2,2)]]):
 for j,val in enumerate(row):
  x=.24+j*.32;y=.455-i*.29
  a.add_patch(Rectangle((x,y),.32,.29,facecolor=ORANGE+'20' if i==j==1 else '#F4F6F8',edgecolor='white',lw=2))
  a.text(x+.16,y+.145,str(val),ha='center',va='center',fontsize=8)
a.text(.57,.04,t('E, E: unique equilibrium'),ha='center',fontsize=6.5)
a.text(.03,-.05,t('R = restraint; E = escalation\nAssumed private utility, not measured welfare'),fontsize=6,color=GRAY)
b=fig.add_axes([.40,.27,.24,.57]);label(b,'b','Changing incentives')
p=np.linspace(0,2,100);b.plot(p,1-p,color=ORANGE)
b.axhline(0,color=GRAY,lw=.6);b.axvline(1,color=GRAY,lw=.6,ls=':')
b.set(xlabel=t('Added escalation cost, p'),ylabel=t('Payoff advantage of E over R'),xlim=(0,2),ylim=(-1.2,1.2),xticks=[0,1,2],yticks=[-1,0,1])
b.text(.42,.80,t('E dominates'),fontsize=6.3);b.text(1.13,-.77,t('R dominates'),fontsize=6.3);tidy(b)
c=fig.add_axes([.735,.27,.235,.57]);label(c,'c','Coordination (M03)')
q=np.linspace(0,1,100);c.plot(q,4*q,color=BLUE,label=t('Open: 4q'));c.plot(q,0*q+2,color=GRAY,ls='--',label=t('Proprietary: 2'))
c.axvline(.5,color=LIGHT,lw=.7);c.plot([.5],[2],'o',color=INK,ms=3)
c.set(xlabel=t('Expected open adoption, q'),ylabel=t('Expected private payoff'),xlim=(0,1),ylim=(0,4.2),xticks=[0,.5,1],yticks=[0,2,4]);tidy(c)
c.legend(frameon=False,fontsize=5.9,loc='upper left',handlelength=1.8)
fig.text(.045,.035,t('Illustrative games · equilibrium depends on specified payoffs · Nash equilibrium does not imply social optimality'),fontsize=6,color=GRAY)
save(fig,'fig03-games')

# Figure 4: identification and governance. Solid/dashed arrows have distinct roles.
fig=plt.figure(figsize=(7.2,4.75))
a=canvas(fig,[.045,.53,.43,.37]);label(a,'a','A causal identification problem')
box(a,.25,.77,.48,.18,t('Baseline loneliness'),BLUE)
box(a,.02,.34,.35,.18,t('AI use'),TEAL)
box(a,.61,.34,.36,.18,t('Later loneliness'),ORANGE)
box(a,.25,.0,.48,.18,t('Support and resources'),PURPLE)
arrow(a,(.39,.76),(.2,.53));arrow(a,(.63,.76),(.78,.53))
arrow(a,(.39,.19),(.2,.33));arrow(a,(.63,.19),(.78,.33))
arrow(a,(.38,.43),(.60,.43),color=INK,lw=1.1)
a.text(.49,.56,t('Target effect'),ha='center',fontsize=6.3)
b=canvas(fig,[.545,.53,.41,.37]);label(b,'b','Delegation and governance')
for y,text,color in [(.77,'User goals and authorization',BLUE),(.43,'Provider / application / model',TEAL),(.09,'Actions and consequences',ORANGE)]:
 box(b,.05,y,.68,.18,t(text),color,fs=6.7)
arrow(b,(.36,.76),(.36,.62));arrow(b,(.36,.42),(.36,.28))
arrow(b,(.75,.18),(.75,.86),style='--',rad=.45,color=PURPLE)
b.text(.92,.51,t('Audit · appeal · exit'),rotation=90,ha='center',va='center',fontsize=6.5)
b.text(.40,-.02,t('Control requires information, capacity and authority'),ha='center',fontsize=6.2,color=GRAY)
c=canvas(fig,[.045,.11,.91,.29]);label(c,'c','Competing feedback paths under expanded generation')
box(c,.0,.35,.19,.30,t('Cheaper\ngeneration'),TEAL)
box(c,.265,.35,.19,.30,t('More tasks\nand content'),GRAY)
box(c,.535,.66,.19,.27,t('Verification\ncapacity'),BLUE)
box(c,.535,.04,.19,.27,t('Unverified\nexposure'),ORANGE)
box(c,.80,.35,.19,.30,t('Trust and\nusable outcomes'),PURPLE)
arrow(c,(.20,.50),(.255,.50));arrow(c,(.465,.54),(.525,.78));arrow(c,(.465,.45),(.525,.19))
arrow(c,(.735,.78),(.79,.59));arrow(c,(.735,.18),(.79,.42))
c.text(.845,.86,t('May support'),fontsize=6,ha='center');c.text(.86,.04,t('May undermine'),fontsize=6,ha='center')
c.plot([.9,.9,.12,.12],[.33,-.09,-.09,.15],color=PURPLE,ls='--',lw=.8,clip_on=False,zorder=2)
arrow(c,(.12,.15),(.12,.32),style='--',color=PURPLE)
fig.text(.045,.061,t('Trust can alter subsequent adoption; all directions require testing.'),fontsize=6.2,color=GRAY)
fig.text(.045,.015,t('Conceptual causal hypotheses · solid: proposed link · dashed: governance or feedback · no estimated causal effects'),fontsize=6,color=GRAY)
save(fig,'fig04-causality-governance')
print('Rendered 4 Chinese figures as PNG (*.zh-CN.png)' if LANG=='zh' else 'Rendered 4 original figures in SVG, PDF and PNG')
