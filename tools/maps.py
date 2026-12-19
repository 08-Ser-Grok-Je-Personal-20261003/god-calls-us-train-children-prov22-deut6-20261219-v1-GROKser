"""示意图：摩押平原与约旦河东岸；所罗门时期耶路撒冷家庭与城门。
非比例。文字只放在色块内，上下留白，缩到手机宽度时不互相叠压。"""
import html
def esc(s): return html.escape(s)
def lines(txt,x,y,lh=16,anchor='middle',cls='svgt',extra=''):
    parts=txt.split('\n')
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}" {extra}>'+''.join(
        f'<tspan x="{x}" dy="{0 if i==0 else lh}">{esc(p)}</tspan>' for i,p in enumerate(parts))+'</text>'
def card(x,y,w,h,title,body,fill,tc='#fff',fs=13,lh=16):
    y0=y+22
    t=f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-size="13" font-weight="800" fill="{tc}">{esc(title)}</text>'
    b=lines(body,x+w/2,y0+14,lh,'middle','',f'font-size="{fs}" font-weight="650" fill="{tc}"')
    return f'<g class="node"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="rgba(0,0,0,.12)"/>{t}{b}</g>'

def _stack(o, x, y, w, items, gap=12):
    for h, title, body, fill in items:
        o.append(card(x, y, w, h, title, body, fill, fs=12.5, lh=16))
        y += h + gap
    return y

def moab():
    """摩押平原、约旦河、迦南。色块纵向排列，避免标注打架。"""
    W,H=360,1480
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="非比例示意图：摩押平原与约旦河东岸，摩西向第二代讲道，西望迦南应许之地，并回望出埃及的救赎路线。">']
    o.append('<rect class="sea" width="360" height="1480" rx="12"/>')
    o.append('<rect x="10" y="10" width="340" height="36" rx="8" fill="#b4532a"/>')
    o.append(lines('摩押平原 · 非比例示意 · 不是疆界',180,33,16,'middle','','font-size="12.5" font-weight="800" fill="#fff"'))
    o.append('<rect x="10" y="56" width="340" height="430" rx="12" fill="var(--glass-strong)" stroke="#c98412" stroke-width="2"/>')
    o.append(lines('东 · 摩押平原（沙色）',180,80,16,'middle','svgt','font-size="14" font-weight="800"'))
    _stack(o,22,96,316,[
        (100,'摩西向第二代讲道','申1:1、5 摩押平原\n出埃及后第四十年\n第一代几乎都已过去','#c98412'),
        (100,'尼波山','摩西远眺应许之地\n申34:1–4\n他自己不能过河','#b4532a'),
        (88,'处境','前面是约旦河\n河那边有丰盛，也有偶像\n最大危险是忘记耶和华','#d06a1f'),
    ])
    o.append(lines('地名位置大致示意，距离不按比例。',180,458,16,'middle','svgm','font-size="11.5"'))
    o.append('<rect x="10" y="500" width="340" height="250" rx="12" fill="var(--glass-strong)" stroke="#2f7d8a" stroke-width="2"/>')
    o.append(lines('中 · 约旦河（南北走向）',180,524,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,544,316,100,'过约旦河','第二代即将过河\n申命记是过河前的讲道\n箭头只表方向','#2f7d8a',fs=12.5,lh=16))
    o.append(card(22,656,316,72,'河是分界','东岸：摩押平原\n西岸：应许之地','#3f7d5a',fs=12.5,lh=16))
    o.append('<rect x="10" y="766" width="340" height="360" rx="12" fill="var(--glass-strong)" stroke="#3f7d5a" stroke-width="2"/>')
    o.append(lines('西 · 迦南地（绿色）',180,790,16,'middle','svgt','font-size="14" font-weight="800"'))
    _stack(o,22,806,316,[
        (88,'耶利哥','过河后首先面对的城\n位置只作示意','#3f7d5a'),
        (88,'耶路撒冷（后）','所罗门时期的京城\n箴言智慧教导的场景','#8a5a2b'),
        (88,'流奶与蜜之地','城邑又大又美\n非他们所建造\n申6:10–11','#2f7d8a'),
    ])
    o.append('<rect x="10" y="1142" width="340" height="310" rx="12" fill="var(--glass-strong)" stroke="#c98412" stroke-width="2"/>')
    o.append(lines('回望出埃及的救赎路线',180,1166,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,1182,316,88,'金色箭头的次序','埃及 → 红海 → 西奈／何烈山\n→ 旷野四十年 → 摩押平原','#c98412',fs=12.5,lh=16))
    o.append(card(22,1282,316,88,'图注','回望出埃及的救赎\n面向应许之地的呼召\n先救赎，后教导','#b4532a',fs=12.5,lh=16))
    o.append(lines('本图不画精确河道，以免冒充测绘图。',180,1400,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('示意图，不按比例。',180,1422,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def jerusalem():
    """所罗门时期耶路撒冷：城门、家庭、圣殿。色块纵向排列。"""
    W,H=360,1320
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="非比例示意图：所罗门时期耶路撒冷的城门、家庭教导与圣殿。人物与建筑为艺术化表现。">']
    o.append('<rect class="sea" width="360" height="1320" rx="12"/>')
    o.append('<rect x="10" y="10" width="340" height="36" rx="8" fill="#3f7d5a"/>')
    o.append(lines('所罗门时期 · 非比例示意',180,33,16,'middle','','font-size="12.5" font-weight="800" fill="#fff"'))
    o.append('<rect x="10" y="56" width="340" height="360" rx="12" fill="var(--glass-strong)" stroke="#8a5a2b" stroke-width="2"/>')
    o.append(lines('城墙与城门',180,80,16,'middle','svgt','font-size="14" font-weight="800"'))
    _stack(o,22,96,316,[
        (100,'城门：智慧的呼喊','箴1:20–21\n城门口是公共教导之处\n参箴22:22；31:23','#8a5a2b'),
        (96,'长者与少年人','城门旁一位长者讲话\n少年人站着听\n人物为艺术化表现','#b4532a'),
        (88,'城墙','围住家庭与圣殿\n不画实测轮廓\n只帮助看见场景','#c98412'),
    ])
    o.append('<rect x="10" y="432" width="340" height="430" rx="12" fill="var(--glass-strong)" stroke="#3f7d5a" stroke-width="2"/>')
    o.append(lines('城内一户人家',180,456,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,476,316,110,'家中：父亲训诲、母亲法则','箴1:8\n门口父亲与孩子坐在一起\n门框上有经文卷的示意','#3f7d5a',fs=12.5,lh=16))
    o.append(card(22,598,316,100,'申6:9 的记号','写在房屋的门框上\n后来发展为门框经文盒\n重点仍是心里的话','#2f7d8a',fs=12.5,lh=16))
    o.append(card(22,710,316,100,'日常四场景','坐在家里 · 行在路上\n躺下 · 起来\n教导浸透全部生活','#b4532a',fs=12.5,lh=16))
    o.append(lines('门框经文是后世应用，原意是家庭以神的话为标志。',180,836,16,'middle','svgm','font-size="11.5"'))
    o.append('<rect x="10" y="878" width="340" height="300" rx="12" fill="var(--glass-strong)" stroke="#c98412" stroke-width="2"/>')
    o.append(lines('远处山上',180,902,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,922,316,110,'圣殿','远处山上圣殿轮廓\n所罗门建殿之后\n智慧与敬拜同属一位神','#c98412',fs=12.5,lh=16))
    o.append(card(22,1044,316,100,'箴言的听众','直接对「我儿」说话\n广义是以色列的少年人\n根基是敬畏耶和华','#8a5a2b',fs=12.5,lh=16))
    o.append(lines('示意图，不按比例；人物与建筑为艺术化表现。',180,1180,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('标签都写在色块内，窄屏也不互相压住。',180,1202,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def mindmap():
    W,H=360,860
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="思维导图：神呼召我们教养孩子跟随他，从背景到两点，再到闭环。">']
    o.append('<rect class="sea" width="360" height="860" rx="12"/>')
    o.append(card(30,12,300,72,'教养孩子跟随他','传福音 · 每日教导','#6b3f1d',fs=13,lh=16))
    rows=[
        (100,'#c98412','背景','申命记：摩押平原\n箴言：所罗门、智慧'),
        (214,'#b4532a','读经','示玛、记在心上\n四场景、儿子发问'),
        (328,'#8a5a2b','证经','chanak 教养\n当行的道、到老'),
        (442,'#c44536','一 · 传福音','先救赎后顺服\n罪人又是圣约儿女'),
        (556,'#3f7d5a','二 · 每日教导','父母先记心\n全生活、教会同行'),
        (670,'#2f7d8a','闭环','基督是道路\n圣灵写在心上'),
    ]
    prev=84
    for y,c,t,b in rows:
        o.append(f'<path d="M180,{prev} L180,{y}" stroke="{c}" stroke-width="3" opacity=".8"/>')
        o.append(card(30,y,300,100,t,b,c,fs=13,lh=17))
        prev=y+100
    o.append(lines('缩小以后，每行字仍留在色块内。',180,832,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def _path(title, steps, color, label):
    W,H=360,48+len(steps)*86
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">']
    o.append(f'<rect class="sea" width="360" height="{H}" rx="12"/>')
    o.append(lines(title,180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    for i,t in enumerate(steps):
        y=44+i*86
        o.append(card(40,y,280,70,f'{i+1}',t,color,fs=13,lh=16))
        if i<len(steps)-1:
            o.append(f'<path d="M180,{y+70} L180,{y+86}" stroke="{color}" stroke-width="2.4"/>')
    o.append('</svg>')
    return ''.join(o)

def path_deut():
    return _path('申6 的教导之路',['听独一的神','尽心爱神','话记在心上','殷勤教训儿女','四场景谈论','孩子发问','讲救赎故事','感恩顺服'],'#b4532a','流程图：申命记6章的教导之路，从听神到讲救赎故事。')
def path_gospel():
    return _path('福音次序',['孩子在罪中出生','听见福音与应许','圣灵重生、生信心','信靠基督','感恩跟随','到老不偏离'],'#3f7d5a','流程图：从罪中出生到信靠基督、感恩跟随。')
def path_trust():
    return _path('父母的交托',['忠心传讲与教导','祷告','圣灵动工','结果交托神','失败中回到赦免'],'#c98412','流程图：父母忠心教导，把结果交托给神。')

def loop_redemptive():
    W,H=360,1120
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="救赎历史闭环：从创造、亚伯拉罕之约、出埃及、申命记，到基督与教会。">']
    o.append('<rect class="sea" width="360" height="1120" rx="12"/>')
    o.append(lines('救赎历史闭环',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    steps=[
        ('创造与堕落','生养众多；从小时怀恶','#c98412'),
        ('亚伯拉罕之约','作你和你后裔的神','#b4532a'),
        ('出埃及','父母讲述救赎','#c44536'),
        ('申命记','示玛与家庭教导','#8a5a2b'),
        ('王国与智慧','教养孩童走当行的道','#3f7d5a'),
        ('基督降世','让小孩子到我这里来','#2f7d8a'),
        ('五旬节与教会','应许给你们和儿女','#d06a1f'),
        ('新天新地','儿女完全认识他','#6b3f1d'),
    ]
    for i,(a,b,c) in enumerate(steps):
        y=44+i*124
        o.append(card(50,y,260,96,a,b,c,fs=13,lh=18))
        if i<len(steps)-1:
            o.append(f'<path d="M180,{y+96} L180,{y+124}" stroke="{c}" stroke-width="2.4" stroke-dasharray="4 3"/>')
    o.append(lines('神把救赎的故事托付给每一代父母。',180,1060,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('直到基督成全，并在他再来时完全实现。',180,1082,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def triad():
    W,H=360,460
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="罪、救赎、感恩：孩子与父母都在罪中，基督拯救，被救赎的人以感恩教养孩子。">']
    o.append('<rect class="sea" width="360" height="460" rx="12"/>')
    o.append(lines('罪 — 救赎 — 感恩',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(24,46,312,100,'① 罪','孩子与父母都在罪中\n愚蒙迷住孩童的心\n教育不能根除罪','#c44536',fs=14,lh=18))
    o.append('<path d="M180,146 L180,166" stroke="#6a5b4c" stroke-width="2.4"/>')
    o.append(card(24,166,312,108,'② 救赎','基督拯救，如出埃及\n圣约应许与洗礼印记\n圣灵藉福音生信心','#b4532a',fs=14,lh=18))
    o.append('<path d="M180,274 L180,294" stroke="#6a5b4c" stroke-width="2.4"/>')
    o.append(card(24,294,312,108,'③ 感恩','出于感恩教养孩子\n每日教导是感恩生活\n失败中回到基督赦免','#3f7d5a',fs=14,lh=18))
    o.append(lines('次序不能颠倒：先救赎，后感恩的顺服。',180,430,16,'middle','svgm','font-size="12"'))
    o.append('</svg>')
    return ''.join(o)

def compare_map():
    W,H=360,640
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="对照图：申命记6章讲怎样教，箴言22:6讲教向哪里。">']
    o.append('<rect class="sea" width="360" height="640" rx="12"/>')
    o.append(lines('两座讲台，一个呼召',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(20,48,320,78,'同一位立约的神','信仰要一代传一代','#6b3f1d',fs=13,lh=16))
    o.append(card(16,146,158,150,'申命记6','怎样教\n听、爱、记、教训\n讲救赎故事','#b4532a',fs=12.5,lh=16))
    o.append(card(186,146,158,150,'箴言22:6','教向哪里\n当行的道\n到老不偏离','#3f7d5a',fs=12.5,lh=16))
    o.append(card(20,314,320,110,'汇合于基督','我就是道路\n父母传递神的话\n信心是圣灵所生','#2f7d8a',fs=13,lh=16))
    o.append(card(20,438,320,110,'到老不偏离','是应许与盼望\n不是机械保证\n结果交在神手里','#c98412',fs=13,lh=16))
    o.append(lines('两栏并排，字都在色块里面。',180,580,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('这是神学对照，不是经文的方程式。',180,602,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def scenes():
    W,H=360,520
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="申命记6:7的四个日常场景：坐在家里、行在路上、躺下、起来。">']
    o.append('<rect class="sea" width="360" height="520" rx="12"/>')
    o.append(lines('四场景＝全部生活',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(24,48,312,88,'坐在家里','饭桌、客厅、家庭敬拜','#b4532a',fs=14,lh=18))
    o.append(card(24,148,312,88,'行在路上','上学路上、车上的谈话','#c98412',fs=14,lh=18))
    o.append(card(24,248,312,88,'躺下','睡前的祷告和圣经故事','#3f7d5a',fs=14,lh=18))
    o.append(card(24,348,312,88,'起来','清晨的开始','#2f7d8a',fs=14,lh=18))
    o.append(lines('教导不限于主日，也不限于十五分钟。',180,468,16,'middle','svgm','font-size="12"'))
    o.append(lines('神的话要自然进入日常。',180,490,16,'middle','svgm','font-size="12"'))
    o.append('</svg>')
    return ''.join(o)

REG={
 'moab':moab,'jerusalem':jerusalem,'mindmap':mindmap,
 'path-deut':path_deut,'path-gospel':path_gospel,'path-trust':path_trust,
 'loop-redemptive':loop_redemptive,'triad':triad,'compare':compare_map,'scenes':scenes,
}
CAP={
 'moab':'示意图，不按比例。东为摩押平原，中为约旦河，西为迦南。左下回望埃及、红海、西奈、旷野四十年到摩押平原。图注：回望出埃及的救赎，面向应许之地的呼召。',
 'jerusalem':'示意图，不按比例；人物与建筑为艺术化表现。城门是智慧的呼喊，家中有父亲训诲与母亲法则，远处山上是圣殿轮廓。',
 'mindmap':'讲章思维导图。色块上下相接，缩小到手机宽度时文字仍留在色块内。',
 'path-deut':'申命记6章的教导之路：听、爱、记、教训、谈论、发问、讲救赎、感恩顺服。',
 'path-gospel':'福音次序：孩子在罪中出生，听见福音，圣灵生信心，信靠基督，感恩跟随。',
 'path-trust':'父母的交托：忠心教导，祷告，圣灵动工，结果交托神。',
 'loop-redemptive':'救赎历史闭环。神在历史中救赎他的子民，并把救赎的故事托付给每一代父母。',
 'triad':'海德堡要理问答的三件事用在本讲：罪、救赎、感恩。',
 'compare':'申命记6章讲怎样教，箴言22:6讲教向哪里。两处的道在基督里汇合。',
 'scenes':'坐在家里、行在路上、躺下、起来，代表全部日常生活。',
}
def render(name):
    name=name.strip(); svg=REG[name]()
    cls='svg-wrap map' if name in ('moab','jerusalem') else 'svg-wrap'
    return f'<figure class="{cls}">{svg}<figcaption class="svg-cap">{esc(CAP[name])}</figcaption></figure>'
