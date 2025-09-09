from time import sleep
from datetime import datetime
from copy import copy

import serial
import serial.rs485




class Driver:
    
    def crc16(val):
        # Smart stuff
        wcrc = 0xffff
        for i in range(len(val)):
            temp = val[i] & 0x00ff
            wcrc ^= temp
            for j in range(8):
                if (wcrc & 0x0001):
                    wcrc >>= 1
                    wcrc ^= 0xA001
                else:
                    wcrc >>= 1
        crclow = wcrc&0xff
        crchigh = wcrc >> 8

        return val + [crclow, crchigh]
    
    def speed_message(val):
        if val > 65535 or val < 0:
            raise Exception
        temp = [val // (16**2),
                val % (16**2)]
        return [0x10,
                0x01,
                0x94,
                0x00,
                0x02,
                0x04,
                temp[0],
                temp[1],
                0x00,
                0x00,]

    def get_ports():
        device = list()
        for i in range(20):
            try:
                ser = serial.Serial("COM" + str(i))
                ser.close()
                device.append("COM" + str(i))
            except serial.SerialException:
                pass
        return device
            
    def __init__(self):
        self.ser = serial.Serial()
        self.is_running = False

    def __del__(self):
        if self.ser.is_open:
            self.close()
    
    def close(self):
        port = self.ser.port
        self.ser.close()
        print(f"{datetime.now()}: Port {port} succesfully closed")
        
    def open(self, port):
        if self.ser.is_open:
            self.close()
        try:
            self.ser = serial.rs485.RS485(port = port,
                                baudrate = 9600,
                                parity = serial.PARITY_NONE,
                                stopbits = serial.STOPBITS_ONE,
                                timeout = 0.5,
                                )
            self.ser.rs485_mode = serial.rs485.RS485Settings()
            print(f"{datetime.now()}: Port {port} succesfully opened")
            return 0
        except:
            print(f"{datetime.now()}: Fail to open port {port}")

    def write(self,
              message):
        if not self.ser.is_open:
            print(message)
            return
        try:
            message = Driver.crc16(message)
            for i in range(len(message)):
                self.ser.write(message[i].to_bytes())
            print(f"{datetime.now()}: Message [{message}] has succesfully written")
        except Exception as ex:
            print(f"{datetime.now()}: Failed writing")
            print(ex)

    def set_speed(self, id_, speed):
        message = [id_] + Driver.speed_message(speed)
        self.write(message)

    def run(self, ids = [1,2,3,4]):
        self.is_running = True
        if type(ids) == type(int()):
            ids = [ids,]
        for id_ in ids:
            message = [id_] + [0x05, 0x00, 0x05, 0xff, 0x00]
            self.write(message)
            sleep(0.1)
            
    def stop(self, ids = [1,2,3,4]):
        self.is_running = False
        if type(ids) == type(int()):
            ids = [ids,]
        for id_ in ids:
            message = [id_] + [0x05, 0x00, 0x06, 0xff, 0x00]
            self.write(message)
            sleep(0.1)
        
        
        
