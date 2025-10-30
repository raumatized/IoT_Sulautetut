from utime import sleep
from machine import ADC, Pin, I2C
from pico_i2c_lcd import I2cLcd

sleep(0.1)

ldr = ADC(27)
brightness = ""

i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
I2C_ADDR = i2c.scan()[0]

lcd = I2cLcd(i2c, I2C_ADDR, 2, 16)

while True:
    ldr_value = ldr.read_u16()

    if ldr_value < 60000: 
        brightness = "Very bright"
    
    elif ldr_value < 20000: 
        brightness = "Bright"

    elif ldr_value < 5000: 
        brightness = "Light"

    elif ldr_value < 1000:
        brightness = "Dark"

    else:

        brightness = "Very dark"


    lcd.putstr(brightness)
    sleep(5)
    lcd.clear()
    sleep(1)