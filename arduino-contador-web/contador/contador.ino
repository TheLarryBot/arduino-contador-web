int buttonPin = 2;
int count = 0;
bool lastState = HIGH;

void setup() {
  pinMode(buttonPin, INPUT_PULLUP);
  Serial.begin(9600);
}

void loop() {
  bool currentState = digitalRead(buttonPin);

  if (lastState == HIGH && currentState == LOW) {
    count++;
    Serial.println(count);
    delay(300); // antirebote simple
  }

  lastState = currentState;
}
