from agilis_ads import Agilis

client = Agilis()  # reads AGILIS_API_KEY

result = client.offers.analytics(45, {"interval": "7d"})
print(result["status"])
