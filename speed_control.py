from machine import Pin
from time import ticks_ms,ticks_diff,ticks_us
import time
from motor import Motor
from interval import Interval

# class PIController:
#     def __init__(self, proportional_constant=0, integral_constant=0):
#         self.proportional_constant = proportional_constant
#         self.integral_constant = integral_constant
#         self.integral_sum = 0

#     def handle_proportional(self, error):
#         return self.proportional_constant * error

#     def handle_integral(self, error):
#         self.integral_sum += error
#         return self.integral_constant * self.integral_sum
    
#     def get_value(self, error):
#         p = self.handle_proportional(error)
#         i = self.handle_integral(error)
#         return p + i

# class Encoder():
#     def __init__(self):
#         self.pin = Pin(9,Pin.IN)
#         self.previous_value = self.pin.value()
#         self.encoder_count = 0
#         self.previous_tick = 0
#         self.current_tick = 0
#         self.wheel_diameter_metres = 0.2042035
#         self.latched = False

#     def reset(self):
#         self.encoder_count =1
#         self.revolution_times = []

#     def start(self):
#          self.previous_tick = ticks_us()

#     def update(self):
#         current_value = self.pin.value()
#         tick = ticks_us()
#         if current_value != self.previous_value:
#                 if current_value == 1:
#                     self.encoder_count+=1
#                     self.interval = ticks_diff(tick,self.previous_tick)
#                     self.previous_tick = tick
#                     self.latched = True
#                 self.previous_value = current_value
#         # elif ticks_diff(tick,self.previous_tick)>0.2/10**6:  #todo need to look at length of time out
#         #     self.encoder_count +=1
#         #     self.interval=False
#         #     self.previous_tick = tick
#         #     self.latched = True
            
class Encoder():
    def __init__(self):
        self.pin = Pin(9,Pin.IN)
        self.previous_value = self.pin.value()
        self.encoder_count = 0
        self.previous_tick = 0
        self.current_tick = 0
        self.wheel_diameter_metres = 0.2042035
        self.latched = False

    def reset(self):
        self.encoder_count =1
        self.revolution_times = []

    def start(self):
         self.previous_tick = ticks_us()

    def update(self):
        current_value = self.pin.value()
        tick = ticks_us()
        if current_value != self.previous_value:
                if current_value == 1:
                    self.encoder_count+=1
                    self.interval = ticks_diff(tick,self.previous_tick)
                    self.previous_tick = tick
                    self.latched = True
                self.previous_value = current_value
        elif ticks_diff(tick,self.previous_tick)>(0.2/10**6):  #todo need to look at length of time out
            self.encoder_count +=1
            self.interval=False
            self.previous_tick = tick
            self.latched = True
            
            
    def speed(self):
         if self.interval==False:
              return 0
         return (self.wheel_diameter_metres/31)/(self.interval/10**6)
    
    def has_updated(self):
         if self.latched == True:
              self.latched = False
              return True
         return False
         


# target = 0.2
# p = 10
# pwm = 4

# def get_power(current_speed,pwm):
#     return pwm + min(((target - current_speed)*p),100)  

class PID:
    def __init__(self,p=10,i=0,target=0.2,power=0):
        self.p = p
        self.i = i
        self.target = target
        self.power = power
        self.integral_sum = 0

    def get_error(self,current_speed):
        return 
    
    def update(self,current_speed):
        error = self.target-current_speed
        self.integral_sum +=error
        p = error*self.p
        i = self.integral_sum*self.i
        self.power = min(self.power + p +i,100 )
        return self.power 
    

encoder = Encoder()
motor = Motor(MC1=14,MC2=15,EN=13)

pid = PID(p=10,i=0,target=0.2,power=4)  




motor.brake()
time.sleep(1)   

motor.forward(pid.power)
time.sleep(1)
interval = Interval(1000)

while True:
     encoder.update()
     if  encoder.has_updated() and encoder.encoder_count>2:
          break
     

while True:
    encoder.update()
    if encoder.has_updated():
         pwm = pid.update(encoder.speed())
         motor.forward(pwm)
    if(interval.has_elapsed()):
         print(encoder.speed())
         #print(pwm)

    
     







# for i in range(0,10000,100):
#      print(get_power(i))


# while True:
#      encoder.update()
#      if encoder.has_updated() and encoder.encoder_count>2:
#           print(encoder.speed())