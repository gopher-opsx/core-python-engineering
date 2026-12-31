text = "caf\u00e9"
payload = text.encode("utf-8")
print("Characters:", len(text))
print("Bytes:", len(payload))
print("Round trip:", payload.decode("utf-8") == text)
