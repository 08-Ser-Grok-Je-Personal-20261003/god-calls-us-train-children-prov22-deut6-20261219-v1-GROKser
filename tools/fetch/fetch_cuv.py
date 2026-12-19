import json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
# 本讲用到的和合本章节（书卷号:章）。生成后把 cuv.json 放到仓库的 _src/cuv/。
chs={1:[1,3,8,14,17,18],2:[12,13,20],4:[7],5:[1,4,5,6,8,9,11,20,31,32,34],6:[24],7:[2],9:[1,2,3,8],11:[4,8],14:[7],19:[8,23,25,29,78,127],20:[1,3,4,13,19,22,23,29,31],23:[54],24:[31],39:[2],40:[19,21,23,28],41:[10,12],42:[2,15,18],43:[14],44:[2],45:[3,6,8,9,10],46:[3,5],49:[6],51:[2,3],55:[1,3],58:[12]}
jobs=[(b,c) for b,l in chs.items() if int(b)==b for c in l]
def get(bc):
    b,c=bc
    for _ in range(3):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.getbible.net/v2/cus/{b}/{c}.json',headers={'User-Agent':'Mozilla/5.0 (verify; static-site-check)'}),timeout=30)); return (b,c,d)
        except Exception as e: time.sleep(1)
    print('FAIL',bc); return None
out={}
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(get,jobs):
        if r: out[f'{r[0]}:{r[1]}']={'book':r[2]['book_name'],'verses':{str(v['verse']):v['text'].replace('\u3000','').strip() for v in r[2]['verses']}}
json.dump(out,open('cuv.json','w'),ensure_ascii=False)
print(len(out))
