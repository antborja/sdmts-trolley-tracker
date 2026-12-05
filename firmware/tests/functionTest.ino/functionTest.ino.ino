#include <FastLED.h>

#define LED_PIN    46 //#define does the same thing as const for integers
#define NUM_LEDS   10
#define MAX_BRIGHTNESS 60
CRGB leds[NUM_LEDS];

// setup() function runs once when the ESP32 turns on or is reset
void setup() {                
  Serial.begin(9600);
  FastLED.addLeds<WS2811, LED_PIN, GRB>(leds, NUM_LEDS);
  FastLED.setBrightness(0); // set the brightness (0 - 100)
}                                                    


void loop() {
  for(int i = 0; i < NUM_LEDS; i++) {
    leds[i] = CRGB(255, 255, 255);
  }

  FastLED.show();
}