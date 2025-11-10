from machine import Pin,PWM
import time



class Motor():
    def __init__(self,MC1,MC2,EN):
        self.MC1 = Pin(MC1,Pin.OUT)#physical pin 19
        self.MC2 = Pin(MC2,Pin.OUT)#physical pin 20
        self.EN = PWM(Pin(EN))
        self.EN.freq(1000)#physical pin 17
        
    def forward(self,speed):
        if speed !=0:
            speed = 30+ ( ((100-30) /100) *speed )
        self.EN.duty_u16(0)
        self.MC1.high()
        self.MC2.low()
        self.EN.duty_u16(int((65550/100)*speed))
        
    def brake(self):
        self.EN.duty_u16(0)
        self.MC1.low()
        self.MC2.low()
        self.EN.duty_u16(int(65550/100)*70)
        

        
        

# motor = Motor(MC1=14,MC2=15,EN=13)
#     
# while True:
#    
#     time.sleep(3)
#     motor.brake()
#     time.sleep(2)
#     motor.forward(50)
#     time.sleep(3)
#     motor.brake()
#     time.sleep(3)


    
    
    

