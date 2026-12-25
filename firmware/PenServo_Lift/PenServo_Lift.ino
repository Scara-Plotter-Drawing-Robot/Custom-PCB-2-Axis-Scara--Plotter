#include <ESP32Servo.h>
int servoPin=16;
int initialPos=90;
int finalPos=60;
Servo penServo;

void setup() {
  penServo.setPeriodHertz(50);//sets how often the ESP32 sends a pulse to the servo, 50 times per second
  //1000/50 = 20, so one pulse every 20 miliseconds
  penServo.attach(servoPin, 500, 2400); //attaches servo to pin 16 and sets the pulse width to between 0.5 ms (500 microseconds) and 2.4 ms (2400 microseconds)
  //specifically 0.5 ms and 2.4 ms to match servos expected pulse range
  Serial.begin(115200);
  Serial.println("Ready");

}

void loop() {
  Serial.println("Pen UP 90 degrees");
  penServo.write(initialPos);
  delay(2500);

  Serial.println("Pen DOWN 60 degrees");
  penServo.write(finalPos);
  delay(2500);
  
}
