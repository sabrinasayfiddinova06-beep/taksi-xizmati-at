# taxi.py - Taksi xizmati AT
TARIF_KM = 2000  # 1 km uchun tarif (so'm)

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


if __name__ == "__main__":
    add_driver("Aziz Karimov", "01 A 123 BC")
    add_driver("Bobur Aliyev", "01 B 456 DE")
    list_drivers()
