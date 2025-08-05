from machine import Pin
from utime import sleep

verde = Pin(15, Pin.OUT)
amarelo = Pin(18, Pin.OUT)
vermelho = Pin(2, Pin.OUT)

while True:
    verde.on()
    amarelo.off()
    vermelho.off()
    print("Verde ON")
    sleep(20)
    verde.off()
    sleep(0.5)

    amarelo.on()
    print("Amarelo ON")
    sleep(10)
    amarelo.off()
    sleep(0.5)

    vermelho.on()
    print("Vermelho ON")
    sleep(7)
    vermelho.off()
    sleep(0.5)
