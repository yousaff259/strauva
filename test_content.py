from strauva_agent.content import generate_content_brief

result = generate_content_brief("Explain 3 common causes of hair fall")
print(result["status"])
print(result.get("brief", result.get("message")))