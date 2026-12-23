#!/bin/bash
# Mở dự án WebDriverAgent trong Xcode để ký bằng Apple ID của bạn.
cd "$(dirname "$0")/.."
APPIUM_HOME="$PWD/.appium" ./node_modules/.bin/appium driver run xcuitest open-wda
