#include <FastLED.h>

#define LED_PIN    46 //#define does the same thing as const for integers
#define NUM_LEDS   16
#define MAX_BRIGHTNESS 60
CRGB leds[NUM_LEDS];
long randNumber;
int trolley_count;

// setup() function runs once when the ESP32 turns on or is reset
void setup() {                
  Serial.begin(9600);
  FastLED.addLeds<WS2812B, LED_PIN, GRB>(leds, NUM_LEDS);
  setBrightness(0); // set the brightness (0 - 100)
  randomSeed(analogRead(0));
}                                                    


void loop() {
  // First test: check brightness visually. Monitor current draw for total_current / NUM_LEDS
  setAllColor(CRGB::White);
  for(int i = 0; i < 7; i++) {
    setBrightness(i*10);
    FastLED.show();
    delay(3000);
  }

  setBrightness()

  // Second test: Color accuracy (maybe use real hex values from mts?)
  setAllColor(CRGB::Crimson);
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::Coral); // looks white?
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::DarkGoldenrod);
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::DarkOrange);
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::Gold);
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::Orange);
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::Chartreuse);
  FastLED.show();
  delay(3000);
  setAllColor(CRGB::DarkGreen);
  FastLED.show();
  delay(3000);
}