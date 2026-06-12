# --------------------------------------------------------------------------------
#   File        trclean01.py
#
#   Version     v0.1  2026.03.05  Tony Kwon
#                   Based on MotorControlApp_PCA9685_Python_v0.1_260608
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
import sys
from PySide6.QtWidgets import (
    QApplication,
)
from motor_control.motor_control import MotorControl

# --------------------------------------------------------------------------------
#   Run
# --------------------------------------------------------------------------------
if __name__ == '__main__':
    # Set configuration data
    motor_cnt = 4
    motor_ticks = [
        #Init   Min     Max
        [0,     0,      4095],    
        [0,     0,      4095], 
        [0,     0,      4095],
        [0,     0,      4095],
    ]
    motor_index = [
        0, 
        1,
        2,
        3,
    ]

    # Init application
    app = QApplication(sys.argv)
    control = MotorControl(motor_cnt, motor_ticks, motor_index)
    control.show()
    sys.exit(app.exec())
