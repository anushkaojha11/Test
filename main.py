from dash import Dash, html, Input, Output, dcc
import dash_bootstrap_components as dbc
from dash.exceptions import PreventUpdate

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = html.Div([
    dcc.Input(id='input-value', type='number', value=0),
    html.Button('Submit a Number', id='input-button', n_clicks=0),
    html.Div(id='output-div')
])

@app.callback(
    Output('output-div', 'children'),
    Input('input-button', 'n-clicks'),
    Input('input-value', 'value')
)
def update_output(n_clicks, value):
    if n_clicks > 0:
        if value is None:
            raise PreventUpdate
        return f'You have entered: {value}'
    return 'Please input a value and submit.'

if __name__ == '__main__':
    app.run(debug=True)
    