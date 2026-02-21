#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px
import os


# In[ ]:


# Sample dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [100, 150, 200, 180, 220],
    "Profit": [20, 40, 60, 50, 70]
}

df = pd.DataFrame(data)


# In[ ]:


app = dash.Dash(__name__)
server=app.server


# In[ ]:


app.layout = html.Div([
    html.H2("Online Sales & Profit Information Application"),

    html.Label("Select Month"),
    dcc.Dropdown(
        id="month_dropdown",
        options=[{"label": m, "value": m} for m in df["Month"]],
        value="Jan",
        clearable=False
    ),

    html.Label("Select Sales/Profit Type"),
    dcc.Dropdown(
        id="type_dropdown",
        options=[
            {"label": "Sales", "value": "Sales"},
            {"label": "Profit", "value": "Profit"}
        ],
        value="Sales",
        clearable=False
    ),

    html.H3(id="output_text"),
    dcc.Graph(id="bar_graph")
])


# In[ ]:


@app.callback(
    Output("output_text", "children"),
    Output("bar_graph", "figure"),
    Input("month_dropdown", "value"),
    Input("type_dropdown", "value")
)


# In[ ]:


def fetch_value(selected_month, selected_type):

    # Fetch value for selected month
    value = df[df["Month"] == selected_month][selected_type].values[0]
    
    # Fetch total value
    total_value = df[selected_type].sum()

    # Create message 
    message = (
        f"{selected_type} for {selected_month} is: {value} | "
        f"Total {selected_type}: {total_value}"
    )

    # Create Bar Chart
    fig = px.bar(df, x="Month", y=selected_type,title=f"{selected_type} by Month")

    return message, fig


# In[ ]:


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


# In[ ]:




