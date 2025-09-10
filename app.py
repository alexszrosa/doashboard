# Run this app with `python app.py` and
# visit http://127.0.0.1:8050/ in your web browser.
from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

app = Dash(__name__)

# assume you have a "long-form" data frame
# see https://plotly.com/python/px-arguments/ for more options
df = pd.read_excel("vendaBKP.xlsx")
#print(df1)
fig01 = px.bar(df, x="PRO_DESC", y="SUM_QTD", color="VEN_NOME", barmode="group")

app.layout = html.Div(children=[
    html.H1(children='Faturamento do Mês'),

    html.Div(children='''
        Os 5 produtos mais vendidos no mês.
    '''),

    dcc.Graph(
        id='example-graph',
        figure=fig01
    )
])

if __name__ == '__main__':
    app.run(debug=True)
