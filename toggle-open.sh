#!/usr/bin/env bash

if pgrep -x polybar > /dev/null; then
    polybar-msg cmd show
else
    ~/.config/polybar/launch.sh
fi
