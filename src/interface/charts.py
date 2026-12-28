import plotly.express as px


def metric_chart(rows: list[dict]):
    if not rows:
        return px.bar(title="Sem dados")
    return px.bar(rows, x="name", y="percentage", color="position", barmode="group")


def stack_chart(values: list[float]):
    if not values:
        return px.histogram(title="Sem dados de stacks")
    return px.histogram(x=values, nbins=20, labels={"x": "Stack efetivo em BB"})
