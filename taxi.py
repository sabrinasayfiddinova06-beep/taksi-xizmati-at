# taxi.py - Taksi xizmati AT
TARIF_KM = 2000  # 1 km uchun tarif (so'm)

drivers = []   # haydovchilar: {"ism", "mashina"}
rides = []     # buyurtmalar: {"yolovchi", "haydovchi", "km", "narx"}
ratings = []   # baholar: {"haydovchi", "ball"}


def list_drivers():
    for i, d in enumerate(drivers, 1):
        print(f"{i}. {d['ism']} - {d['mashina']}")


if __name__ == "__main__":
    list_drivers()
