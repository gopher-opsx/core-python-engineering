def make_alarm(limit: int):
    def alarm(reading: int) -> bool:
        return reading >= limit

    return alarm


indoor = make_alarm(60)
outdoor = make_alarm(80)
print("Indoor:", indoor(70))
print("Outdoor:", outdoor(70))
