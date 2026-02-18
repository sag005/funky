# charts.py

import pandas as pd
import altair as alt


def get_chart_data(metric_id):
    """Get stub chart data for a metric"""
    dates = pd.date_range(start='2024-10-31', end='2024-11-29', freq='D')

    chart_data = {
        'factual_accuracy': {
            'dates': dates,
            'values': [75 + i * 0.3 + (i % 3) * 2 for i in range(len(dates))]
        },
        'source_attribution': {
            'dates': dates,
            'values': [78 + i * 0.1 - (i % 4) * 1.5 for i in range(len(dates))]
        },
        'query_match': {
            'dates': dates,
            'values': [85 + i * 0.2 + (i % 5) * 1.5 for i in range(len(dates))]
        }
    }
    return chart_data.get(metric_id, None)


def create_metric_chart(metric_id, width=500, height=200):
    """Create an Altair chart for a metric"""
    data = get_chart_data(metric_id)

    if data is None:
        return None

    df = pd.DataFrame({
        'date': data['dates'],
        'score': data['values']
    })

    chart = alt.Chart(df).mark_line(
        color='#10b981',
        size=2
    ).encode(
        x=alt.X('date:T', title=''),
        y=alt.Y('score:Q', scale=alt.Scale(domain=[0, 100]), title=''),
        tooltip=['date:T', 'score:Q']
    ).properties(
        width=width,
        height=height
    ).configure_axis(
        labelFontSize=10,
        titleFontSize=11
    ).configure_view(
        strokeOpacity=0
    )

    return chart