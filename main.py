def convert_temperature(value, scale):
    scale = scale.upper()
    if scale == "C":
        f = (value * 9 / 5) + 32
        k = value + 273.15
        print(f"{value}°C = {f:.2f}°F және {k:.2f} K")
    elif scale == "F":
        c = (value - 32) * 5 / 9
        k = c + 273.15
        print(f"{value}°F = {c:.2f}°C және {k:.2f} K")
    elif scale == "K":
        c = value - 273.15
        f = (c * 9 / 5) + 32
        print(f"{value} K = {c:.2f}°C және {f:.2f}°F")
    else:
        print("Өлшем бірлігін C, F немесе K деп енгізіңіз.")


print("--- Температура конвертері ---")
try:
    temp = float(input("Температура мәнін енгізіңіз (мысалы, 25): "))
    unit = input("Өлшем бірлігін таңдаңыз (C / F / K): ")
    convert_temperature(temp, unit)
except ValueError:
    print("Сан түрінде дұрыс мән енгізіңіз!")