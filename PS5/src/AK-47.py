# Library imports
from vex import *
SLEEP_MSEC = 20 
CLAW_MAX_TORQUE_PCT = 20
JOYSTICK_DEADBAND = 15
BUTTON_MOTOR_SPEED = 100

# Brain should be defined by default
brainPS5 = Brain()

controller = Controller() 

right_drive_motor = Motor(Ports.PORT6)
left_drive_motor = Motor(Ports.PORT12)

#motor port function 
killer_1 = Motor(Ports.PORT1) 
killer_2 = Motor(Ports.PORT7)

def apply_deadband(value): 
   return 0 if (abs(value) < JOYSTICK_DEADBAND) else value

def spin_drive_motor( 
    moter,  
    controller_axis, 
    rotate_direction,
    forward_block_condition: bool = False, 
    rear_block_condition: bool = False
) -> None: 
    velocity = apply_deadband(controller_axis.position()) 
    velocity = limit_forward_velocity(velocity, forward_block_condition) 
    velocity = limit_backward_velocity(velocity, rear_block_condition) 
    moter.spin(rotate_direction, velocity, PERCENT) 

def limit_forward_velocity(velocity, forward_block_condition: bool):
    return 0 if (velocity > 0 and forward_block_condition) else velocity

def limit_backward_velocity(velocity, rear_block_condition: bool): 
    return 0 if (velocity < 0 and rear_block_condition) else velocity 

def main(): 
    killer_1.set_stopping(HOLD)
    killer_2.set_stopping(HOLD)
    killer_2.set_max_torque(CLAW_MAX_TORQUE_PCT, PERCENT)

    while True: 
        spin_drive_motor(right_drive_motor, controller.axisD, REVERSE)
        spin_drive_motor(left_drive_motor, controller.axisA, FORWARD)

        right_button_pressed_up = controller.buttonRUp.pressing() 
        left_button_pressed_up = controller.buttonLUp.pressing()
        killer_base_position = right_button_pressed_up - left_button_pressed_up
        killer_2.spin(FORWARD, (killer_base_position) * BUTTON_MOTOR_SPEED, PERCENT) 
        killer_1.spin(REVERSE, (killer_base_position) * BUTTON_MOTOR_SPEED, PERCENT) 

        sleep(SLEEP_MSEC) 

main() 