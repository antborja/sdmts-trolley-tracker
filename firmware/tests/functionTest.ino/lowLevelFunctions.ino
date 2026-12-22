void turnLEDOff(int index) {
  // set led to black
  leds[index] = CRGB::Black;
}

void resetStrip() {   // set all leds to black
  for (int i = 0; i < NUM_LEDS; i++) {
    turnLEDOff(i);
  }
}

void setBrightness(int input) {
  FastLED.setBrightness(min(input, MAX_BRIGHTNESS));
}

void setAllColor(CRGB color) {
  for (int i = 0; i < NUM_LEDS; i++) {
    leds[i] = color;
  }
}