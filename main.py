from machine import Pin
from interval import Interval
from motor import Motor
from button import Button
from time import ticks_ms,ticks_diff

class Encoder():
    def __init__(self):
        self.pin = Pin(9,Pin.IN)
        self.previous_value = self.pin.value()
        self.encoder_count =0
        self.revolution_times = []
        self.wheel_diameter_metres = 0.2042035

    def reset(self):
        self.encoder_count =0
        self.revolution_times = []

        
    def update(self):
        current_value = self.pin.value()
        if current_value != self.previous_value:
            if current_value == 1:
                self.encoder_count+=1
                if self.encoder_count%31==0:
                    self.revolution_times.append(ticks_ms())
            self.previous_value = current_value
            
    def get_distance_travelled(self):
        return (self.encoder_count/31)*self.wheel_diameter_metres
    
def average(list):
    return sum(list)/len(list)
    
button = Button(16)
motor = Motor(MC1=14,MC2=15,EN=13)
encoder = Encoder()

NOT_STARTED = 'NOT_STARTED'
RUNNING = 'RUNNING'
LOGGING = 'LOGGING'
STATE = NOT_STARTED

print('hello')


    

while True:
    encoder.update()
    if STATE == NOT_STARTED:
        button.update()
        if button.has_changed() and button.value()==0:
            encoder.reset()
            STATE = RUNNING
            motor.forward(3)
    elif STATE == RUNNING:
        if encoder.get_distance_travelled()>6:
            STATE = LOGGING
            motor.brake()
    elif STATE==LOGGING:
        speed_list = []
        for i in range(10,len(encoder.revolution_times)):
            seconds_between_revolutions = ticks_diff(encoder.revolution_times[i],encoder.revolution_times[i-1])/1000
            speed = 0.2042035/seconds_between_revolutions
            speed_list.append(speed)
        print(speed_list)
        print(average(speed_list))
        STATE=NOT_STARTED





print(encoder.get_distance_travelled())