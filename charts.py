
import plotly.express as px

def income_chart(df):
    return px.line(df,x="Year",y="Income_USD",title="Income Projection")

def corpus_chart(df):
    return px.line(df,x="Year",y="Corpus_USD",title="Corpus Projection")
