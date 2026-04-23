from graph import build_graph

app = build_graph()

result = app.invoke({
    "input_file": "tickets.csv"
})

print(result)