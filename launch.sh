#!/usr/bin/env bash

killall -q polybar

while pgrep -u $UID -x polybar >/dev/null; do sleep 0.2; done

polybar izquierda &
polybar centro &
polybar derecha &

#polybar centro & polybar derecha
