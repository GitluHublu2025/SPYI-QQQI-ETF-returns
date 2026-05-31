
import pandas as pd

def build_projection(spyi, qqqi, btci):
    rows=[]
    corpus=0
    for y in range(1,31):
        nav=(spyi+qqqi+btci)*(1.03**y)
        income=nav*0.12
        corpus=corpus*1.11+income
        rows.append([y,nav,income,corpus])
    return pd.DataFrame(rows,columns=["Year","NAV_USD","Income_USD","Corpus_USD"])
