import csv
import time
import argparse
import numpy as np
import time
import board

# for I2C use:
from adafruit_as726x import AS726x_I2C

parser = argparse.ArgumentParser("simple_example")
parser.add_argument("module", help="name of the module to import (Sensor)", type=str)
parser.add_argument("filename", help="Filename for the csv.", type=str)
args = parser.parse_args()

sen_module = __import__(args.module)

#var_input = np.linspace(0,90, num=19)
#var_input = np.linspace(400,730, num=31)
var_input = np.linspace(6,0, num=13)
print(var_input)
sensor = sen_module.Sensor()
result = sensor.measure()


m_results = np.zeros((len(result), len(var_input), len(sensor.INT_TIMES)))
time.sleep(1.0)
for i,v in enumerate(var_input):
    print("### Variable input = " + str(v))
    wait = input("Start next measurement")
    for r,int_t in enumerate(sensor.INT_TIMES):
        sensor.set_int_time(int_t)
        result = sensor.measure()
        time.sleep(1.2)

        for x,re in enumerate(result):
            m_results[x][i][r] = re[1]


for i,int_ in enumerate(sensor.INT_TIMES):
    print(m_results[0,:,i])
np.save("./measurements/"+args.module+"_"+args.filename+".npy",m_results)
