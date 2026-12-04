import pandas as pd
import numpy as np


# ==========================================
# PROJECT SETTINGS
# ==========================================

NUMBER_OF_RECORDS = 1000

RANDOM_SEED = 42

np.random.seed(RANDOM_SEED)


# ==========================================
# TRAFFIC DATASET
# ==========================================

def generate_traffic_data():

    traffic_density = np.random.randint(
        10,
        101,
        NUMBER_OF_RECORDS
    )

    average_speed = np.random.randint(
        10,
        81,
        NUMBER_OF_RECORDS
    )

    accident = np.random.randint(
        0,
        2,
        NUMBER_OF_RECORDS
    )

    road_condition = np.random.randint(
        1,
        4,
        NUMBER_OF_RECORDS
    )

    congestion_level = []

    for i in range(NUMBER_OF_RECORDS):

        density = traffic_density[i]
        speed = average_speed[i]
        accident_value = accident[i]

        if density >= 70 or speed <= 25 or accident_value == 1:
            congestion_level.append(2)

        elif density >= 40 or speed <= 45:
            congestion_level.append(1)

        else:
            congestion_level.append(0)

    traffic_data = pd.DataFrame({
        "traffic_density": traffic_density,
        "average_speed": average_speed,
        "accident": accident,
        "road_condition": road_condition,
        "congestion_level": congestion_level
    })

    traffic_data.to_csv(
        "data/traffic.csv",
        index=False
    )

    print("Traffic dataset created successfully.")


# ==========================================
# WEATHER DATASET
# ==========================================

def generate_weather_data():

    temperature = np.random.randint(
        10,
        46,
        NUMBER_OF_RECORDS
    )

    humidity = np.random.randint(
        30,
        101,
        NUMBER_OF_RECORDS
    )

    rainfall = np.random.randint(
        0,
        101,
        NUMBER_OF_RECORDS
    )

    wind_speed = np.random.randint(
        0,
        61,
        NUMBER_OF_RECORDS
    )

    weather_risk = []

    for i in range(NUMBER_OF_RECORDS):

        rain = rainfall[i]
        humidity_value = humidity[i]
        wind = wind_speed[i]

        if rain >= 70 or humidity_value >= 85 or wind >= 40:
            weather_risk.append(2)

        elif rain >= 30 or humidity_value >= 65 or wind >= 20:
            weather_risk.append(1)

        else:
            weather_risk.append(0)

    weather_data = pd.DataFrame({
        "temperature": temperature,
        "humidity": humidity,
        "rainfall": rainfall,
        "wind_speed": wind_speed,
        "weather_risk": weather_risk
    })

    weather_data.to_csv(
        "data/weather.csv",
        index=False
    )

    print("Weather dataset created successfully.")


# ==========================================
# EMERGENCY DATASET
# ==========================================

def generate_emergency_data():

    accident_severity = np.random.randint(
        1,
        4,
        NUMBER_OF_RECORDS
    )

    people_involved = np.random.randint(
        1,
        11,
        NUMBER_OF_RECORDS
    )

    traffic_level = np.random.randint(
        0,
        3,
        NUMBER_OF_RECORDS
    )

    weather_risk = np.random.randint(
        0,
        3,
        NUMBER_OF_RECORDS
    )

    emergency_priority = []

    for i in range(NUMBER_OF_RECORDS):

        severity = accident_severity[i]
        people = people_involved[i]
        traffic = traffic_level[i]
        weather = weather_risk[i]

        score = (
            severity
            + traffic
            + weather
        )

        if people >= 7:
            score += 2

        elif people >= 4:
            score += 1

        if score >= 6:
            emergency_priority.append(2)

        elif score >= 4:
            emergency_priority.append(1)

        else:
            emergency_priority.append(0)

    emergency_data = pd.DataFrame({
        "accident_severity": accident_severity,
        "people_involved": people_involved,
        "traffic_level": traffic_level,
        "weather_risk": weather_risk,
        "emergency_priority": emergency_priority
    })

    emergency_data.to_csv(
        "data/emergency.csv",
        index=False
    )

    print("Emergency dataset created successfully.")


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("======================================")
    print("Federated Agent System")
    print("Dataset Generation Started")
    print("======================================")

    generate_traffic_data()

    generate_weather_data()

    generate_emergency_data()

    print()
    print("======================================")
    print("All datasets generated successfully.")
    print("======================================")