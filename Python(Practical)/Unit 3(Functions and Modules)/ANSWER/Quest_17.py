# 17. Design a simple package named mypackage with two modules: calculator.py and converter.py. Show suitable import statements. Also write the terminal command to install a third-party package such as requests.

from mypackage import calculator
from mypackage import converter

print("Addition:", calculator.add(10, 5))

print("Multiplication:", calculator.multiply(4, 5))

print("Kilometers to Meter:", converter.km_to_m(2))

print("Meter to Kilometer:", converter.meter_to_km(500))

# Terminal Command - pip install requests
# To Use In Python - import requests