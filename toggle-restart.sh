#!/usr/bin/env bash

if pgrep -x polybar > /dev/null; then
    polybar-msg cmd restart
else
    ~/.config/polybar/launch.sh
fi
