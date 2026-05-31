
from io import BytesIO
import pandas as pd

def make_excel(df):
    buf=BytesIO()
    with pd.ExcelWriter(buf,engine="openpyxl") as writer:
        df.to_excel(writer,index=False)
    return buf.getvalue()
