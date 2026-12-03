
def tidy_name(name):
    return name.strip().title()
def to_usd(ringgit, rate=4.20):
    return round(ringgit/ rate, 2)
if __name__ == "__main__":
    print("TEST:", to_usd(100))


