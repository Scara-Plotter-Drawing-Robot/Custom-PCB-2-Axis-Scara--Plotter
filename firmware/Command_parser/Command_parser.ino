#include <ESP32Servo.h>
int servoPin=16;
int initialPos=90;
int finalPos=60;
Servo penServo;

void setup() {
  Serial.begin(115200); //begins communication at 115200
  Serial.available(); //checks if any commands had been sent from the laptop
  penServo.setPeriodHertz(50);//sets how often the ESP32 sends a pulse to the servo, 50 times per second
  //1000/50 = 20, so one pulse every 20 miliseconds
  penServo.attach(servoPin, 500, 2400); //attaches servo to pin 16 and sets the pulse width to between 0.5 ms (500 microseconds) and 2.4 ms (2400 microseconds)
  //specifically 0.5 ms and 2.4 ms to match servos expected pulse range

}

void loop() {
  String command = Serial.readStringUntil('\n');
  command.trim(); //removing extra spaces at ends and beginnings
  
  //Pen up command to initial position, 90 degrees up
  if (command == "P 0")
  {penServo.write(initialPos);
  //Communicates to the laptop that pen has been moved
  Serial.println("ok");}

  //Pen down command to final position, 60 degrees down
  if (command == "P 1")
  {penServo.write(finalPos);
  //Communicates to the laptop that pen has been moved
  Serial.println("ok");}

}
