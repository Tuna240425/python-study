with open("info.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        name, weight, height = line.split()

        bmi = int(weight) / (int(height) / 100) ** 2

        if bmi >= 25:
            result = "과체중"
        elif bmi >= 18.5:
            result = "정상체중"
        else:
            result = "저체중"

        print("\n".join([
            "이름: {}",
            "몸무게: {}kg",
            "키: {}cm",
            "BMI: {}",
            "결과: {}",
        ]).format(name, weight, height, round(bmi, 2), result))
        print()
