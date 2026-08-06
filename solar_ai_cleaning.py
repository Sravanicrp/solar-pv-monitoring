import time
import random

# Threshold values
DUST_THRESHOLD = 70
EFFICIENCY_THRESHOLD = 80

def read_dust_sensor():
    return random.randint(0,100)

def read_rain_sensor():
    return random.choice([0,1])   # 1 = Rain

def read_power():
    expected = random.randint(250,320)
    actual = expected - random.randint(0,80)
    return actual, expected

def calculate_efficiency(actual, expected):
    return (actual/expected)*100

def ai_decision(dust, rain, efficiency):

    if rain == 1:
        return "WAIT"

    if dust > DUST_THRESHOLD and efficiency < EFFICIENCY_THRESHOLD:
        return "CLEAN"

    return "NORMAL"

def start_cleaning():

    print("Cleaning Started...")
    print("Motor ON")

    for i in range(10):
        print(f"Cleaning... {i+1} sec")
        time.sleep(1)

    print("Motor OFF")
    print("Cleaning Completed")

while True:

    dust = read_dust_sensor()
    rain = read_rain_sensor()

    actual_power, expected_power = read_power()

    efficiency = calculate_efficiency(actual_power, expected_power)

    decision = ai_decision(dust, rain, efficiency)

    print("---------------------------")
    print("Dust:", dust)
    print("Rain:", rain)
    print("Actual Power:", actual_power)
    print("Expected Power:", expected_power)
    print("Efficiency:", round(efficiency,2),"%")
    print("AI Decision:", decision)

    if decision == "CLEAN":
        start_cleaning()

    elif decision == "WAIT":
        print("Rain detected. Cleaning postponed.")

    else:
        print("Panel condition is normal.")

    time.sleep(5)
