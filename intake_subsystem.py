from commands2 import Subsystem

import wpilib

from phoenix5 import (
    TalonSRX,
    TalonSRXControlMode,
    TalonSRXConfiguration,
    LimitSwitchSource,
    Faults,
    LimitSwitchNormal,
)


class Intake(Subsystem):

    def __init__(self) -> None:
        super().__init__()

      #  Intake Wheels
        self._left_intake: TalonSRX = TalonSRX(7)
        self._left_intake.configFactoryDefault()


        self._right_intake: TalonSRX = TalonSRX(8)
        self._right_intake.configFactoryDefault()
        self._right_intake.setInverted(True)

# Compressor connected to a PH with a default CAN ID (1)
        self.compressor = wpilib.Compressor(wpilib.PneumaticsModuleType.CTREPCM)
               # DoubleSolenoid corresponds to a double solenoid.
        # In this case, it's connected to channels 1 and 2 of a PH with the default CAN ID.


        self.IntakeControl = wpilib.DoubleSolenoid(
            moduleType=wpilib.PneumaticsModuleType.CTREPCM,
            forwardChannel=0,
            reverseChannel=1,
        )


        self.gearboxSpeedControl = wpilib.DoubleSolenoid(
            moduleType=wpilib.PneumaticsModuleType.CTREPCM,
            forwardChannel=2,
            reverseChannel=3,
        )


        self.IntakeControl.set(wpilib.DoubleSolenoid.Value.kForward)
        self.gearboxSpeedControl.set(wpilib.DoubleSolenoid.Value.kForward)


    def spinintake(self, speed : float):
        self._right_intake.set(TalonSRXControlMode.PercentOutput, speed)
        self._left_intake.set(TalonSRXControlMode.PercentOutput, speed)

    def open_intake(self):
                    self.IntakeControl.set(wpilib.DoubleSolenoid.Value.kForward)

    def close_intake(self):
                    self.IntakeControl.set(wpilib.DoubleSolenoid.Value.kReverse)
