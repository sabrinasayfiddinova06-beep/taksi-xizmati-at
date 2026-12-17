# taxi.py - Taksi xizmati AT
TARIF_KM = 2500      # 1 km uchun asosiy (kunduzgi) tarif, so'm
TARIF_KECHKI = 3000  # kechki tarif, so'm/km

drivers = []   # haydovchilar: {"ism", "mashina"}
rides = []     # buyurtmalar: {"yolovchi", "haydovchi", "km", "narx"}
ratings = []   # baholar: {"haydovchi", "ball"}


def list_drivers():
    for i, d in enumerate(drivers, 1):
        print(f"{i}. {d['ism']} - {d['mashina']}")


def add_driver(ism, mashina):
    if not ism or not mashina:
        raise ValueError("Ism va mashina raqami bo'sh bo'lmasligi kerak")
    drivers.append({"ism": ism, "mashina": mashina})
    print(f"Haydovchi ro'yxatga olindi: {ism}")


def order_ride(yolovchi, haydovchi, km, kechki=False):
    if km <= 0:
        raise ValueError("Masofa musbat bo'lishi kerak")
    narx = km * (TARIF_KECHKI if kechki else TARIF_KM)
    rides.append({"yolovchi": yolovchi, "haydovchi": haydovchi, "km": km, "narx": narx})
    print(f"Buyurtma: {yolovchi} -> {haydovchi}, {km} km, {narx:,.0f} so'm")
    return narx


def total_income():
    return sum(r["narx"] for r in rides)


def add_rating(haydovchi, ball):
    if not 1 <= ball <= 5:
        raise ValueError("Ball 1 dan 5 gacha bo'lishi kerak")
    if haydovchi not in [d["ism"] for d in drivers]:
        raise ValueError("Bunday haydovchi ro'yxatda yo'q")
    ratings.append({"haydovchi": haydovchi, "ball": ball})
    print(f"Baho: {haydovchi} - {ball}")


def average_rating(haydovchi):
    b = [r["ball"] for r in ratings if r["haydovchi"] == haydovchi]
    return sum(b) / len(b) if b else 0


if __name__ == "__main__":
    add_driver("Aziz Karimov", "01 A 123 BC")
    add_driver("Bobur Aliyev", "01 B 456 DE")
    list_drivers()
    order_ride("Dilnoza", "Aziz Karimov", 12.5)
    order_ride("Sardor", "Bobur Aliyev", 7)
    print(f"Jami tushum: {total_income():,.0f} so'm")
    add_rating("Aziz Karimov", 5)
    add_rating("Aziz Karimov", 4)
    print(f"O'rtacha reyting: {average_rating('Aziz Karimov'):.1f}")
