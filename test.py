from workflows.graph import graph_app

response = graph_app.invoke({

    "user_question":
        "Why was this security incident flagged?"
})

print("\n")
print(response["final_report"])