// Arduino Uno: PWM on pin 9 (OC1A), default 200 kHz, duty set by pot on A0
// Timer1, Fast PWM mode 14 (TOP = ICR1), prescaler = 1
// f_pwm = 16 MHz / (N * (1 + ICR1))  -> 200 kHz: ICR1 = 79
// duty  = (OCR1A + 1) / (ICR1 + 1)   -> 50 %:    OCR1A = 39
// Valid PWM_FREQ range with prescaler 1: 245 Hz .. 8 MHz
//
// Pot wiring: one end -> 5V, other end -> GND, wiper -> A0
// (optional 100 nF from A0 to GND for a steadier reading)

const uint32_t PWM_FREQ = 200000;  // Hz
const float    DUTY_MIN = 0.05;    // duty with pot fully down
const float    DUTY_MAX = 0.95;    // duty with pot fully up

const uint8_t  POT_PIN  = A0;

const uint16_t TOP    = F_CPU / PWM_FREQ - 1;           // timer counts per period - 1
const uint16_t CNT_LO = (uint16_t)(DUTY_MIN * (TOP + 1));  // high-time counts at DUTY_MIN
const uint16_t CNT_HI = (uint16_t)(DUTY_MAX * (TOP + 1));  // high-time counts at DUTY_MAX

void setup() {
  pinMode(9, OUTPUT);

  TCCR1A = 0;
  TCCR1B = 0;
  TCNT1  = 0;

  ICR1  = TOP;
  OCR1A = CNT_LO - 1;  // start at minimum duty

  // Non-inverting on OC1A, Fast PWM mode 14 (WGM13:0 = 1110)
  TCCR1A = _BV(COM1A1) | _BV(WGM11);
  TCCR1B = _BV(WGM13) | _BV(WGM12) | _BV(CS10);  // no prescaler
}

void loop() {
  uint16_t adc = analogRead(POT_PIN);  // 0 .. 1023
  uint16_t cnt = CNT_LO + (uint32_t)adc * (CNT_HI - CNT_LO) / 1023;

  // OCR1A is double-buffered in this mode, so the change applies cleanly
  // at the start of the next PWM period
  OCR1A = cnt - 1;

  delay(10);
}
