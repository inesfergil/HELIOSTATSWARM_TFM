import time, board, busio, adafruit_bno055 

i2c = busio.I2C(board.SCL, board.SDA) 

for addr in (0x28, 0x29): 

    try: 

        s = adafruit_bno055.BNO055_I2C(i2c, address=addr) 

        time.sleep(0.5) 

        for _ in range(5): 

            print(hex(addr), s.euler) 

            time.sleep(0.2) 

    except Exception as e: 

        print(hex(addr), "FALLA:", repr(e)) 
